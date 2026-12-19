# Producción de conocimiento — protocolo de trabajo 1

**Fecha:** 19 de diciembre de 2026. **Responsable editorial:** NeuroLearningLab. **Estado:** método en desarrollo; no es una revisión sistemática ni un protocolo de investigación aprobado por un comité de ética.

## Resultado que buscamos

Cada cuaderno debe responder una pregunta acotada y producir una proposición propia que pueda ser refutada. Una combinación novedosa de artículos puede generar una **hipótesis**; solo los análisis y datos que la contrasten permiten comunicar un hallazgo de NeuroLearningLab. Cada versión conservará tanto resultados positivos como nulos.

Los libros, artículos y herramientas se derivan de estos cuadernos. No convertimos fichas de resúmenes en recomendaciones o instrumentos validados.

## Cadena rastreable

| Etapa | Entrada | Salida pública | Revisión necesaria |
| --- | --- | --- | --- |
| Búsqueda | Pregunta y estrategia fechada | Consultas, límites, registros y duplicados | Comprobar truncamiento y fuentes omitidas |
| Cribado | Registros recuperados | Incluido, excluido con razón, o pendiente | Elegibilidad por pregunta; registrar discrepancias |
| Lectura | Texto completo accesible legítimamente | Ficha con secciones/páginas, resultados y límites | Verificar cada paráfrasis contra la fuente |
| Contraste | Fichas comparables | Coincidencias, diferencias, riesgo de sesgo y vacíos de este corpus | Separar poblaciones, diseños y desenlaces |
| Propuesta | Contraste más búsqueda de antecedentes | Inferencia propia, predicción y resultado que la refutaría | No llamar «nuevo» a algo ya publicado |
| Prueba | Protocolo fijado antes de resultados | Datos o análisis, incertidumbre, limitaciones y materiales compartibles | Ética, privacidad, revisión humana y replicación |

El trabajo automático puede localizar registros, sugerir agrupaciones y preparar borradores con enlaces a sus fuentes. La elegibilidad, la lectura verificable, el juicio sobre sesgo, la interpretación, la novedad y la aprobación editorial quedan documentados por personas. Una salida automática no asciende por sí sola de «resumen» a «hallazgo».

## Campos mínimos de cada cuaderno

1. Identificador, versión, fecha, responsable y estado: **pregunta**, **hipótesis**, **protocolo**, **resultado preliminar** o **resultado contrastado**.
2. Pregunta, población, contexto, exposición/intervención, comparación y desenlace, según corresponda.
3. Búsqueda reproducible y criterio de selección; registros incluidos, excluidos y pendientes con razones.
4. Acceso y licencia de cada texto, DOI, secciones consultadas, diseño, tamaño, resultados y limitaciones. Enlazar la ficha y el registro del catálogo.
5. Tabla de afirmaciones: «resultado publicado», «inferencia nuestra» o «dato propio»; evidencia favorable, evidencia contraria y explicación alternativa.
6. Comprobación de antecedentes de la supuesta novedad; en ausencia de ella, declarar originalidad no establecida.
7. Predicción falsable y método de prueba, incluido qué se consideraría un resultado nulo.
8. Análisis, datos disponibles, revisión editorial, cambios de versión y correcciones.

## Primer cuaderno: contexto y experiencia escolar

La primera pregunta conecta dos publicaciones del catálogo: Lee y colaboradores (DOI [10.1111/1471-3802.70192](https://doi.org/10.1111/1471-3802.70192)) y Salmi y colaboradores (DOI [10.1111/dmcn.70628](https://doi.org/10.1111/dmcn.70628)). Sus textos completos se consultaron en las páginas editoriales el 19 de diciembre de 2026. La primera estudia experiencias de estudiantes con autismo y TDAH simultáneos; la segunda compara actividad de niños con TDAH y de un grupo de comparación. No constituyen una muestra sistemática ni prueban entre sí la hipótesis que proponemos.

La pregunta y la predicción están en [el cuaderno público](https://neurolearninglab.online/investigacion.html). Para avanzar a «resultado» faltan búsqueda de antecedentes, delimitación del desenlace, protocolo, revisión ética si se estudian personas, medición y análisis independiente. No se afirmará novedad científica antes de esas comprobaciones.

El primer producto propio es un **modelo conceptual no validado** con tres dimensiones: contexto de la tarea, experiencia reportada por el estudiante y participación definida de manera independiente. La comparación propuesta añade el reporte del estudiante a un modelo inicial de actividad y contexto. La evaluación deberá reservar personas o periodos para prueba y evitar que las medidas de resultado reutilicen la actividad predictora. Una predicción sin mejora externa, o explicada por variables de confusión, no sostendría la propuesta.

## Relación con el corpus actual

`data/candidates.json` contiene detecciones acumuladas de consultas piloto truncadas; `data/selection_ledger.json` documenta estados y selección; `data/study_matrix.json` contiene fichas basadas en resúmenes. El procedimiento detallado de esa muestra está en [`criterio-matriz-v1.md`](criterio-matriz-v1.md). Esos archivos son entradas auditables para preguntas, no evidencia suficiente por sí solos para una conclusión sobre TDAH.

Referencias metodológicas: [PRISMA 2020](https://www.prisma-statement.org/prisma-2020) para transparentar la selección de estudios y [Cochrane Handbook](https://training.cochrane.org/handbook/current) para evaluar, contrastar e interpretar evidencia. Mencionarlas no implica cumplir una revisión sistemática.
