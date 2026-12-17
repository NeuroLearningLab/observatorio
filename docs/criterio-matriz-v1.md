# Matriz inicial de publicaciones relacionadas con TDAH

**Edición:** 17 de diciembre de 2026. **Estado:** lectura descriptiva de resúmenes, no revisión sistemática.

## Corpus y selección

La fuente es `data/candidates.json`, generado por las búsquedas piloto de PubMed y OpenAlex. Contenía 173 registros cuando se preparó esta matriz. La selección editorial inicial contiene 50 publicaciones: 43 mencionan TDAH en el título y siete tratan el tema dentro de su resumen en un contexto relacionado. Se priorizó que hubiera un resumen sustantivo disponible. Se evitaron correcciones, fichas sin información para las columnas y registros fechados después del día de edición. El acceso abierto **no** fue requisito de selección.

Los 123 registros restantes no recibieron una evaluación individual de elegibilidad ni una razón de exclusión. Esta muestra inicial no es exhaustiva, representativa ni una evaluación comparativa de la calidad de los estudios. La lista exacta de 50 DOI y los textos de las fichas se encuentran en `data/matrix_summaries.psv`; las consultas y límites originales permanecen en `data/candidates.json`.

## Lectura y trazabilidad

Las fichas en español son paráfrasis de resúmenes recuperados mediante Europe PMC o el índice de resúmenes de OpenAlex. No se ha analizado el texto completo de los 50 trabajos. Las preguntas orientadoras son reformulaciones para comparar artículos; no se presentan como preguntas textuales de sus autores. Las cifras y límites incluidos proceden de los resúmenes de los artículos enlazados.

La columna «Bibliografía del estudio» cita la **publicación analizada** con DOI. No pretende reconstruir las referencias que cita cada artículo: eso requiere consultar su texto completo. Las conclusiones sintetizan lo que informa el resumen y, cuando procede, aclaran qué inferencia no permite el diseño.

## Acceso e idioma

La matriz conserva el idioma identificado por OpenAlex. El indicador de acceso abierto, la posible licencia y la ubicación de una copia provienen de OpenAlex. Son metadatos, no una comprobación de descarga efectiva ni un permiso universal para reutilizar el texto. «Sin copia abierta identificada» no significa que sea imposible acceder al artículo por biblioteca, autor u otra vía. La matriz deja visible ese límite en cada fila.

## Actualización

`python scripts/build_study_matrix.py` refresca metadatos bibliográficos e indicadores de acceso de las 50 fichas, sin almacenar ni publicar los resúmenes originales. Los textos en español se mantienen en `data/matrix_summaries.psv`. Nuevos artículos necesitan lectura y una nueva ficha antes de incorporarse. La siguiente fase es recuperar textos completos autorizados, registrar resultados y referencias internas con pasajes verificables, y entonces comparar hallazgos entre trabajos.

Fuentes metodológicas: [PRISMA 2020](https://www.prisma-statement.org/prisma-2020) y [Cochrane, búsqueda y selección de estudios](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04). Estas guías orientan mejoras futuras; esta matriz **no declara cumplimiento** de sus requisitos para revisión sistemática.
