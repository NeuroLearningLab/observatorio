# Matriz inicial de publicaciones relacionadas con TDAH

**Edición inicial:** 17 de diciembre de 2026. **Estado:** lectura descriptiva de resúmenes, no revisión sistemática.

**Corrección del 20 de diciembre de 2026:** la muestra se preparó sin una pregunta de investigación definida y no puede justificar por sí sola un vacío científico. La hipótesis presentada el 19 de diciembre a partir de dos artículos se retiró; consulta el [estado de investigación](https://neurolearninglab.online/investigacion.html) y el [registro de la corrección](produccion-conocimiento-v1.md). Las 50 fichas mantienen su función descriptiva.

## Recorrido entre páginas y datos

1. La búsqueda automática agrega registros a `data/candidates.json`. La página de inicio explica el flujo y sus límites.
2. `scripts/build_selection_ledger.py` une ese catálogo con las fichas por DOI y publica `data/selection_ledger.json`. La página `estudios.html` muestra **todos** los registros acumulados y el estado de cada uno.
3. `data/matrix_summaries.psv` contiene notas editoriales en español basadas en resúmenes. `scripts/build_study_matrix.py` agrega metadatos, fuente del resumen y señal de acceso a `data/study_matrix.json` y `.csv`. `matriz.html` presenta cada ficha en campos legibles y enlaza de vuelta a su registro.
4. La lectura del texto completo, la evaluación de calidad, la comparación entre estudios y las nuevas propuestas de conocimiento son tareas posteriores; no se infieren automáticamente de las fichas actuales.

## Corpus y selección

La fuente es `data/candidates.json`, generado por las búsquedas piloto de PubMed y OpenAlex. Contenía 173 registros **acumulados a través de ejecuciones** cuando se preparó esta edición. Cada consulta reciente trae como máximo 50 resultados por fuente y se declara cuando el total informado por la fuente supera ese límite; por ello pueden faltar trabajos pertinentes. Al corte del 20 de diciembre, la última ejecución informó 380 coincidencias en PubMed y 2727 en OpenAlex, de las que se descargaron hasta 50 por fuente. Los registros se fusionan por DOI o identificador de fuente.

La selección editorial inicial contiene 50 publicaciones: 43 mencionan TDAH en el título y siete tratan el tema dentro de su resumen en un contexto relacionado. Se priorizó que hubiera un resumen sustantivo disponible para completar las columnas; se evitaron correcciones, fichas breves y fechas de publicación posteriores a la edición. El acceso abierto **no** fue requisito. El registro de selección marca en cada una de las 50 fichas si el título explicita TDAH o si el resumen trata el tema dentro de un contexto conexo. Esto describe el proceso de esta primera muestra; no constituye una estrategia de inclusión exhaustiva ni un juicio de calidad.

Los 123 registros restantes **no fueron excluidos**: siguen pendientes de cribado individual y no tienen una razón de exclusión. Entre ellos puede haber publicaciones relevantes que merezcan una ficha futura. Esta muestra inicial no es exhaustiva, representativa ni una evaluación comparativa de calidad. La lista exacta de DOI y los textos de las fichas se encuentran en `data/matrix_summaries.psv`; las consultas y límites originales permanecen en `data/candidates.json`. Cuando se establezca un criterio formal, cada decisión de exclusión deberá quedar vinculada al registro y a una razón comprobable.

## Orden y estados

El catálogo `estudios.html` se ordena alfabéticamente por título, con el identificador como desempate. `matriz.html` ordena inicialmente por fecha de publicación descendente, con el título como desempate; también ofrece orden alfabético. Ninguno de estos órdenes es un ranking científico.

**Detectado** significa que hay metadatos en una consulta. **Pendiente de cribado** significa que aún no se ha evaluado ese registro individualmente. **Ficha de resumen** significa que se consultó un resumen bibliográfico y se redactó una paráfrasis. **Lectura de texto completo y verificación** exigirán acceso legítimo, revisión de métodos/resultados y registro de posibles discrepancias. Actualmente hay cero exclusiones documentadas y ninguna ficha se declara verificada a texto completo.

## Lectura y trazabilidad

Las fichas en español son paráfrasis de resúmenes recuperados mediante Europe PMC o el índice de resúmenes de OpenAlex. No se ha analizado el texto completo del conjunto de los 50 trabajos. Dos textos se consultaron por separado el 19 de diciembre, pero sus fichas siguen basadas en resúmenes y la hipótesis que se intentó derivar de ellos fue retirada. Las preguntas orientadoras son reformulaciones para comparar artículos; no se presentan como preguntas textuales de sus autores. Las cifras y límites incluidos proceden de los resúmenes de los artículos enlazados.

La columna «Bibliografía del estudio» cita la **publicación analizada** con DOI. No pretende reconstruir las referencias que cita cada artículo: eso requiere consultar su texto completo. Las conclusiones sintetizan lo que informa el resumen y, cuando procede, aclaran qué inferencia no permite el diseño.

## Acceso e idioma

La matriz conserva el idioma identificado por OpenAlex. El indicador de acceso abierto, la posible licencia y la ubicación de una copia provienen de OpenAlex. Son metadatos, no una comprobación de descarga efectiva ni un permiso universal para reutilizar el texto. «Sin copia abierta identificada» no significa que sea imposible acceder al artículo por biblioteca, autor u otra vía. La matriz deja visible ese límite en cada fila.

## Actualización

`python scripts/build_study_matrix.py` refresca metadatos bibliográficos e indicadores de acceso de las fichas, sin almacenar ni publicar los resúmenes originales. Después, `python scripts/build_selection_ledger.py` vincula la matriz con todo el catálogo. Los textos en español se mantienen en `data/matrix_summaries.psv`. Nuevos artículos necesitan lectura y una nueva ficha antes de incorporarse. La siguiente fase es recuperar textos completos autorizados, registrar resultados y referencias internas con pasajes verificables, valorar calidad, documentar exclusiones y entonces comparar hallazgos entre trabajos.

Fuentes metodológicas: [PRISMA 2020](https://www.prisma-statement.org/prisma-2020) y [Cochrane, búsqueda y selección de estudios](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04). Estas guías orientan mejoras futuras; esta matriz **no declara cumplimiento** de sus requisitos para revisión sistemática.
