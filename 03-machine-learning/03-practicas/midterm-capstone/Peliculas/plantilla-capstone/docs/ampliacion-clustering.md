# Ampliación opcional: agrupar películas

> **Borrador para revisión docente.** Esta ampliación no está publicada ni sustituye al enunciado o la rúbrica definitivos.

Esta ampliación puede aportar **hasta 1 punto** dentro del reparto confirmado del capstone. Es opcional: sin realizar ninguna ampliación, la puntuación máxima es 8. Los descriptores de sus cinco niveles quedaron aprobados (22/12) y están registrados en el borrador del enunciado; si la realizas, registrarás sus evidencias en `docs/ampliacion-2-resultados.md`. Siguen pendientes la publicación, las fechas y los demás detalles de evaluación.

## Problema

Agrupa películas según características construidas con las valoraciones de **entrenamiento**, por ejemplo, su valoración media y su número de valoraciones. Explica qué representan los grupos obtenidos y qué los diferencia según esas características.

Reutiliza la preparación y los cortes temporales comunes. No uses valoraciones de validación ni de test para construir las características o los grupos. No necesitas una segunda descarga ni repetir la preparación de los datos.

## Para completar la ampliación

- [ ] Explicar las variables elegidas para representar cada película y cómo se obtienen a partir de entrenamiento.
- [ ] Explicar su preparación y aplicar un método de agrupación, justificando las decisiones tomadas.
- [ ] Mostrar el tamaño de cada grupo y sus características, con evidencia suficiente para comparar unos grupos con otros.
- [ ] **Interpretar qué es cada grupo** a partir de sus características y explicar en qué se diferencia de los demás; reconocer al menos una limitación de esa interpretación.

Los grupos dependen de las variables y decisiones utilizadas: no se convierten automáticamente en géneros ni demuestran similitud de contenido. Una media basada en pocas valoraciones también puede ser poco fiable. Si el método deja películas sin asignar, indica cuántas y cómo las has tratado, sin presentarlas como un grupo interpretado automáticamente.

## Pistas opcionales

- ¿Qué diferencia hay entre una película con una media alta y pocas valoraciones y otra con la misma media y muchas?
- Si las variables tienen escalas diferentes, ¿cómo podría afectar eso a la agrupación?

No se exige un algoritmo concreto ni se proporciona una solución en la plantilla. Consulta el [protocolo común](protocolo.md).
