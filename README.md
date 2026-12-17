# observatorio
Observatorio abierto de evidencia sobre neurodesarrollo, aprendizaje e intervenciones clínicas, educativas y tecnológicas.

## Matriz inicial

`matriz.html` presenta 50 publicaciones relacionadas con TDAH. Sus fichas en español
se basan en resúmenes bibliográficos y conservan DOI, idioma, fuente del resumen,
indicación de acceso abierto y límite de lectura. Consulta
`docs/criterio-matriz-v1.md` para conocer la selección y sus límites.

`python scripts/build_study_matrix.py` actualiza metadatos y el indicador de acceso
desde Europe PMC y OpenAlex. Las paráfrasis editoriales se mantienen en
`data/matrix_summaries.psv`. El flujo semanal actualiza la matriz junto con el
corpus; todavía no genera automáticamente nuevas fichas ni analiza los textos
completos.
