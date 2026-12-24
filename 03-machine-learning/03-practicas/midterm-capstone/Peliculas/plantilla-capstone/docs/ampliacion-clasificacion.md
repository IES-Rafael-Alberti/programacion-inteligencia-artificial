# Ampliación opcional: clasificación de valoraciones

> **Borrador para revisión docente.** Esta ampliación no está publicada ni sustituye al enunciado o la rúbrica definitivos.

Esta ampliación puede aportar **hasta 1 punto** dentro del reparto confirmado del capstone. Es opcional: sin realizar ninguna ampliación, la puntuación máxima es 8. Los descriptores de sus cinco niveles quedaron aprobados (22/12) y están registrados en el borrador del enunciado; si la realizas, registrarás sus evidencias en `docs/ampliacion-1-resultados.md`. Siguen pendientes la publicación, las fechas y los demás detalles de evaluación.

## Problema

A partir de las **valoraciones observadas** de MovieLens, predice si la valoración de un usuario a una película será:

| Clase | Valoración observada |
|---|---|
| Alta | 4 estrellas o más |
| No alta | Menos de 4 estrellas |

Una valoración ausente no es una valoración negativa: no la conviertas en un ejemplo de la clase «no alta». Este ejercicio no predice qué películas verá el usuario.

Reutiliza la preparación y los cortes temporales comunes. La clasificación añade un objetivo distinto al de regresión; no necesita una segunda descarga ni repetir la preparación de los datos.

## Para completar la ampliación

- [ ] Explicar cómo se construye la etiqueta y mostrar el reparto de clases en entrenamiento.
- [ ] Construir un clasificador y compararlo en las mismas filas de validación con una referencia sencilla, por ejemplo, predecir siempre la clase más frecuente del entrenamiento.
- [ ] Entrenar sin usar como entrada la valoración que genera la etiqueta ni información posterior a la predicción. Explicar cómo se previene la fuga, también al generar características.
- [ ] Elegir una métrica de clasificación, explicar qué mide y por qué es apropiada, comparar el clasificador con la referencia e interpretar el resultado.

El test de clasificación es **opcional para entregar la ampliación**. Solo se opta a **1 punto** si se alcanza el nivel avanzado y se realiza una evaluación válida en test. Sin test o con test inválido, el máximo de clasificación es **0,75 puntos**; se aplica la rúbrica a las evidencias fiables, sin validar métricas contaminadas. Explicar el fallo se reconoce como comprensión, sin deducción adicional ni efecto sobre la puntuación de regresión.

Usa validación para elegir el procedimiento. Si se realiza evaluación final, fija antes el modelo de clasificación y evalúalo en el test reservado sin volver a elegirlo con ese resultado; no mezcles esa evaluación con la del modelo de regresión.

## Pistas opcionales

- ¿Acertar muchas valoraciones basta para detectar bien las valoraciones altas si las clases están desequilibradas?
- Si un usuario no tiene historial de entrenamiento, ¿qué información puede utilizar tu clasificador sin mirar el futuro?

No se exige un algoritmo concreto ni se proporciona una solución en la plantilla. Consulta el [protocolo común](protocolo.md).
