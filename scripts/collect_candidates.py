"""Collect recent ADHD bibliographic candidates; never rate or summarize efficacy.

This bounded pilot is NOT a systematic review.  Queries and counts are saved
alongside records so readers can see precisely what the run did and missed.
"""

from __future__ import annotations

import json
import os
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen


DEST = Path("data/candidates.json")
LIMIT = 50  # Per source per run. Counts above this limit are explicitly reported.
PUBMED_QUERY = (
    '"Attention Deficit Disorder with Hyperactivity"[MeSH Terms] OR '
    'ADHD[Title/Abstract] OR '
    '"attention deficit hyperactivity disorder"[Title/Abstract]'
)
OPENALEX_QUERY = "attention deficit hyperactivity disorder"
USER_AGENT = "NeuroLearningLab-evidence-pilot/0.1 (https://github.com/NeuroLearningLab/observatorio)"


def get_json(base: str, params: dict[str, object]) -> dict:
    url = base + "?" + urlencode(params)
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if base.startswith("https://api.openalex.org/"):
        key = os.environ.get("OPENALEX_API_KEY")
        if not key:
            raise RuntimeError("Falta OPENALEX_API_KEY: guarda la clave gratuita como secreto de GitHub Actions.")
        headers["Authorization"] = "Bearer " + key
    request = Request(url, headers=headers)
    for attempt in range(4):
        try:
            with urlopen(request, timeout=45) as response:
                return json.load(response)
        except HTTPError as error:
            if error.code != 429:
                raise
            try:
                reason = json.load(error).get("reason", "unspecified")
            except (ValueError, OSError):
                reason = "unspecified"
            if reason in {"daily_budget", "not_enough_credits"}:
                raise RuntimeError(f"OpenAlex limitó la cuota diaria ({reason}); vuelve a ejecutar tras su reinicio.") from error
            if attempt == 3:
                raise RuntimeError(f"OpenAlex devolvió 429 tras cuatro intentos ({reason}).") from error
            try:
                delay = float(error.headers.get("Retry-After", 2 ** attempt))
            except ValueError:
                delay = 2 ** attempt
            time.sleep(max(1, min(delay, 310)))
    raise AssertionError("Unreachable: bounded retry loop ended unexpectedly")


def normalize_doi(value: str | None) -> str | None:
    if not value:
        return None
    doi = value.strip().lower()
    for prefix in ("https://doi.org/", "http://doi.org/", "doi:"):
        if doi.startswith(prefix):
            doi = doi[len(prefix):]
    return doi or None


def collect_pubmed() -> tuple[list[dict], dict]:
    base = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
    params = {
        "db": "pubmed", "term": PUBMED_QUERY, "retmode": "json",
        "sort": "pub_date", "retmax": LIMIT, "reldate": 30,
        "datetype": "edat", "tool": "NeuroLearningLabEvidencePilot",
    }
    found = get_json(base + "esearch.fcgi", params)["esearchresult"]
    ids = found["idlist"]
    records: list[dict] = []
    if ids:
        time.sleep(0.4)  # Stay below the unkeyed NCBI request rate.
        summary = get_json(base + "esummary.fcgi", {
            "db": "pubmed", "id": ",".join(ids), "retmode": "json",
            "tool": "NeuroLearningLabEvidencePilot",
        })["result"]
        for pmid in ids:
            item = summary[pmid]
            doi = next((normalize_doi(x.get("value")) for x in item.get("articleids", [])
                        if x.get("idtype") == "doi"), None)
            records.append({
                "source": "PubMed", "source_id": pmid,
                "doi": doi, "title": item.get("title", "").strip(),
                "publication_date": item.get("pubdate", ""),
                "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
            })
    return records, {
        "source": "PubMed", "query": PUBMED_QUERY,
        "date_rule": "indexed in PubMed during the previous 30 days (edat)",
        "reported_matches": int(found["count"]), "retrieved": len(records),
        "limit": LIMIT, "truncated": int(found["count"]) > LIMIT,
    }


def collect_openalex(start: str) -> tuple[list[dict], dict]:
    params: dict[str, object] = {
        "search": OPENALEX_QUERY, "filter": f"from_publication_date:{start}",
        "sort": "publication_date:desc", "per_page": LIMIT,
    }
    found = get_json("https://api.openalex.org/works", params)
    records = []
    for item in found["results"]:
        doi = normalize_doi(item.get("doi"))
        records.append({
            "source": "OpenAlex", "source_id": item["id"], "doi": doi,
            "title": (item.get("title") or "").strip(),
            "publication_date": item.get("publication_date") or "",
            "url": ("https://doi.org/" + quote(doi, safe="/")) if doi else item["id"],
        })
    count = int(found["meta"]["count"])
    return records, {
        "source": "OpenAlex", "query": OPENALEX_QUERY,
        "date_rule": f"publication date on or after {start}",
        "reported_matches": count, "retrieved": len(records),
        "limit": LIMIT, "truncated": count > LIMIT,
    }


def main() -> None:
    now = datetime.now(timezone.utc)
    today = now.date().isoformat()
    # Fail before writing if either source fails. Previous results remain intact.
    pubmed, pubmed_run = collect_pubmed()
    openalex, openalex_run = collect_openalex((now.date() - timedelta(days=30)).isoformat())

    prior = json.loads(DEST.read_text(encoding="utf-8")) if DEST.exists() else {}
    records = prior.get("records", [])
    by_doi = {r["doi"]: r for r in records if r.get("doi")}
    by_source = {(x["source"], x["source_id"]): r
                 for r in records for x in r.get("sources", [])}

    for candidate in pubmed + openalex:
        doi = candidate["doi"]
        source_key = (candidate["source"], candidate["source_id"])
        row = (by_source.get(source_key) or (by_doi.get(doi) if doi else None))
        if row is None:
            row = {
                "id": "doi:" + doi if doi else candidate["source"].lower() + ":" + candidate["source_id"],
                "doi": doi, "title": candidate["title"],
                "publication_date": candidate["publication_date"],
                "url": candidate["url"], "status": "encontrado",
                "first_seen_utc": today, "last_seen_utc": today, "sources": [],
            }
            records.append(row)
        row["last_seen_utc"] = today
        marker = {"source": candidate["source"], "source_id": candidate["source_id"]}
        if marker not in row["sources"]:
            row["sources"].append(marker)
        by_source[source_key] = row
        if doi:
            by_doi[doi] = row

    result = {
        "notice": "Piloto limitado de referencias; no es una revisión exhaustiva ni una evaluación clínica.",
        "generated_at_utc": now.isoformat(timespec="seconds"),
        "module": "TDAH: muestra reciente de registros bibliográficos",
        "queries": [pubmed_run, openalex_run],
        "record_count": len(records), "records": sorted(records, key=lambda r: r["id"]),
    }
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(records)} unreviewed candidates to {DEST}")


if __name__ == "__main__":
    main()
