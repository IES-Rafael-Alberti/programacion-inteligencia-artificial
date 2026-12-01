# Titanic: del almacenamiento al pipeline

**Sesión:** miércoles 2 de diciembre de 2026, 15:30–17:30, hora peninsular. Esta entrega de **PIA** se califica sobre 10 y es independiente de la entrega de SBD y del cuestionario.

## Trabajo

1. Utiliza el `titanic.csv` descargado y verificado en SBD. Su SHA-256 debe ser `8331e5a2532f5fdb66153a8fc053df08a7dc9d2584f246c7fb1752f0a7139ca5`. Si falla AWS, puedes usar la copia de respaldo `03-machine-learning/03-practicas/titanic.csv` del repositorio de PIA, tras verificar la misma huella. Explica la incidencia y el origen real: esta alternativa no penaliza PIA. RustFS solo procede si ya está habilitado y probado por el profesor.
2. Copia `03-machine-learning/02-ejemplos/15-preprocesado-pipelines-titanic.ipynb` con el nombre **`cuaderno-15.ipynb`** y coloca el CSV verificado junto a esa copia. Selecciona el kernel `pia-ud2`.
3. Ejecuta las celdas en orden y conserva sus salidas. La primera celda de código busca el CSV, comprueba su SHA-256, lo lee y verifica dimensiones y clases; comprueba en la salida la ruta utilizada y que coincide con tu archivo verificado. Si la huella no coincide, detente y recupera el original.
4. Trabaja el recorrido del cuaderno: variables `Age`, `Fare` y `Sex`; separación estratificada antes del ajuste; imputación y escalado numéricos, codificación categórica y regresión logística en el pipeline; comprobaciones de train/test, predicción, comparación con la base y categoría no vista. Ejecuta la comparación de la sección 7 primero con mediana y después con media, como indica el cuaderno.
5. Completa `entrega.md` con el origen real y las conclusiones obtenidas. La indicación antigua del cuaderno «No se entrega nada» queda sustituida para esta tarea por las instrucciones de entrega siguientes. Para esta actividad, la alternativa local al almacenamiento S3 es RustFS, solo si el profesor la ha probado; las menciones a MinIO en el cuaderno no se aplican.

## Entrega

Entrega en la tarea de PIA exactamente **`entrega.md` y `cuaderno-15.ipynb` ejecutado**, con sus salidas. No subas el CSV, datos, credenciales, claves ni tokens. La entrega de SBD y el cuestionario son independientes.

## Rúbrica (10 puntos)

| Criterio | Puntos |
|---|---:|
| Uso efectivo del CSV verificado: salida de carga, ruta y huella coherentes con el origen declarado | 2 |
| Selección de variables, separación train/test y explicación de la prevención de fuga de datos | 2 |
| Preprocesado y pipeline ejecutados: imputación, escalado y codificación; comprobaciones y valores aprendidos | 2 |
| Modelo y resultados: predicciones, comparación con la base y categoría no vista, con interpretación | 2 |
| Comparación reproducible mediana/media de la sección 7 y conclusiones a partir de las salidas | 1 |
| Formato exacto: solo `entrega.md` y `cuaderno-15.ipynb` ejecutado, con esos nombres | 1 |
| **Total** | **10** |

Se evalúa el trabajo de PIA, no se vuelven a puntuar las operaciones de S3 ni el informe de SBD. La copia de respaldo verificada no reduce la puntuación de PIA.
