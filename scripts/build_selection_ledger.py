"""Join the collected records with the abstract-level matrix without inventing exclusions.

The candidate corpus is cumulative. A record without a matrix row has not been
screened individually for this edition, even when its title looks irrelevant.
"""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = ROOT / "data/candidates.json"
MATRIX = ROOT / "data/study_matrix.json"
DEST = ROOT / "data/selection_ledger.json"
DIRECT_TOPIC = re.compile(r"\b(?:ADHD|TDAH|attention[- ]deficit)\b", re.IGNORECASE)


def main() -> None:
    candidates = json.loads(CANDIDATES.read_text(encoding="utf-8"))
    matrix = json.loads(MATRIX.read_text(encoding="utf-8"))
    by_doi = {row["doi"].lower(): row for row in matrix["registros"]}
    seen_dois: set[str] = set()
    records = []
    for candidate in candidates["records"]:
        doi = (candidate.get("doi") or "").lower()
        study = by_doi.get(doi)
        if study:
            seen_dois.add(doi)
            reason = (
                "El título menciona TDAH; se consultó un resumen sustantivo y se elaboró la ficha."
                if DIRECT_TOPIC.search(candidate["title"])
                else "El resumen trata TDAH dentro de un tema conexo; se elaboró la ficha."
            )
            stage = "ficha_de_resumen"
            reading = study["nivel_lectura"]
        else:
            reason = "Pendiente de cribado individual en esta edición; no es una exclusión."
            stage = "pendiente_de_cribado"
            reading = "Solo metadatos del registro; resumen y texto completo no evaluados"

        records.append({
            "id": candidate["id"],
            "doi": candidate.get("doi"),
            "titulo": candidate["title"],
            "fecha_publicacion_registro": candidate.get("publication_date") or "Fecha no informada",
            "enlace_original": candidate["url"],
            "fuentes_registro": candidate.get("sources", []),
            "primera_deteccion_utc": candidate.get("first_seen_utc"),
            "ultima_deteccion_utc": candidate.get("last_seen_utc"),
            "etapa": stage,
            "motivo_estado": reason,
            "nivel_lectura": reading,
            "fuente_resumen": study["fuente_resumen"] if study else None,
            "acceso": study["acceso"] if study else "No evaluado para este registro",
            "enfoque": study["enfoque"] if study else None,
            "alcance": study["alcance"] if study else None,
        })

    missing = set(by_doi) - seen_dois
    if missing:
        raise ValueError(f"Matrix rows absent from the candidate corpus: {sorted(missing)}")

    records.sort(key=lambda row: (row["titulo"].casefold(), row["id"]))
    result = {
        "modulo": "TDAH a lo largo de la vida",
        "corpus_actualizado_utc": candidates["generated_at_utc"],
        "matriz_actualizada_utc": matrix["generado_utc"],
        "total_registros": len(records),
        "con_ficha_de_resumen": len(by_doi),
        "pendientes_de_cribado": len(records) - len(by_doi),
        "exclusiones_documentadas": 0,
        "orden_inicial": "Título en orden alfabético; desempate por identificador",
        "nota": "La búsqueda es limitada y acumulativa. Las fichas son lecturas de resúmenes, no de textos completos. Los registros sin ficha siguen pendientes; no tienen razones de exclusión inventadas.",
        "consultas_ultima_ejecucion": candidates["queries"],
        "registros": records,
    }
    DEST.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(records)} decisions to {DEST}: {len(by_doi)} abstract fichas, {len(records)-len(by_doi)} pending")


if __name__ == "__main__":
    main()
