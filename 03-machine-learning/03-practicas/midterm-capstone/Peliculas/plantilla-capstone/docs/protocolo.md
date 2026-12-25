# Protocolo de datos y evaluación

**Borrador no publicado.** Este protocolo acompaña al [recorrido](recorrido.md); las condiciones de entrega y evaluación ya están fijadas (cierre el 27/01/2027 a las 23:59) y queda pendiente únicamente la autorización de publicación y distribución.

## Separación temporal

Usa MovieLens 32M completo y asigna cada valoración según su instante en UTC:

| Conjunto | Intervalo |
|---|---|
| Entrenamiento | Antes del 01/01/2022 a las 00:00 UTC |
| Validación | Desde el 01/01/2022 a las 00:00 UTC, inclusive, hasta antes del 01/01/2023 a las 00:00 UTC |
| Test | Desde el 01/01/2023 a las 00:00 UTC, inclusive |

Comprueba y documenta los límites, la asignación y los recuentos sin examinar la distribución ni los resultados de test durante el desarrollo. Una valoración ausente no equivale a una valoración baja ni a una preferencia negativa.

## Evitar fugas

- El conjunto original completo se distribuirá desde el inicio. **El test está apartado del flujo habitual, pero no está protegido físicamente**: respetar la reserva es una decisión consciente y verificable del proceso.
- Realiza el análisis exploratorio solo sobre entrenamiento. Ajusta modelos, preprocesadores, estadísticas y agregados exclusivamente con entrenamiento.
- En el escenario principal, los perfiles y estadísticas quedan **congelados** tras el entrenamiento: no los actualices con valoraciones de validación ni de test.
- Los agregados calculados con todo entrenamiento no simulan una predicción cronológica para cada fila dentro de entrenamiento. No los presentes como si solo usaran el pasado de cada una de esas filas.
- Justifica la disponibilidad temporal de cada característica. Las fichas y metadatos actuales no acreditan por sí solos su disponibilidad histórica; excluye los que no puedas justificar.
- Define un tratamiento para usuarios y películas sin historial de entrenamiento; no excluyas sus valoraciones para mejorar el resultado.

**Recordatorio conceptual, como ayuda:** hay *data leakage* o fuga de datos cuando se usa información que no debería estar disponible para la decisión o predicción que se está evaluando. Por ejemplo, elegir un modelo mirando el error de test o ajustar estadísticas con valoraciones futuras puede dar una impresión demasiado optimista. Este recordatorio no añade una protección técnica: aplica los criterios anteriores de forma consciente.

## Comparación y reserva final

Compara referencias y modelo en las mismas filas de validación y con la misma métrica elegida. RMSE es una sugerencia, no una obligación: explica qué error mide la métrica, cómo se interpreta y por qué es adecuada. Si estudias otra métrica, justifica sus ventajas o límites para el problema; no compares directamente números de métricas distintas como si fueran equivalentes.

Comunica el error y el número de valoraciones globalmente y para usuarios con y sin historial de entrenamiento. Si un grupo está vacío, indícalo y no inventes una métrica para él.

Elige y fija el modelo y su procedimiento con validación. Evalúa **una sola vez** el modelo fijado sobre test al final, con los mismos desgloses y recuentos. No utilices test para reajustar ni volver a elegir el modelo.

## Perfiles congelados obligatorios y recorrido adicional progresivo

Los perfiles y estadísticas congelados son la **base común obligatoria**: se calculan con entrenamiento y no se actualizan con valoraciones de validación ni de test.

Tras completar ese escenario, quien quiera puede abordar un **recorrido adicional voluntario de perfiles progresivos**: para cada predicción se utilizaría únicamente información disponible estrictamente antes de ella, sin su propia valoración ni información futura —por ejemplo, la disponible hasta el día anterior—. Es un recorrido más complejo: exige ordenar la disponibilidad de la información y sus actualizaciones, evitar el uso del futuro y de la propia valoración y mantener una evaluación coherente en cada punto. Debe documentarse explícitamente.

Realizar ese recorrido adicional no otorga puntos anunciados: no sustituye el escenario obligatorio ni altera los criterios ya acordados del trabajo obligatorio, y las ampliaciones puntuadas siguen siendo la clasificación y el agrupamiento. No utilices el test para volver a seleccionar o ajustar el modelo principal en ningún caso. La evaluación concreta del recorrido progresivo queda pendiente de decisión.
