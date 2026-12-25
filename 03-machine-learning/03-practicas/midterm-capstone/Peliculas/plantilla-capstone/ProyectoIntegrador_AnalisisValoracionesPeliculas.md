# Proyecto integrador: análisis de valoraciones de películas

> **BORRADOR DOCENTE PARA REVISIÓN. No publicado ni listo para distribuir.** Están acordados los máximos de los tres bloques, los cinco niveles y sus porcentajes, la formación de grupos mediante sorteo aleatorio de momento, habitualmente en parejas y, si hace falta, en grupos de tres, y la entrega individual en Moodle del enlace al repositorio compartido. Están aprobados los descriptores de los cinco criterios, su suma con decimales, el orden de aplicación de la deducción por uso indebido del test de regresión, el tratamiento del test de clasificación y de la autoetiqueta, la operativa de las preguntas individuales, la acreditación individual por CE, la política de entrega, retrasos y no entrega y la ponderación de CE (todos iguales, media aritmética dentro del RA) (23–24/12) y el régimen de IA —libre con bitácora— con la pregunta de ensayo del cuestionario posterior sobre el propio uso de IA, sin peso propio, el tratamiento del resto de incumplimientos en cuatro familias, las fechas, la visibilidad y el sorteo de parejas con semilla fija, las preguntas orientadoras del documento individual con su ubicación única en el repositorio, el registro de la acreditación por CE en la hoja privada de seguimiento y la creación del repositorio plantilla (25/12). Las rutas de documentación, el reparto `notebooks/`/`src/` y los contenidos de los tres documentos del análisis quedaron aprobados (22/12) y su comprobación ejecutable, verificada (25/12: 13 pruebas, enlaces y ruta de preparación reproducidos con los recuentos acordados); siguen pendientes la revisión por un compañero, la visibilidad definitiva del repositorio plantilla y la autorización de publicación. Las casillas describen el trabajo, no conceden puntos automáticamente.

> **Previsión docente:** se prevé presentar el proyecto en Moodle para facilitar su lectura anticipada durante las vacaciones, sin exigir trabajo durante ese período. **Fechas fijadas (25/12):** presentación en clase el lunes 11 de enero (primer día de clase: el 7 y el 8 son festivos provinciales en Cádiz); la entrega queda abierta desde la publicación; **fecha límite de entrega: miércoles 27 de enero de 2027 a las 23:59**, una semana antes de que las notas deban estar en plataforma (la evaluación del módulo es el 4 de febrero y las notas se publican 24 horas antes). Las parejas se crean por sorteo aleatorio con semilla fija y se anuncian junto al programita que genera el sorteo, para que el alumnado pueda comprobar que salen esas parejas. Esta previsión no acredita su publicación ni presentación.

> **Estimación provisional de dedicación, no validada en aula:** aproximadamente 20–40 horas por estudiante para la parte obligatoria, incluyendo preparación, documentación y reflexión individual. Las ampliaciones pueden requerir tiempo adicional. Es un juicio orientativo de planificación, no un plazo ni una exigencia de trabajar durante las vacaciones; depende de la experiencia, la coordinación, el equipo y los problemas que planteen los datos de MovieLens 32M. Se ajustará tras observar al alumnado.

## Objetivo y alcance

