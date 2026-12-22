# Recorrido de trabajo: ocho etapas

**Borrador no publicado.** Sigue el [protocolo de datos y evaluación](protocolo.md). El documento prevalente de la tarea es el [enunciado del proyecto](../ProyectoIntegrador_AnalisisValoracionesPeliculas.md): ante cualquier diferencia con este recorrido, manda el enunciado y su rúbrica. Las mini tareas siguientes están previstas para el futuro enunciado; ayudan a organizar el trabajo, pero marcar casillas no determina por sí solo la calificación. La rúbrica del borrador del enunciado —con los descriptores de los cinco criterios aprobados el 22/12 y sin publicar todavía— valorará las evidencias y su calidad. Las pistas son opcionales.

## 1. Comprender el problema

**Criterios**

- [ ] Explicar para quién puede ser útil estimar una valoración individual de 0,5 a 5 estrellas y definir qué se predice.
- [ ] Delimitar que el resultado no mide la ordenación de un catálogo ni qué película verá una persona.

**Pistas opcionales:** piensa en qué información podría ayudar y en qué no cuentan las valoraciones observadas.

## 2. Comprender los datos

**Criterios**

- [ ] Reservar validación y test por fecha antes del análisis exploratorio; explorar únicamente entrenamiento.
- [ ] Describir qué representa una fila y examinar escala, fechas, usuarios, películas, historiales y calidad de los datos de entrenamiento.
- [ ] Distinguir una valoración ausente de una valoración baja.

**Pistas opcionales:** observa si todas las personas y películas acumulan una cantidad similar de valoraciones.

## 3. Preparar los datos

**Criterios**

- [ ] Documentar y comprobar los cortes exactos del [protocolo](protocolo.md), las variables y su disponibilidad temporal.
- [ ] Ajustar transformaciones, estadísticas y agregados únicamente con entrenamiento y congelar los perfiles para validación y test.
- [ ] Explicar cómo se tratarán usuarios y películas sin historial y cómo se evita la fuga.

**Pistas opcionales:** comprueba si alguna característica parece disponible ahora pero no puedes acreditar que lo estuviera históricamente.

## 4. Construir referencias

**Criterios**

- [ ] Construir una referencia de media global y otra de media por película a partir de entrenamiento.
- [ ] Explicar ambas y recurrir a la media global cuando una película no tenga historial.
- [ ] Compararlas en las mismas valoraciones de validación con la métrica elegida.

**Pistas opcionales:** considera cuánto puede representar una media basada en una sola valoración y si convendría acercarla a la media global.

## 5. Construir un modelo

**Criterios**

- [ ] Construir al menos un modelo que incorpore información del usuario, ajustado solo con entrenamiento.
- [ ] Explicar qué información utiliza y cómo responde ante un usuario sin historial.
- [ ] Compararlo con las referencias en las mismas valoraciones de validación y explicar si mejora y en qué casos.

**Pistas opcionales:** considera si algunas personas tienden a valorar por encima o por debajo de lo habitual para las películas que ven.

## 6. Validar y elegir

**Criterios**

- [ ] Comparar referencias y modelo usando las mismas filas y métrica; explicar qué mide el error, su interpretación y su adecuación. RMSE es sugerida, no obligatoria.
- [ ] Comunicar el error y los recuentos de valoraciones globalmente y para usuarios con y sin historial de entrenamiento.
- [ ] Explicar si hay mejora y para quién; justificar la elección sin consultar test.

**Pistas opcionales:** una mejora global puede ocultar un comportamiento distinto para usuarios nuevos.

## 7. Evaluar en test

**Criterios**

- [ ] Fijar primero el modelo y el procedimiento elegidos y evaluar el test una sola vez, sin reajustar ni elegir de nuevo.
- [ ] Comunicar error y recuentos globales y para usuarios con y sin historial; comparar con validación.
- [ ] Explicar posibles diferencias, conclusiones y límites del resultado.

**Pistas opcionales:** piensa qué podría haber cambiado entre ambos períodos.

## 8. Reflexionar

**Criterios**

- [ ] Resumir qué modelo se eligió y por qué, apoyándose en los resultados.
- [ ] Identificar al menos una limitación de los datos y otra de la evaluación.
- [ ] Proponer una mejora o pregunta futura sin presentarla como comprobada.

**Pistas opcionales:** considera qué información y evaluación adicionales necesitarías para recomendar películas ordenadas.
