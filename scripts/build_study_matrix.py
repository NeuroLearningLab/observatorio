"""Build a traceable, abstract-level matrix from reviewed Spanish notes.

The notes contain paraphrases written after reading abstracts. API responses are
used for metadata and access indicators only; source abstracts are not republished.
An OpenAlex OA flag is not proof that a full text was read or may be redistributed.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
NOTES = ROOT / "data/matrix_summaries.psv"
CANDIDATES = ROOT / "data/candidates.json"
DEST = ROOT / "data/study_matrix.json"
CSV_DEST = ROOT / "data/study_matrix.csv"
FIELDS = ("doi", "enfoque", "alcance", "pregunta", "objetivos", "metodologia", "resultados", "conclusiones")
USER_AGENT = "NeuroLearningLab-matrix/0.1 (https://github.com/NeuroLearningLab/observatorio)"
DIRECT_TOPIC = re.compile(r"\b(?:ADHD|TDAH|attention[- ]deficit)\b", re.IGNORECASE)


def fetch_json(url: str, *, openalex: bool = False) -> dict:
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if openalex and os.environ.get("OPENALEX_API_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["OPENALEX_API_KEY"]
    for attempt in range(4):
        try:
            with urlopen(Request(url, headers=headers), timeout=50) as response:
                return json.load(response)
        except HTTPError as error:
            if error.code not in (429, 500, 502, 503, 504) or attempt == 3:
                raise
            time.sleep(min(2 ** attempt * 2, 16))
        except (TimeoutError, URLError):
            if attempt == 3:
                raise
            time.sleep(min(2 ** attempt * 2, 16))
    raise AssertionError("retry loop exhausted")


def batches(items: list[str], size: int):
    for start in range(0, len(items), size):
        yield items[start : start + size]


def fetch_europepmc(dois: list[str]) -> list[dict]:
    results = []
    for batch in batches(dois, 12):
        query = " OR ".join("DOI:" + doi for doi in batch)
        url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urlencode(
            {"query": query, "format": "json", "resultType": "core", "pageSize": 100}
        )
        results.extend(fetch_json(url)["resultList"]["result"])
    return results


def fetch_openalex(dois: list[str]) -> list[dict]:
    results = []
    for batch in batches(dois, 15):
        url = "https://api.openalex.org/works?" + urlencode(
            {
                "filter": "doi:" + "|".join(batch),
                "per_page": 100,
                "select": "id,doi,title,publication_date,language,open_access,best_oa_location,abstract_inverted_index,authorships,primary_location",
            }
        )
        results.extend(fetch_json(url, openalex=True)["results"])
    return results


def read_notes() -> list[dict[str, str]]:
    lines = NOTES.read_text(encoding="utf-8").splitlines()
    if tuple(lines[0].split("|")) != FIELDS:
        raise ValueError("Matrix notes header does not match expected fields")
    notes = []
    for line_no, line in enumerate(lines[1:], start=2):
        cells = line.split("|")
        if len(cells) != len(FIELDS) or any(not cell.strip() for cell in cells):
            raise ValueError(f"Incomplete matrix row at line {line_no}")
        notes.append(dict(zip(FIELDS, cells)))
    if not notes or len({row["doi"] for row in notes}) != len(notes):
        raise ValueError("Matrix notes must contain unique studies")
    return notes


def csv_safe(value):
    """Prevent spreadsheet formulas in the CSV export; leave JSON unchanged."""
    if isinstance(value, str) and (value.lstrip().startswith(("=", "+", "-", "@")) or value.startswith(("\t", "\r", "\n"))):
        return "'" + value
    return value


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--europepmc-cache", type=Path, help="Saved API response list for offline review")
    parser.add_argument("--openalex-cache", type=Path, help="Saved API response list for offline review")
    args = parser.parse_args()
    if bool(args.europepmc_cache) != bool(args.openalex_cache):
        parser.error("provide both caches or neither")

    notes = read_notes()
    candidates = json.loads(CANDIDATES.read_text(encoding="utf-8"))
    by_doi = {r["doi"].lower(): r for r in candidates["records"] if r.get("doi")}
    dois = [row["doi"] for row in notes]
    missing = set(dois) - set(by_doi)
    if missing:
        raise ValueError(f"DOIs missing from candidate corpus: {sorted(missing)}")

    if args.europepmc_cache:
        epmc_items = json.loads(args.europepmc_cache.read_text(encoding="utf-8"))
        openalex_items = json.loads(args.openalex_cache.read_text(encoding="utf-8"))
    else:
        epmc_items = fetch_europepmc(dois)
        openalex_items = fetch_openalex(dois)
    epmc = {x["doi"].lower(): x for x in epmc_items if x.get("doi")}
    openalex = {
        x["doi"].removeprefix("https://doi.org/").lower(): x
        for x in openalex_items if x.get("doi")
    }

    rows = []
    for note in notes:
        doi = note["doi"]
        candidate = by_doi[doi]
        pmc = epmc.get(doi, {})
        alex = openalex.get(doi, {})
        if not pmc and not alex:
            raise ValueError(f"No external metadata found for DOI {doi}")

        access = alex.get("open_access") or {}
        location = alex.get("best_oa_location") or {}
        if access.get("is_oa") is True:
            access_label = "Acceso abierto indicado por OpenAlex; enlace sin comprobación manual"
            access_url = location.get("pdf_url") or location.get("landing_page_url") or access.get("oa_url")
        elif access.get("is_oa") is False:
            access_label = "OpenAlex no identifica una copia de acceso abierto"
            access_url = None
        else:
            access_label = "Acceso a texto completo sin verificar"
            access_url = None

        alex_authors = alex.get("authorships") or []
        author_string = pmc.get("authorString") or ""
        first_author = author_string.split(",")[0].strip()
        if not first_author and alex_authors:
            first_author = (alex_authors[0].get("author") or {}).get("display_name") or ""
        first_author = first_author or "Autoría no identificada"
        journal = ((pmc.get("journalInfo") or {}).get("journal") or {}).get("title")
        if not journal:
            primary = alex.get("primary_location") or {}
            journal = (primary.get("source") or {}).get("display_name")
        journal = journal or "Publicación no identificada"
        pubdate = alex.get("publication_date") or pmc.get("firstPublicationDate") or candidate.get("publication_date")
        year = str(pubdate)[:4]
        author_label = first_author + (" et al." if "," in author_string or len(alex_authors) > 1 else "")
        reference = f"{author_label} ({year}). {candidate['title']} {journal}. https://doi.org/{doi}"
        rows.append({
            "doi": doi,
            "titulo": candidate["title"],
            "fecha_publicacion": pubdate,
            "idioma": alex.get("language") or pmc.get("language") or "no identificado",
            "tipo_publicacion": (pmc.get("pubTypeList") or {}).get("pubType") or [],
            "enfoque": note["enfoque"],
            "alcance": note["alcance"],
            "pregunta_orientadora": note["pregunta"],
            "objetivos": note["objetivos"],
            "metodologia": note["metodologia"],
            "resultados": note["resultados"],
            "conclusiones": note["conclusiones"],
            "bibliografia_relevante": reference,
            "bibliografia_citada_por_el_estudio": "No examinada en esta lectura del resumen",
            "nivel_lectura": "Resumen bibliográfico; texto completo aún no analizado",
            "fuente_resumen": "Europe PMC" if pmc.get("abstractText") else (
                "OpenAlex" if alex.get("abstract_inverted_index") else "Sin resumen verificable"
            ),
            "acceso": access_label,
            "enlace_texto_abierto": access_url,
            "licencia_reportada": location.get("license"),
            "enlace_original": candidate["url"],
            "fuentes_registro": candidate["sources"],
        })

    direct = sum(bool(DIRECT_TOPIC.search(row["titulo"])) for row in rows)
    pending = len(candidates["records"]) - len(rows)
    result = {
        "titulo": "Matriz de publicaciones relacionadas con TDAH",
        "generado_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "corpus_origen_utc": candidates["generated_at_utc"],
        "total": len(rows),
        "nota": "Síntesis descriptivas elaboradas a partir de resúmenes bibliográficos. No son evaluaciones de calidad ni una revisión sistemática. Las preguntas orientadoras se formularon a partir de los objetivos publicados; no son citas textuales de los artículos. La bibliografía registra el artículo analizado, no su lista interna de referencias.",
        "criterio": (
            f"Muestra editorial de {len(rows)} de {len(candidates['records'])} registros acumulados: "
            f"{direct} títulos mencionan TDAH y {len(rows)-direct} trabajos conexos lo tratan en su resumen. "
            "Se priorizaron resúmenes sustantivos y se evitaron correcciones, fichas breves y fechas futuras. "
            f"Los otros {pending} registros siguen pendientes de cribado individual: no se han excluido formalmente. "
            "La muestra no es representativa y el acceso abierto no determinó la selección."
        ),
        "registros": rows,
    }
    DEST.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    csv_fields = (
        "titulo", "enfoque", "alcance", "pregunta_orientadora", "objetivos",
        "metodologia", "resultados", "conclusiones", "bibliografia_relevante",
        "doi", "fecha_publicacion", "idioma", "fuente_resumen", "nivel_lectura",
        "acceso", "enlace_texto_abierto", "licencia_reportada", "enlace_original",
    )
    with CSV_DEST.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=csv_fields, delimiter=";", extrasaction="ignore")
        writer.writeheader()
        writer.writerows({key: csv_safe(value) for key, value in row.items()} for row in rows)
    print(f"Wrote {len(rows)} abstract-level summaries to {DEST} and {CSV_DEST}")


if __name__ == "__main__":
    main()
