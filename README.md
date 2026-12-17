# observatorio
Observatorio abierto de evidencia sobre neurodesarrollo, aprendizaje e intervenciones clínicas, educativas y tecnológicas.

Sitio público: https://neurolearninglab.online/

Publicación de NeuroLearningLab: [Lidera el cambio educativo con IA](https://neurolearninglab.online/libro.html), una guía visual de Fabio Antonio González Mendieta para diseñar proyectos educativos medibles.

## Del registro a la ficha

`index.html` explica el proceso. `estudios.html` muestra el catálogo acumulado y
el estado de **cada** registro; `matriz.html` muestra las fichas en campos legibles
en móvil y enlaza de vuelta al catálogo. La primera edición tiene 50 fichas
basadas en resúmenes y 123 registros pendientes de cribado, no excluidos.
Consulta `docs/criterio-matriz-v1.md` para conocer la selección, el orden y sus límites.

`python scripts/build_study_matrix.py` actualiza metadatos y el indicador de acceso
desde Europe PMC y OpenAlex. Las paráfrasis editoriales se mantienen en
`data/matrix_summaries.psv`. Después, `python scripts/build_selection_ledger.py`
genera el vínculo entre todo el corpus y las fichas. El flujo semanal actualiza
metadatos y el catálogo; todavía no genera automáticamente nuevas fichas ni
analiza los textos completos.
