# observatorio

NeuroLearningLab conecta investigación abierta sobre neurodesarrollo y aprendizaje con preguntas que puedan contrastarse. Sitio público: https://neurolearninglab.online/

## Del registro a una pregunta comprobable

`estudios.html` muestra el catálogo acumulado y el estado de **cada** registro; `matriz.html` muestra fichas legibles en móvil y enlaza de vuelta al catálogo. `investigacion.html` es el primer cuaderno: conecta dos textos completos accesibles con una inferencia propia, una hipótesis falsable y los pasos necesarios para probarla. El [protocolo de producción de conocimiento](docs/produccion-conocimiento-v1.md) separa resultados de los artículos, inferencias del proyecto y futuros datos propios.

La edición inicial del catálogo tiene 50 fichas basadas en resúmenes y 123 registros pendientes de cribado, no excluidos. Ninguna de esas fichas equivale a verificación del texto completo. Consulta `docs/criterio-matriz-v1.md` para la selección, el orden y sus límites. Los dos textos completos enlazados en el primer cuaderno se consultaron por separado; no convierten al corpus en una revisión sistemática ni validan una hipótesis.

`python scripts/build_study_matrix.py` actualiza metadatos y el indicador de acceso desde Europe PMC y OpenAlex. Las paráfrasis editoriales están en `data/matrix_summaries.psv`. Después, `python scripts/build_selection_ledger.py` genera el vínculo entre corpus y fichas. El flujo semanal actualiza metadatos y catálogo; todavía no genera automáticamente nuevas fichas, evalúa calidad ni analiza textos completos. El cuaderno exige comprobaciones editoriales y una prueba independiente antes de declarar un nuevo hallazgo.

Publicación de NeuroLearningLab: [Lidera el cambio educativo con IA](https://neurolearninglab.online/libro.html), guía visual de Fabio Antonio González Mendieta para diseñar proyectos educativos medibles.
