# observatorio

NeuroLearningLab mantiene un inventario abierto sobre neurodesarrollo y aprendizaje: https://neurolearninglab.online/

## Estado de investigación

**A 20 de diciembre de 2026 no hay una pregunta de investigación fundamentada ni un resultado original validado.** La hipótesis y el modelo conceptual publicados el 19 de diciembre a partir de dos artículos se retiraron. Consulta la [corrección pública](https://neurolearninglab.online/investigacion.html) y el [registro metodológico](docs/produccion-conocimiento-v1.md). El historial de Git conserva la versión corregida para que el cambio sea trazable.

El catálogo `estudios.html` muestra los registros acumulados y el estado de cada uno. `matriz.html` contiene fichas basadas en resúmenes, legibles en móvil y enlazadas al catálogo. La selección inicial de 50 fichas priorizó disponibilidad de resúmenes sobre TDAH o temas conexos; 123 registros siguen pendientes de cribado individual. Las búsquedas recientes estaban truncadas. La [descripción de la muestra](docs/criterio-matriz-v1.md) documenta sus límites. Haber consultado aparte los textos completos de dos artículos no convierte esa muestra en una síntesis de la frontera del campo.

`python scripts/build_study_matrix.py` actualiza metadatos e indicadores de acceso desde Europe PMC y OpenAlex. Las paráfrasis editoriales permanecen en `data/matrix_summaries.psv`. `python scripts/build_selection_ledger.py` vincula fichas y catálogo. El flujo semanal recupera referencias y refresca datos; no decide cuál es un problema relevante, no establece originalidad, no evalúa sesgo ni produce hallazgos.

Una nueva investigación debe partir de un problema delimitado y de la comprobación de lo que ya se sabe, con criterios de selección fijados antes de interpretar resultados. Solo entonces corresponde formular una pregunta y elegir el método para responderla.

Publicación de NeuroLearningLab: [Lidera el cambio educativo con IA](https://neurolearninglab.online/libro.html), guía visual de Fabio Antonio González Mendieta para diseñar proyectos educativos medibles.

## Artículos

[¿Aporta beneficio la educación adaptada después de la abstinencia de alcohol?](https://neurolearninglab.online/educacion-adaptada-abstinencia-alcohol.html) (Fabio Antonio González Mendieta, 23 de diciembre de 2026) es una síntesis narrativa exploratoria de la continuidad del cuidado y el contexto social en estudios 2024–2026. El [texto y sus referencias](docs/articulo-educacion-adaptada-abstinencia-alcohol-2026.md) se conservan en el repositorio. La búsqueda de Europe PMC recuperó 655 registros brutos, no 655 estudios incluidos. Esta línea no se suma al inventario piloto de TDAH y no constituye un metaanálisis ni una revisión sistemática.
