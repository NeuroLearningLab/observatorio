# Estado metodológico y corrección del piloto

**Corte:** 20 de diciembre de 2026. **Responsable editorial:** NeuroLearningLab. **Estado:** no hay pregunta de investigación fundamentada ni resultados originales. Este documento registra el error de enfoque y las decisiones que aún deben tomarse.

## Qué corregimos

El 19 de diciembre de 2026 publicamos una hipótesis y un «modelo conceptual» sobre contexto, experiencia del estudiante y participación escolar. Se escogieron dos artículos accesibles del catálogo y se leyeron sus textos completos: Lee y colaboradores, DOI [10.1111/1471-3802.70192](https://doi.org/10.1111/1471-3802.70192), y Salmi y colaboradores, DOI [10.1111/dmcn.70628](https://doi.org/10.1111/dmcn.70628). Ninguno de esos pasos justificó la elección del problema, comprobó que la combinación fuera original o estableció que esas dos fuentes fueran suficientes. Además, sus poblaciones y métodos difieren.

**Decisión:** retiramos la hipótesis y el modelo como agenda de NeuroLearningLab. Mantuvimos los artículos en el inventario, las fichas como paráfrasis de sus resúmenes y la corrección en `investigacion.html`. La página anterior sigue visible en el [historial del repositorio](https://github.com/NeuroLearningLab/observatorio/blob/9bcf4016ec146e363079fdff8248edd1dd71e3ed/investigacion.html). La corrección no equivale a excluir esos artículos ni desacreditar sus resultados.

## Auditoría de la muestra actual

Al corte del 20 de diciembre, `data/candidates.json` contiene 173 registros acumulados; `data/study_matrix.json`, 50 fichas de resúmenes; y `data/selection_ledger.json`, 123 registros sin cribado individual y cero exclusiones documentadas. La selección inicial priorizó 43 títulos que mencionan TDAH y siete trabajos conexos con resumen sustantivo. No se hizo sobre una pregunta y un criterio de elegibilidad fijados de antemano. La descripción detallada está en [`criterio-matriz-v1.md`](criterio-matriz-v1.md).

La última ejecución registrada informó 380 coincidencias en PubMed y 2727 en OpenAlex, pero recuperó hasta 50 de cada fuente. Usa ventanas recientes y mezcló ejecuciones, de modo que 173 no es el universo de estudios pertinentes ni un denominador de selección para una revisión. Las fichas aún no evalúan riesgo de sesgo, textos completos, resultados contradictorios ni certeza de un cuerpo de evidencia. El indicador de acceso abierto es un metadato y requiere comprobar copia y condiciones de uso.

**Sesgos y vacíos de este piloto:** recencia, límites de recuperación, términos de TDAH, cobertura de solo dos servicios, disponibilidad de resumen y selección editorial posterior a ver títulos/resúmenes. No sabemos todavía si otros idiomas, disciplinas, diseños, estudios más antiguos o resultados negativos alterarían cualquier inferencia. No llamaremos «vacío científico» a una ausencia dentro de esta muestra.

## Decisiones necesarias antes de una pregunta

1. **Problema:** identificar un fenómeno y una consecuencia que importe estudiar, con población y contexto definidos. Registrar de quién surge la preocupación y contrastarla con las perspectivas de quienes la viven y de quienes la investigan.
2. **Estado de conocimiento:** buscar revisiones y estudios pertinentes, incluidos resultados contrarios y explicaciones alternativas. Documentar ecuaciones de búsqueda, fuentes, fechas, idiomas, límites, duplicados y criterios de elegibilidad fijados previamente. Registrar cada exclusión con razón.
3. **Incertidumbre real:** clasificar si falta investigación, si la evidencia es contradictoria, si la medición es insuficiente o si los resultados no se trasladan al contexto de interés. Comprobar si una pregunta semejante ya fue respondida. La ausencia en el catálogo piloto no demuestra originalidad.
4. **Pregunta y diseño:** enunciar qué se quiere explicar o estimar, para quién, frente a qué comparación y con qué resultado observable. Elegir el método capaz de responderlo. Para trabajos con personas, prever evaluación ética, consentimiento y protección de datos antes de recolectarlos.
5. **Resultado:** publicar método, decisiones, datos o análisis compartibles, incertidumbre, limitaciones y resultados tanto favorables como nulos. Diferenciar una propuesta conceptual de una observación propia contrastada.

La automatización puede recuperar referencias, detectar duplicados y señalar posibles discrepancias para revisar. No determina la importancia del problema, la calidad de una fuente ni la originalidad de una idea. Cualquier nueva pregunta o afirmación pública debe tener una justificación que pueda auditarse.

## Referencias de método

[PRISMA 2020](https://www.prisma-statement.org/prisma-2020) sirve para informar con transparencia una revisión sistemática, incluidos pregunta, selección y exclusiones; no convierte este piloto en una revisión ni sustituye el diseño del estudio. El [proceso de la James Lind Alliance](https://www.jla.nihr.ac.uk/about-the-james-lind-alliance/downloads/JLA%20PSP%20process%20complete_final2.pdf) ilustra cómo recoger incertidumbres relevantes y comprobar si ya han sido respondidas antes de priorizarlas. La futura metodología se escogerá según el problema, no para legitimar retrospectivamente la lista actual.
