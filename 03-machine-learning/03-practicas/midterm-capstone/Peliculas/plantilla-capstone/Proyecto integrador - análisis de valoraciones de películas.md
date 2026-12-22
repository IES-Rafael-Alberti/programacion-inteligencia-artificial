# Proyecto integrador: análisis de valoraciones de películas

> **BORRADOR DOCENTE PARA REVISIÓN. No publicado ni listo para distribuir.** Los máximos de los tres bloques están acordados; las rutas, los niveles, las condiciones de entrega y el detalle de evaluación son propuestas pendientes de aprobación. Las casillas describen el trabajo, no conceden puntos automáticamente.

## Objetivo y alcance

Estima la valoración observada que una persona daría a una película, en la escala de 0,5 a 5 estrellas, con **MovieLens 32M completo**, disponible en [GroupLens](https://grouplens.org/datasets/movielens/32m/). Revisa las condiciones y licencia del conjunto. El problema no consiste en predecir qué película verá una persona ni en ordenar un catálogo o evaluar un recomendador completo. Una valoración ausente no equivale a una valoración baja.

La regresión es obligatoria y puede aportar **hasta 8 puntos**. La clasificación y el agrupamiento son ampliaciones independientes y opcionales, de **hasta 1 punto cada una**. Sin ampliaciones, el máximo es 8. La nota de la tarea se propone como suma de regresión (0–8) + clasificación (0–1) + agrupamiento (0–1), con total entre **0 y 10**; cada bloque opcional no realizado aporta 0. El desglose de puntos dentro de cada bloque y la traducción de niveles a puntos aún no están aprobados; **todavía no existe una regla operativa para calcular la nota**.

## Datos y protocolo común

Antes de explorar, separa todas las valoraciones por instante **UTC**:

| Conjunto | Intervalo |
|---|---|
| Entrenamiento | Antes del 01/01/2022 a las 00:00 UTC |
| Validación | Desde el 01/01/2022 a las 00:00 UTC, inclusive, hasta antes del 01/01/2023 a las 00:00 UTC |
| Test | Desde el 01/01/2023 a las 00:00 UTC, inclusive |

Comprueba los límites, la asignación y los recuentos sin explorar la distribución ni consultar resultados de test durante el desarrollo. El conjunto completo es accesible desde el principio: **la reserva de test es metodológica, no una protección física**. Explora solo entrenamiento; ajusta con él transformaciones, estadísticas, agregados y modelos. Mantén los perfiles y estadísticas congelados para validación y test, sin actualizarlos con valoraciones posteriores.

Justifica la disponibilidad temporal de cada variable: que un metadato figure en una ficha actual no prueba que estuviera disponible en el momento histórico de la predicción; excluye los que no puedas justificar. Distingue los agregados usados para describir entrenamiento de las características utilizadas para ajustar un modelo: los agregados de todo entrenamiento aplicados a una fila de ese mismo conjunto pueden contener **su propia etiqueta**, con riesgo de fuga; tampoco simulan necesariamente que solo se conociera el pasado de cada fila. Identifica y explica este riesgo y el tratamiento adoptado, sin dar por supuesto que los agregados lo resuelven.

Define cómo tratar usuarios y películas sin historial de entrenamiento; no elimines sus valoraciones para mejorar la métrica. Consulta el [protocolo](docs/protocolo.md) y el [recorrido](docs/recorrido.md) para ampliar estas indicaciones.

## Trabajo obligatorio: ocho etapas de regresión

### 1. Comprender el problema

- [ ] Explicar para quién puede ser útil estimar una valoración individual y definir qué se predice.
- [ ] Delimitar que el resultado no mide la ordenación del catálogo ni predice qué película verá la persona.

### 2. Comprender los datos

- [ ] Reservar validación y test por fecha antes del análisis y explorar únicamente entrenamiento.
- [ ] Describir qué representa una fila y examinar escala, fechas, usuarios, películas, historiales y calidad de los datos de entrenamiento.
- [ ] Distinguir una valoración ausente de una baja.

### 3. Preparar los datos

- [ ] Documentar y comprobar los cortes, los recuentos, las variables y su disponibilidad temporal.
- [ ] Ajustar transformaciones, estadísticas y agregados solo con entrenamiento y congelar los perfiles para validación y test.
- [ ] Explicar el tratamiento de usuarios y películas sin historial y cómo se aborda el riesgo de fuga, incluida la posible autoetiqueta en agregados de entrenamiento.

### 4. Construir referencias

- [ ] Construir y explicar una referencia de media global y otra de media por película a partir de entrenamiento.
- [ ] Usar la media global cuando una película no tenga historial.
- [ ] Comparar ambas en las mismas valoraciones de validación con la métrica elegida.

### 5. Construir un modelo

- [ ] Construir al menos un modelo que incorpore información del usuario, ajustado solo con entrenamiento.
- [ ] Explicar la información utilizada y qué ocurre cuando un usuario no tiene historial.
- [ ] Compararlo con las referencias en las mismas valoraciones de validación y explicar si mejora y en qué casos.

### 6. Validar y elegir

- [ ] Comparar referencias y modelo con las mismas filas y métrica; explicar qué error mide, cómo se interpreta y por qué es adecuada. RMSE es una opción, **no es obligatoria**; otra métrica de error justificada también es válida.
- [ ] Comunicar el error y el número de valoraciones globalmente y para usuarios con y sin historial de entrenamiento. Si un grupo está vacío, indicarlo sin inventar una métrica.
- [ ] Explicar si hay mejora y para quién; justificar la elección sin consultar test.

### 7. Evaluar en test

- [ ] Fijar primero el modelo y procedimiento elegidos y evaluar el test **una sola vez**, sin reajustar ni volver a elegir con ese resultado.
- [ ] Comunicar error y recuentos globales y para usuarios con y sin historial, e indicar los grupos vacíos; comparar con validación.
- [ ] Explicar posibles diferencias, conclusiones y límites del resultado.

### 8. Reflexionar

- [ ] Resumir qué modelo se eligió y por qué, apoyándose en los resultados.
- [ ] Identificar al menos una limitación de los datos y otra de la evaluación.
- [ ] Proponer una mejora o pregunta futura sin presentarla como comprobada.

## Ampliaciones opcionales

### Clasificación: hasta 1 punto

Predice si una valoración **observada** es alta (4 estrellas o más) o no alta (menos de 4); una valoración ausente no es un ejemplo negativo. Reutiliza los cortes y perfiles comunes.

- [ ] Explicar la etiqueta y mostrar el reparto de clases en entrenamiento.
- [ ] Construir un clasificador y compararlo con una referencia sencilla en las mismas filas de validación.
- [ ] Evitar usar como entrada la valoración que genera la etiqueta o información posterior; ninguna característica de una fila puede incluir la propia valoración que genera su etiqueta. Explicar cómo se comprueba, sin exigir una técnica concreta.
- [ ] Elegir y justificar una métrica de clasificación, comparar e interpretar el resultado.

La evaluación en test de clasificación **es opcional**. Si se realiza, fija antes el modelo de clasificación con validación, evalúalo en el test reservado y no vuelvas a elegirlo con ese resultado. Es una evaluación distinta de la de regresión: ningún resultado de test de regresión o clasificación se utiliza para seleccionar o ajustar modelos o procedimientos de ninguno de los dos problemas. Detalles: [ampliación de clasificación](docs/ampliacion-clasificacion.md).

### Agrupamiento: hasta 1 punto

Agrupa películas con características construidas **solo con valoraciones de entrenamiento**, sin usar validación ni test para construir características o grupos.

- [ ] Explicar las variables elegidas y cómo se obtienen de entrenamiento.
- [ ] Explicar su preparación y justificar el método de agrupación.
- [ ] Mostrar el tamaño y las características de cada grupo para compararlos.
- [ ] Interpretar qué representa cada grupo y sus diferencias, y reconocer al menos una limitación. Si hay películas sin asignar, indicar cuántas y cómo se han tratado.

Los grupos no son automáticamente géneros ni prueban similitud de contenido. Detalles: [ampliación de agrupamiento](docs/ampliacion-clustering.md).

## Pistas opcionales

- Una media calculada con pocas valoraciones puede ser poco representativa; considera cómo tratar esa incertidumbre.
- Una mejora global puede ocultar un comportamiento diferente para usuarios nuevos.
- En clasificación, piensa si acertar la clase más frecuente basta cuando las clases están desequilibradas.
- En agrupamiento, considera el efecto de escalas diferentes y de películas con pocas valoraciones.

## Entrega principal: repositorio y evidencias

La entrega principal prevista es un **repositorio** con documentación, código y apreciaciones propias. La siguiente organización es una **propuesta para revisión docente**, no una ruta aprobada ni una promesa de canal de entrega:

| Ruta propuesta desde la raíz | Evidencia observable |
|---|---|
| `README.md` | Objetivo, organización, origen de datos, requisitos del entorno e instrucciones reales para reproducir el trabajo, con sus limitaciones. |
| `docs/analisis.md` | Las ocho etapas: decisiones, comprobaciones, resultados, comparaciones, interpretación, limitaciones y reflexión; incluye cómo se evita o aborda la fuga. |
| `src/` o `notebooks/` | Código desarrollado para preparación, referencias, modelo y evaluación; identifica su ubicación y ejecución en la documentación. |
| `docs/ampliaciones.md` | Solo si se realizan ampliaciones: procedimiento, evidencias e interpretación de cada una. |

Las evidencias deben permitir revisar lo realizado y relacionar resultados con el código y los datos utilizados. No se versionan el conjunto original, archivos CSV ni salidas de datos generadas; documenta cómo obtenerlos y prepararlos localmente. La modalidad, la identificación de la versión evaluada y la forma de entregar el enlace están pendientes.

## Correspondencia orientativa de evidencias con RA y CE

Fuente local para revisión docente en PIA: `00-planificación/RA_CE-Programacion_IA.md`, líneas 15–22. RA2: «Desarrolla aplicaciones de Inteligencia artificial utilizando entornos de modelado». Esta correspondencia es cualitativa y **separada de los puntos de la tarea**; las ponderaciones curriculares y los descriptores definitivos requieren aprobación.

| CE verificable | Evidencias propuestas para revisión |
|---|---|
| **RA2.c**: definir el modelo según el problema planteado | Definición del problema, variables disponibles, justificación y selección del modelo en el análisis. |
| **RA2.d**: implementar la aplicación de IA | Código identificable y documentación de preparación, referencias, modelo y ejecución. |
| **RA2.e**: evaluar los resultados obtenidos | Métrica justificada, comparaciones de validación, evaluación final de regresión, recuentos, interpretación y límites. |

Estos CE son potenciales: ninguna evidencia ni ampliación los **acredita automáticamente**; su contribución dependerá de la evidencia concreta y de su revisión. Las ponderaciones de Séneca no se transfieren por defecto a los puntos de esta tarea. Si se acuerda una modalidad grupal, habrá que prever revisión de evidencias por persona para cada CE, sin presumir que el producto compartido demuestra por sí solo la aportación individual.

## Propuesta de rúbrica cualitativa — pendiente de aprobación

Se proponen cuatro niveles para cada criterio: **Avanzado**, **Adecuado**, **En desarrollo** e **Insuficiente o sin evidencia**. Los descriptores siguientes son orientativos, no definitivos. No se han aprobado subpesos ni una conversión de niveles a puntos; por tanto, todavía no permiten calcular una nota detallada.

| Bloque y evidencia | Avanzado | Adecuado | En desarrollo | Insuficiente o sin evidencia |
|---|---|---|---|---|
| Regresión: problema, datos y preparación; análisis y código (máximo compartido: 8) | Delimita el problema y documenta cortes, disponibilidad y riesgos, incluyendo autoetiqueta y casos sin historial, con comprobaciones claras. | Delimita el problema y documenta cortes, preparación y riesgos principales con comprobaciones. | Describe parcialmente el problema o la preparación; faltan comprobaciones o alguna explicación relevante. | No aporta evidencia suficiente o usa datos de forma incompatible con el protocolo. |
| Regresión: referencias y modelo; código y análisis (máximo compartido: 8) | Implementa y explica ambas referencias y el modelo con usuario; compara de forma coherente y explica casos sin historial. | Implementa las referencias y el modelo y documenta su comparación y tratamiento de casos sin historial. | Hay implementación o comparación parcial, con explicaciones o tratamiento incompletos. | No hay implementación comprobable o la comparación no respeta el protocolo. |
| Regresión: evaluación y reflexión; resultados y análisis (máximo compartido: 8) | Justifica la métrica y elección, presenta recuentos y desgloses, respeta test y razona diferencias y límites. | Presenta comparación, elección, test reservado, recuentos, desgloses y límites con justificación suficiente. | Presenta resultados pero faltan desgloses, justificaciones o reflexión relevantes. | No hay evaluación comprobable o se usa test para ajustar o volver a seleccionar. |
| Clasificación opcional; código y análisis (máximo: 1) | Justifica etiqueta, prevención de fuga y métrica; compara e interpreta con claridad. | Construye y compara clasificador y referencia, explicando etiqueta, fuga y métrica. | Presenta implementación o comparación parcial, con explicaciones incompletas. | No se realiza o no hay evidencia suficiente de clasificación válida. |
| Agrupamiento opcional; código y análisis (máximo: 1) | Justifica características y método, compara e interpreta grupos y sus límites con claridad. | Construye grupos solo con entrenamiento, explica tamaños y diferencias e interpreta qué representa cada grupo a partir de sus características, con una limitación. | Presenta agrupamiento parcial o interpretación insuficiente. | No se realiza o no hay evidencia suficiente de agrupamiento válido. |

Las tres filas de regresión comparten el máximo de 8: **no son 8 puntos cada una**. Una evidencia incompleta no es automáticamente válida si incumple el protocolo; esta propuesta no fija penalizaciones por incumplimientos. Si se hace test opcional de clasificación, también debe respetarse su reserva y selección previa. El detalle de puntuación, tratamiento de incumplimientos y regla de redondeo quedan pendientes.

## No se exige

- Una herramienta, biblioteca, algoritmo o métrica de regresión concretos, ni alcanzar una cifra de error predeterminada.
- Una segunda descarga para las ampliaciones, realizar las ampliaciones o evaluar clasificación en test.
- Un recomendador completo, ordenación del catálogo, predecir visualizaciones o convertir valoraciones ausentes en negativas.
- Despliegue, servicio web, base de datos, infraestructura en la nube o un formato adicional de entrega no aprobado.
- Versionar datos originales, CSV o salidas generadas.

## Condiciones pendientes antes de publicar

- Aprobar las rutas y contenidos exactos de los entregables y cómo se comprobarán, incluidas instrucciones ejecutables reales.
- Precisar cómo se exigirá abordar la posible autoetiqueta en las características de entrenamiento del modelo de regresión, sin imponer todavía una técnica concreta.
- Decidir modalidad individual o grupal y, si procede, el procedimiento verificable de revisión individual por CE.
- Decidir canal, visibilidad, rama o versión evaluada, fecha y hora límite, política de retrasos y reenvíos y procedimiento de corrección.
- Aprobar subpesos, descriptores definitivos, conversión a puntos, redondeo y ponderaciones de CE, sin confundirlas con el reparto 8 + 1 + 1.
- Estimar y validar el esfuerzo y tiempo disponibles; revisar que el alcance sea viable. La partición se ha probado, pero la viabilidad integral del trabajo y del entorno aún no está probada.
- Decidir el régimen de uso de IA, declaración individual y cuestionario asociado, incluido su peso si corresponde.
- Revisar coherencia curricular, accesibilidad y enlaces, y autorizar expresamente la publicación y distribución.