Estima la valoración observada que una persona daría a una película, en la escala de 0,5 a 5 estrellas, con **MovieLens 32M completo**, disponible en [GroupLens](https://grouplens.org/datasets/movielens/32m/). Revisa las condiciones y licencia del conjunto. El problema no consiste en predecir qué película verá una persona ni en ordenar un catálogo o evaluar un recomendador completo. Una valoración ausente no equivale a una valoración baja.

La regresión es obligatoria y puede aportar **hasta 8 puntos**. La clasificación y el agrupamiento son ampliaciones independientes y opcionales, de **hasta 1 punto cada una**. Sin ampliaciones, el máximo es 8. Para quien realice su entrega individual, la nota de la tarea es la suma de los cinco criterios: problema, datos y preparación (0–2) + referencias y modelo (0–3) + evaluación y reflexión de regresión (0–3) + clasificación (0–1) + agrupamiento (0–1), con total entre **0 y 10**. Se aplica a cada máximo el porcentaje del nivel correspondiente; cada ampliación no realizada aporta 0. En el criterio de evaluación y reflexión se aplica, cuando proceda, la deducción indicada en el apartado 7 antes de sumarlo. Se conservan los decimales. Están acordados los porcentajes de los niveles y los descriptores de los cinco criterios (22/12). Faltan concretar el tratamiento de otros incumplimientos, las ponderaciones de CE y otros detalles de evaluación, por lo que **todavía no existe una regla operativa completa para calcular la nota**.

**Redondeo acordado (22/12):** las calificaciones intermedias conservan sus decimales: puntuaciones de criterios, bloques y suma de la tarea. El redondeo habitual —una fracción igual o superior a 0,5 se aproxima al entero superior— se aplica solamente a la nota final media que se introduce en plataforma. La nota del proyecto es una nota de tarea: no es la nota final del módulo ni del período, que se obtiene después con las medias establecidas. No se fija ninguna regla de nota mínima (como una escala mínima de 1); la no entrega se trata con aviso y plazo, sin cero automático (ver «Entrega principal»).

## Datos y protocolo común

Antes de explorar, separa todas las valoraciones por instante **UTC**:

| Conjunto | Intervalo |
|---|---|
| Entrenamiento | Antes del 01/01/2022 a las 00:00 UTC |
| Validación | Desde el 01/01/2022 a las 00:00 UTC, inclusive, hasta antes del 01/01/2023 a las 00:00 UTC |
| Test | Desde el 01/01/2023 a las 00:00 UTC, inclusive |

Comprueba los límites, la asignación y los recuentos sin explorar la distribución ni consultar resultados de test durante el desarrollo. El conjunto completo es accesible desde el principio: **la reserva de test es metodológica, no una protección física**. Explora solo entrenamiento; ajusta con él transformaciones, estadísticas, agregados y modelos. Mantén los perfiles y estadísticas congelados para validación y test, sin actualizarlos con valoraciones posteriores; el recorrido adicional voluntario de perfiles progresivos se recoge justo debajo.

**Perfiles congelados obligatorios y recorrido adicional de perfiles progresivos (decisión del profesor, 22/12).** Los perfiles y estadísticas congelados —calculados con entrenamiento y sin actualizaciones con validación ni test— son la base común obligatoria del proyecto y deben completarse como se describe en las etapas. Tras completar ese escenario, quien quiera puede abordar un **recorrido adicional voluntario de perfiles progresivos**: recalcular los perfiles utilizando para cada predicción solo la información estrictamente disponible antes de ella —por ejemplo, la disponible hasta el día anterior—, documentando explícitamente ese recorrido. Es una opción más compleja: exige ordenar la disponibilidad de la información y sus actualizaciones, evitar el uso de información futura o de la propia valoración de cada fila y mantener una evaluación coherente en cada punto. Los agregados calculados con todo el conjunto de entrenamiento describen ese período en conjunto: no equivalen a una simulación cronológica fila a fila y no deben presentarse como si cada fila de entrenamiento usara solo su propio pasado. No se anuncian puntos extra por realizar ese recorrido adicional: las ampliaciones puntuadas siguen siendo la clasificación y el agrupamiento, el reparto acordado 8 + 1 + 1 no cambia y no puede usarse el test para volver a seleccionar o ajustar el modelo principal. La evaluación concreta de ese recorrido adicional queda pendiente de decisión.

Justifica la disponibilidad temporal de cada variable: que un metadato figure en una ficha actual no prueba que estuviera disponible en el momento histórico de la predicción; excluye los que no puedas justificar. Distingue los agregados usados para describir entrenamiento de las características utilizadas para ajustar un modelo. Por ejemplo, si se quiere predecir una valoración de 5 estrellas y se utiliza una media que incluye esa misma valoración, la media revela parte de la respuesta: es una **fuga de información**.

Revisa las estadísticas derivadas de valoraciones y explica cómo evitas que cada ejemplo de entrenamiento contribuya a las características utilizadas para predecir su propia valoración. No se exige una técnica concreta. Respeta también los cortes temporales y justifica qué información estaba disponible en cada momento: excluir la valoración de la propia fila no impide por sí solo utilizar valoraciones futuras.

Si identificas y explicas el riesgo de autoetiqueta, pero no consigues resolverlo correctamente, ese análisis se valora dentro del criterio de problema, datos y preparación según sus descriptores y las demás evidencias, sin puntos fijos por ese análisis. Las métricas y comparaciones contaminadas por la fuga no son evidencias válidas; se valoran las evidencias fiables y no se aplica una deducción adicional por ese mismo fallo.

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
- [ ] Explicar el tratamiento de usuarios y películas sin historial y revisar las estadísticas derivadas de valoraciones: justificar cómo se evita la contribución de cada ejemplo a sus propias características de entrenamiento y cómo se respetan los cortes temporales.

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

Si se usa test para ajustar o seleccionar un modelo de regresión, es un **fallo grave**: el resultado de ese test ya no es una evaluación final fiable y no se valida como tal. Primero se fija el nivel del bloque de evaluación y reflexión de regresión, de un máximo de 3 puntos, valorando las demás evidencias y sin bajar el nivel por ese uso indebido. Después se aplica una sola deducción dentro del bloque:

- Si se detecta y explica el error, la penalización será de **hasta 0,5 puntos**.
- Si no se detecta el error o se presenta el resultado como válido, será de **hasta 1 punto**.

Son máximos, no descuentos automáticos: se tendrá en cuenta lo ocurrido y la explicación aportada. No se descontará dos veces por el mismo fallo, la puntuación del bloque no será negativa y no se anulará automáticamente el proyecto.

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

La evaluación en test de clasificación **es opcional para entregar la ampliación**. Solo se opta a **1 punto** si se alcanza el nivel avanzado y se realiza una evaluación válida en test. Sin test o con test inválido, el máximo de clasificación es **0,75 puntos**: se aplica la rúbrica a las evidencias fiables, sin considerar válidas las métricas contaminadas. Explicar el fallo se reconoce como evidencia de comprensión; no se aplica una deducción adicional ni se modifica la puntuación de regresión por este motivo. Si se realiza el test, fija antes el modelo de clasificación con validación, evalúalo en el test reservado y no vuelvas a elegirlo con ese resultado. Es una evaluación distinta de la de regresión: ningún resultado de test de regresión o clasificación se utiliza para seleccionar o ajustar modelos o procedimientos de ninguno de los dos problemas. Detalles: [ampliación de clasificación](docs/ampliacion-clasificacion.md). Si la realizas, registra su procedimiento, evidencias e interpretación en `docs/ampliacion-1-resultados.md`.

### Agrupamiento: hasta 1 punto

Agrupa películas con características construidas **solo con valoraciones de entrenamiento**, sin usar validación ni test para construir características o grupos.

- [ ] Explicar las variables elegidas y cómo se obtienen de entrenamiento.
- [ ] Explicar su preparación y justificar el método de agrupación.
- [ ] Mostrar el tamaño y las características de cada grupo para compararlos.
- [ ] Interpretar qué representa cada grupo y sus diferencias, y reconocer al menos una limitación. Si hay películas sin asignar, indicar cuántas y cómo se han tratado.

Los grupos no son automáticamente géneros ni prueban similitud de contenido. Detalles: [ampliación de agrupamiento](docs/ampliacion-clustering.md). Si la realizas, registra su procedimiento, evidencias e interpretación en `docs/ampliacion-2-resultados.md`.

## Pistas opcionales

- Una media calculada con pocas valoraciones puede ser poco representativa; considera cómo tratar esa incertidumbre.
- Una mejora global puede ocultar un comportamiento diferente para usuarios nuevos.
- En clasificación, piensa si acertar la clase más frecuente basta cuando las clases están desequilibradas.
- En agrupamiento, considera el efecto de escalas diferentes y de películas con pocas valoraciones.

## Entrega principal: repositorio y evidencias

De momento, los grupos se formarán mediante **sorteo aleatorio**, habitualmente en parejas y, si hace falta, en grupos de tres; el sorteo lo realiza el profesor con una **semilla fija** y se anuncia junto con el programa que lo genera, de modo que cualquier estudiante puede ejecutarlo y comprobar que salen las parejas publicadas. **El sorteo es definitivo**: se admite un cambio solo con **causa razonada**, presentada al profesor como muy tarde el **miércoles 13 de enero**, y siempre con decisión final del profesor —normalmente como intercambio entre dos parejas—; los ajustes que se admitan se publican junto a las parejas, de modo que todo quede a la vista. Si una pareja deja de funcionar durante el proyecto, **avisad cuanto antes**: la solución se acuerda con el profesor caso a caso, y la calificación individual (entrega propia, documento individual y cuestionario) permite notas distintas dentro de la misma pareja sin necesidad de disolverla. **El plazo de entrega cierra el miércoles 27 de enero de 2027 a las 23:59.** Cada integrante debe entregar personalmente en **Moodle** el enlace al repositorio compartido de su equipo y el identificador del último commit que entrega: la entrega de otra persona del equipo no sustituye la propia. **Sin entrega individual no hay nota.** Su tratamiento está acordado (24/12): si falta la entrega individual, la tarea queda sin calificar provisionalmente y se contacta al estudiante por Moodle con un plazo de **tres días lectivos** para entregar o justificar; si transcurre el plazo sin entrega ni respuesta, la tarea se registra como **no presentada** y sus consecuencias pasan por las medias del período ya establecidas, con el contacto documentado. No se aplica un cero automático. Un retraso de hasta 48 horas en la entrega del enlace resta **0,5 puntos** de la nota de la tarea, una sola vez y sin valorar la calidad; un retraso mayor se trata con esa misma operativa de contacto y plazo. Cada integrante incluirá en el repositorio compartido un documento individual identificado con la explicación de su aportación personal al trabajo del equipo, sus conclusiones, lo que ha aprendido y las dificultades encontradas, con las preguntas orientadoras «Si tuvieras más tiempo, ¿qué comprobarías o reforzarías de tu trabajo, y por qué?» y «¿Qué harías distinto si empezaras de nuevo?». Puede incluir también otras reflexiones. El documento individual vive solo en el repositorio: la entrega en Moodle es únicamente el enlace al repositorio y el identificador del commit, sin copia adicional del documento. Las rutas de documentación de la siguiente organización —`docs/analisis.md` como índice, `docs/preparacion.md`, `docs/modelado.md`, `docs/evaluacion.md`, `docs/ampliacion-1-resultados.md` y `docs/ampliacion-2-resultados.md` para las evidencias de las ampliaciones que se realicen, `docs/uso-ia.md` para la trazabilidad común del uso de IA y `docs/individual/`— quedaron aprobadas por el profesor el 22/12, junto con el reparto de código: **`notebooks/`** para la exploración, los experimentos y el análisis ejecutable, y **`src/`** solo para el código reutilizable que el equipo decida extraer. La plantilla ya incluye `src/movielens_split.py` para la preparación verificable de los datos. Desarrollar código nuevo en `src/` **no es obligatorio**: el trabajo puede resolverse con cuadernos claros y ejecutables que sigan las instrucciones del `README.md`. Las demás ubicaciones no recogidas en la tabla siguiente siguen siendo una **propuesta para revisión docente**.

Las personas de un mismo equipo pueden recibir notas diferentes. Las reflexiones son personales, aunque pueden compartir conclusiones derivadas del trabajo común: la coincidencia de conclusiones por sí sola no se penaliza. Si se detecta texto sustancialmente copiado, se revisará y se pedirá una explicación antes de aplicar una posible penalización.

**Tratamiento del resto de incumplimientos (acordado el 25/12).** Los fallos de calidad o de forma del trabajo —documentos pobres o ausentes, instrucciones incompletas, análisis parcial— los gradúa la rúbrica con las evidencias fiables, sin penalización aparte. Si falta una evidencia individual exigida —el documento individual o la trazabilidad del uso de IA—, lo no demostrable no acredita y se pedirá la pieza que falte antes de cerrar la corrección, sin deducción por esa ausencia. La copia entre equipos o presentar como propio un texto o un trabajo que no lo es: lo copiado o no propio no cuenta como evidencia, se pedirá una explicación individual y se aplicará una única deducción de hasta 0,5 puntos sobre el bloque afectado —o de hasta 1 si se presenta como propio a sabiendas o se disimula—, fijando primero el nivel con las demás evidencias fiables y con mínimo 0, igual que la deducción por uso indebido del test. Los incumplimientos de instrucciones logísticas —versionar el conjunto de datos o salidas generadas, incluir claves o datos sensibles, o no avisar de la rama a corregir— se comunican para corregirlos dentro del plazo, sin deducción; las claves o datos sensibles deben retirarse y rotarse inmediatamente.

Se permite utilizar IA como apoyo; el régimen de IA de esta tarea es **libre con bitácora**: se puede usar libremente, con la trazabilidad que se describe a continuación. Cada estudiante es responsable de comprender, comprobar y explicar lo que entrega. La reflexión individual debe redactarla cada estudiante a partir de su propia experiencia: no se debe presentar como propio un texto generado por IA.

El equipo documenta en `docs/uso-ia.md` las herramientas de IA y los usos relevantes, las aportaciones incorporadas al trabajo y cómo se verificaron. Cada integrante indica en su documento individual su propio uso o no uso de IA, además de mantener su reflexión personal. Cuando se utilice IA, conserva en el repositorio el prompt inicial relevante y una selección de los prompts que hayan influido en decisiones, código o análisis importantes; para cada uno, indica qué aportó la respuesta y cómo se comprobó. No es necesario guardar todos los prompts ni usar un formato específico. No incluyas claves ni datos sensibles. Esta trazabilidad permite revisar el proceso, pero no garantiza reproducir exactamente las respuestas de la IA.

Una impresión de uso de IA no recorta la calificación por sí sola: la nota no se trunca por esa sola apreciación. La comprensión y el aprendizaje se valoran mediante las evidencias individuales, la reflexión personal y la trazabilidad; si hace falta, se solicitará al estudiante que explique una decisión o un resultado. Lo observado se refleja en los criterios pertinentes de la rúbrica. No se añade un procedimiento obligatorio adicional ni pesos o presunción de uso de IA en la calificación.

Después de la entrega, el cuestionario individual posterior incluirá una **pregunta sobre el propio uso de IA** (acordado el 25/12): describir un uso concreto en tu trabajo —qué aportó, cómo se comprobó y qué se cambió de lo aportado por la IA— o justificar el no uso. Esa respuesta no tiene peso propio: cuenta como evidencia solo si demuestra algo pertinente, igual que las demás preguntas del cuestionario.

El repositorio debe explicar cómo preparar el entorno y obtener los datos, las versiones y configuraciones relevantes, los comandos o cuadernos en orden y cómo generar y verificar los resultados. Si se producen variaciones en los resultados, deben explicarse.

| Ruta desde la raíz — aprobada el 22/12 | Evidencia observable |
|---|---|
| `README.md` | Objetivo, organización e instrucciones para preparar el entorno, obtener los datos, ejecutar el trabajo y verificar sus resultados, con sus limitaciones. Debe incluir, además de esas instrucciones técnicas, un enlace al enunciado de la tarea y al índice `docs/analisis.md` del análisis del equipo (mientras ese índice no exista, indícalo como documento pendiente en lugar de enlazarlo). |
| `docs/analisis.md` | Índice central del análisis, con enlaces a los documentos por bloques. |
| `docs/preparacion.md` | Etapas 1–3: comprender el problema, comprender los datos y preparar los datos. |
| `docs/modelado.md` | Etapas 4–5: construir referencias y construir un modelo, con las comparaciones en validación. |
| `docs/evaluacion.md` | Etapas 6–8: comparación conjunta y elección, evaluación en test y reflexión final. |
| `notebooks/` y `src/` | Análisis ejecutable: exploración, experimentos y etapas del trabajo en `notebooks/`; en `src/`, únicamente el código reutilizable que el equipo extraiga, junto al `src/movielens_split.py` incluido en la plantilla. Identifica su ubicación y ejecución en la documentación. No es obligatorio desarrollar código nuevo en `src/`: basta con cuadernos claros y ejecutables que sigan el `README.md`. |
| `docs/ampliacion-1-resultados.md` | Solo si se realiza la ampliación de clasificación: procedimiento, evidencias e interpretación de esa ampliación. Es distinta de la guía `docs/ampliacion-clasificacion.md`, que orienta cómo hacerla. |
| `docs/ampliacion-2-resultados.md` | Solo si se realiza la ampliación de agrupamiento: procedimiento, evidencias e interpretación de esa ampliación. Es distinta de la guía `docs/ampliacion-clustering.md`, que orienta cómo hacerla. |
| `docs/uso-ia.md` | Trazabilidad común del equipo sobre el uso de IA: herramientas y usos relevantes, aportaciones incorporadas, cómo se comprobaron y la selección de prompts exigida arriba. |
| `docs/individual/` | Un documento identificado por cada integrante: su aportación personal al trabajo del equipo, sus conclusiones, lo que ha aprendido y las dificultades encontradas, con las preguntas orientadoras «Si tuvieras más tiempo, ¿qué comprobarías o reforzarías de tu trabajo, y por qué?» y «¿Qué harías distinto si empezaras de nuevo?», e incluye la indicación de su uso o no uso de IA. Nombre del archivo: nombre y apellidos del integrante sin tildes ni espacios, separados por guiones (p. ej. `docs/individual/ana-garcia-lopez.md`). |

Las rutas de la tabla quedaron aprobadas el 22/12 y su comprobación quedó verificada el 25/12: las 13 pruebas de la plantilla pasan, los enlaces relativos verifican y la ruta de preparación del `README.md` se ejecuta con el conjunto real y reproduce los recuentos acordados (30 293 045 / 913 105 / 794 054). Las evidencias deben permitir revisar lo realizado y relacionar resultados con el código y los datos utilizados. No se versionan el conjunto original, archivos CSV ni salidas de datos generadas; documenta cómo obtenerlos y prepararlos localmente.

Esta plantilla con la estructura aprobada existe en el repositorio docente y, desde el 25/12, también como **repositorio plantilla de GitHub** en la organización del centro (`IES-Rafael-Alberti/plantilla-capstone-peliculas`, interno y marcado como plantilla) con el contenido actual en borrador. **No está publicado ni visible al alumnado**: se hará visible en la pasada de publicación, decidiéndose entonces la visibilidad definitiva —público frente a interno, o distribución del ZIP por Moodle— según cómo el alumnado deba crear su repositorio a partir de la plantilla.

El profesor aprobó (22/12) los contenidos de los tres documentos del análisis; este detalle orienta su elaboración y la revisión de las evidencias, sin que sea necesario duplicar íntegramente el contenido de los cuadernos:

- **`docs/preparacion.md` (etapas 1–3):** el problema (qué valoración se predice y sus límites), los datos (qué contiene una fila, la exploración realizada solo con entrenamiento y su calidad), la preparación (cortes temporales y recuentos, variables construidas y tratamiento de usuarios y películas sin historial) y las comprobaciones (disponibilidad temporal de la información y cómo se aborda la fuga, incluida la autoetiqueta). Se explica qué se hizo, por qué y con qué comprobaciones, con sus resultados y referencias al código que los genera. Se conserva la condición ya acordada: identificar y explicar la fuga de autoetiqueta sin resolverla correctamente permite puntuación parcial por el análisis realizado, sin que ello valide el modelo con fuga ni exija la resolución como requisito nuevo.
- **`docs/modelado.md` (etapas 4–5):** las dos referencias —media global y media por película, esta última con su alternativa para películas sin historial—, el modelo con información del usuario (variables, preparación y tratamiento de usuarios sin historial) y los resultados y comparaciones en validación, con referencia al código que los genera. La comparación conjunta, la elección del modelo y su justificación permanecen en `docs/evaluacion.md`.
- **`docs/evaluacion.md` (etapas 6–8):** la validación y la elección (métrica utilizada, comparación conjunta de referencias y modelo en las mismas valoraciones y justificación de la elección) y la evaluación en test, respetando su uso único: resultado final, errores y recuentos globales y por usuarios con y sin historial, comparación con la validación y grupos vacíos indicados sin inventar métrica. También la reflexión final: conclusiones, al menos una limitación de los datos y otra de la evaluación, y una mejora o pregunta futura sin darla por comprobada. Con referencias al código que genera los resultados y las demás condiciones ya acordadas (sin reelegir ni reajustar con test, sin sustituir desgloses por un único número global y sin consultar test para justificar la elección).

Se corregirá el **último commit anterior a la hora de cierre** en la rama elegida. Se utilizará la rama principal; si el equipo quiere que se corrija otra rama, debe indicarlo en el **`README.md`** del repositorio —el mejor sitio para que quede visible con el trabajo— y puede añadirlo también en el texto de su entrega en Moodle. Los commits posteriores no se corregirán salvo que exista una explicación muy justificada. El identificador entregado ayuda a dejar constancia de la versión, pero no demuestra que se haya subido al repositorio; tampoco la fecha registrada en un commit demuestra por sí sola que estuviera publicado y disponible antes del cierre.

**Procedimiento verificable de disponibilidad (acordado 24/12):** a la hora de cierre se registra el estado remoto de cada repositorio —identificador del commit en cabeza de la rama elegida y hora de la comprobación—. Ese registro, y no la fecha del commit, acredita qué estaba disponible cada equipo al cierre. Se corrige el commit indicado por el estudiante si consta en el registro; si no consta, se corrige lo registrado y se pide una explicación. Mientras el plazo siga abierto se puede reenviar el enlace y actualizar el identificador: cuenta la última entrega. Las incidencias justificadas —caída de la plataforma u otros impedimentos acreditados— se tratan como excepciones documentadas, sin penalización automática, corrigiendo lo que estuviera disponible según el registro del cierre.

## Correspondencia orientativa de evidencias con RA y CE

RA2: «Desarrolla aplicaciones de Inteligencia artificial utilizando entornos de modelado». Esta correspondencia es cualitativa y **separada de los puntos de la tarea**. Ponderación acordada (24/12): **todos los CE del RA2 ponderan igual** —media aritmética de los CE acreditados dentro del RA—, sin desglose numérico por CE ni hojas de cálculo; la nota se explica por la rúbrica y la acreditación individual, no por pesos distintos de cada CE.

**Regla de atribución (24/12):** el repositorio aporta la evidencia del equipo; el documento individual y el cuestionario posterior a la entrega permiten atribuirla y comprobar qué demuestra cada estudiante. El cuestionario no suma puntos por CE por defecto: una respuesta se registra como evidencia solo si demuestra algo pertinente.

| CE verificable | Evidencia del equipo (repositorio) | Qué se pide como evidencia individual |
|---|---|---|
| **RA2.c**: definir el modelo según el problema planteado | Definición del problema, variables disponibles, justificación y selección del modelo en el análisis. | Justificar la elección del modelo frente a una alternativa, en función de lo que se quiere predecir y de la información disponible. |
| **RA2.d**: implementar la aplicación de IA | Código identificable y documentación de preparación, referencias, modelo y ejecución. | Señalar una aportación concreta al código o al cuaderno y mostrar cómo se comprobó su funcionamiento. Explicar el código del equipo ayuda a contrastar, pero no sustituye por sí solo la evidencia de implementación. |
| **RA2.e**: evaluar los resultados obtenidos | Métrica justificada, comparaciones de validación, evaluación final de regresión, recuentos, interpretación y límites. | Interpretar un resultado concreto del proyecto, distinguir qué se decidió en validación y qué se comprobó en la evaluación final, y señalar un límite de la conclusión. |

Estos CE son potenciales: ninguna evidencia ni ampliación los **acredita automáticamente**; su contribución dependerá de la evidencia concreta y de su revisión. Las ponderaciones de Séneca no se transfieren por defecto a los puntos de esta tarea. Durante la corrección se registrará la acreditación en **una fila por estudiante y CE** —referencia a la evidencia, estado y, si falta algo, qué debe aportar—, en la hoja privada de seguimiento del módulo (hoja `Registro_CE` del `SEGUIMIENTO_CURSO_PIA.xlsx`, sin publicar), de modo que la puntuación de la rúbrica quede separada de la acreditación individual, sin repartir los puntos de la tarea por CE.

## Rúbrica cualitativa — descriptores de los cinco criterios aprobados (revisión parcial)

Están acordados cinco niveles para cada criterio, incluidas las ampliaciones: **Avanzado (100 %)**, **Adecuado (75 %)**, **En desarrollo (50 %)**, **Muy incompleto (25 %)** y **Sin evidencia evaluable (0 %)**. Se aplica el porcentaje al máximo del criterio. El profesor ha aprobado (22/12) los descriptores de los cinco criterios: los cinco niveles de los tres criterios de regresión y los cinco de clasificación y agrupamiento. Los tres niveles inferiores de los dos primeros criterios se han confirmado con el sentido general de trabajo evaluable pero parcial en 50 % (implementación, preparación o explicación incompletas, con aspectos importantes sin cubrir) y de fragmento o descripción comprobable insuficiente para valorar el proceso completo en 25 %; los descriptores concretos de la tabla ya recogen ese sentido y sus distinciones, por lo que no han requerido cambios. Esta aprobación cubre los descriptores de los criterios, no la revisión completa de la evaluación ni la autorización de publicación.

| Bloque y evidencia | Avanzado (100 %) | Adecuado (75 %) | En desarrollo (50 %) | Muy incompleto (25 %) | Sin evidencia evaluable (0 %) |
|---|---|---|---|---|---|
| Regresión: problema, datos y preparación; análisis y código (máximo: 2) | Delimita el problema, documenta cortes, disponibilidad y riesgos, incluidos autoetiqueta y casos sin historial, realiza comprobaciones y justifica cómo ha abordado los riesgos. | Delimita el problema, documenta cortes y preparación, identifica los riesgos principales y realiza comprobaciones básicas, aunque la justificación sea incompleta. | Describe parcialmente el problema o la preparación; faltan comprobaciones o alguna explicación relevante. | Aporta solo una descripción o fragmento comprobable de los datos o la preparación, sin explicar la mayor parte del proceso. | No aporta evidencia evaluable sobre el problema, los datos o su preparación. |
| Regresión: referencias y modelo; código y análisis (máximo: 3) | Implementa y explica ambas referencias y el modelo con usuario; compara de forma coherente, explica casos sin historial, justifica sus decisiones y explica qué aporta el modelo frente a las referencias. | Implementa las referencias y el modelo y documenta su comparación y tratamiento de casos sin historial de forma comprobable, aunque la justificación sea limitada. | Hay implementación o comparación parcial, con explicaciones o tratamiento incompletos. | Solo aporta algún fragmento comprobable de una referencia o del modelo, sin comparación suficiente. | No aporta implementación ni comparación evaluable. |
| Regresión: evaluación y reflexión; resultados y análisis (máximo: 3) | Justifica la métrica y la elección del modelo, presenta resultados, recuentos y desgloses, respeta test e interpreta diferencias y limitaciones. | Presenta comparación, elección, test reservado, recuentos y desgloses, aunque alguna justificación o interpretación sea limitada. | Presenta resultados, pero faltan desgloses, justificaciones o reflexiones importantes. | Aporta algún resultado o comentario comprobable, sin evaluación suficiente. | No aporta resultados ni reflexión evaluables. |
| Clasificación opcional; código y análisis (máximo: 1) | Construye y compara clasificador y referencia, justifica etiqueta y métrica, explica la prevención de fuga, interpreta los resultados y realiza una evaluación válida en test. | Construye y compara clasificador y referencia, explica etiqueta, prevención de fuga y métrica, aunque alguna justificación o interpretación sea limitada. | Presenta implementación o comparación parcial, o faltan explicaciones importantes. | Solo aporta un fragmento comprobable de clasificación, sin comparación o explicación suficientes. | No se realiza o no se aporta evidencia evaluable de clasificación. |
| Agrupamiento opcional; código y análisis (máximo: 1) | Construye grupos solo con entrenamiento, justifica características y método e interpreta los grupos con evidencia y límites. | Construye grupos solo con entrenamiento, explica tamaños y diferencias, interpreta los grupos e indica una limitación, aunque la justificación sea limitada. | Presenta agrupamiento o interpretación parcial. | Solo aporta un fragmento comprobable de agrupamiento, sin descripción o interpretación suficientes de los grupos. | No se realiza o no se aporta evidencia evaluable de agrupamiento. |

Las tres filas de regresión suman un máximo de 8 puntos (2 + 3 + 3). Por ejemplo, en un criterio de 2 puntos los niveles equivalen, respectivamente, a **2 / 1,5 / 1 / 0,5 / 0 puntos**. «Sin evidencia evaluable» distingue la ausencia de evidencia o una evidencia que no permite evaluar el criterio de una evidencia escasa pero comprobable. Un incumplimiento del protocolo es una cuestión distinta y debe identificarse y revisarse sin asignarle automáticamente un nivel. Para el uso de test al ajustar o seleccionar un modelo de regresión se aplica lo acordado en el apartado 7, sin bajar automáticamente de nivel y volver a descontar por el mismo fallo; se valoran las demás evidencias. El tratamiento de otros incumplimientos queda pendiente. Si se hace test opcional de clasificación, también debe respetarse su reserva y selección previa. En la nota se aplica lo acordado sobre redondeo: decimales en las calificaciones intermedias y redondeo habitual solo en la nota final media que se introduce en plataforma.

## No se exige

- Una herramienta, biblioteca, algoritmo o métrica de regresión concretos, ni alcanzar una cifra de error predeterminada.
- Una segunda descarga para las ampliaciones, realizar las ampliaciones o evaluar clasificación en test.
- Un recomendador completo, ordenación del catálogo, predecir visualizaciones o convertir valoraciones ausentes en negativas.
- Desarrollar código nuevo en `src/`: el análisis puede resolverse íntegramente con cuadernos claros y ejecutables que sigan las instrucciones del `README.md`.
- Despliegue, servicio web, base de datos, infraestructura en la nube o un formato adicional de entrega no aprobado.
- Versionar datos originales, CSV o salidas generadas.
- Guardar todos los prompts ni incluir claves o datos sensibles para documentar el uso de IA.

## Condiciones pendientes antes de publicar

- Decidir la evaluación concreta del recorrido adicional voluntario de perfiles progresivos, sin puntos anunciados por ese recorrido ni cambios en el reparto acordado 8 + 1 + 1.
- Estimar y validar el esfuerzo y tiempo disponibles; revisar que el alcance sea viable. La partición y la ruta ejecutable de la plantilla están probadas (25/12); la viabilidad integral del trabajo y del entorno aún no está probada y el ensayo en un puesto Windows queda como recomendable, no bloqueante. Las fechas ya están fijadas (25/12): presentación el 11/01/2027, entrega abierta desde la publicación y cierre el 27/01/2027 a las 23:59.
- Revisar coherencia curricular, accesibilidad y enlaces, y autorizar expresamente la publicación y distribución. La revisión por un compañero y la visibilidad definitiva del repositorio plantilla quedan pendientes antes de esa autorización.
