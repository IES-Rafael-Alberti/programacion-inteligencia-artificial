# Proyecto integrador: análisis de valoraciones de películas

## De qué va este proyecto

Cuando una persona puntúa una película, pone entre media estrella y cinco. **¿Podemos estimar qué nota le pondrá a partir de las valoraciones anteriores?** Ese es el reto del proyecto.

Trabajarás con **MovieLens 32M**, un conjunto público con unos 32 millones de valoraciones reales. Con las valoraciones hasta 2021 construirás tus predicciones y con las posteriores comprobarás cuánto aciertan.

Por ejemplo: sabemos cómo ha puntuado Ana otras películas y cómo han puntuado otras personas *Matrix*. Si Ana valora *Matrix*, ¿qué nota esperamos que le ponga?

No se trata solo de obtener un número. Queremos ver que sabes:

- plantear el problema y conocer los datos con los que trabajas;
- empezar por soluciones sencillas y comprobar si un modelo que tiene en cuenta al usuario las mejora;
- evaluar sin engañarte, es decir, sin usar información que no tendrías en el momento de predecir;
- explicar tus resultados, sus límites y lo que has aprendido.

No hay que alcanzar una cifra de error determinada. Un resultado modesto, bien comprobado y bien explicado, vale más que uno muy bueno que no sea fiable.

### Qué no se pide

No es un sistema de recomendación. No tienes que decidir qué película verá alguien ni ordenar un catálogo: solo estimar la nota de valoraciones que sí existen. Que una persona no haya valorado una película **no significa que no le guste**.

## Qué hay que hacer

| Parte | En qué consiste | Puntos |
|---|---|---|
| **Regresión** (obligatoria) | Estimar la nota, de 0,5 a 5 estrellas | hasta 8 |
| **Clasificación** (opcional) | Predecir si la nota será alta (4 estrellas o más) | hasta 1 |
| **Agrupamiento** (opcional) | Formar grupos de películas según cómo se han valorado | hasta 1 |

La parte obligatoria sigue este recorrido, desarrollado en las ocho etapas de más abajo:

1. Comprender el problema y los datos, y prepararlos.
2. Construir dos referencias sencillas: la media de todas las valoraciones y la media de cada película.
3. Construir un modelo que use además información del usuario.
4. Compararlos, elegir uno y hacer con él una única prueba final.
5. Reflexionar sobre lo obtenido.

El trabajo se hace en equipo, normalmente en parejas, pero **la entrega y la nota son individuales**.

## Calendario y dedicación

| Cuándo | Qué |
|---|---|
| Lunes 11 de enero de 2027 | Presentación en clase y apertura de las entregas en Moodle |
| Miércoles 13 de enero | Último día para pedir, con causa razonada, un cambio de pareja |
| **Miércoles 27 de enero de 2027, 23:59** | **Fecha límite de entrega** |
| Jueves 4 de febrero | Evaluación del módulo (las notas se publican 24 horas antes) |

El material se puede consultar desde que se publica la tarea, pero las entregas en Moodle no se habilitan hasta el **lunes 11 de enero de 2027**. No es obligatorio trabajar durante las vacaciones.

Las parejas se sortean al azar con una semilla fija y se anuncian junto al programa que genera el sorteo, para que puedas comprobar el resultado.

La parte obligatoria puede llevar **entre 20 y 40 horas por estudiante**, incluidas la preparación, la documentación y la reflexión individual. Las ampliaciones pueden requerir más. Es una estimación provisional, todavía no validada en aula: no es un plazo ni una exigencia de trabajar en vacaciones, depende de tu experiencia, la coordinación, el equipo y los datos, y se ajustará tras observar al alumnado.

## Puntuación

La nota de la tarea va de **0 a 10** y es la suma de cinco criterios:

| Criterio | Máximo |
|---|---|
| Regresión: problema, datos y preparación | 2 |
| Regresión: referencias y modelo | 3 |
| Regresión: evaluación y reflexión | 3 |
| Clasificación (opcional) | 1 |
| Agrupamiento (opcional) | 1 |

Cada máximo se multiplica por el porcentaje del nivel alcanzado en la [rúbrica](#rúbrica-cualitativa--descriptores-de-los-cinco-criterios). Una ampliación no realizada aporta 0, así que sin ampliaciones el máximo es 8. En el criterio de evaluación y reflexión se aplica antes de sumar, cuando proceda, la deducción del apartado 7.

**Redondeo:** los criterios, bloques y la suma de la tarea conservan sus decimales. El redondeo habitual (una fracción igual o superior a 0,5 sube al entero superior) se aplica solamente a la nota final media que se introduce en plataforma. La nota del proyecto es una nota de tarea, no la nota final del módulo ni del período, que se obtiene después con las medias establecidas. No hay ninguna regla de nota mínima (como una escala mínima de 1). La no entrega se trata con aviso y plazo, sin cero automático (ver «Entrega principal»).

## Datos y protocolo común

Los datos están disponibles en [GroupLens](https://grouplens.org/datasets/movielens/32m/). Se usa el conjunto **completo**; revisa sus condiciones y licencia. El [README](README.md) explica cómo prepararlo.

### Tres conjuntos separados por fecha

Antes de explorar, separa todas las valoraciones por instante **UTC**:

| Conjunto | Para qué sirve | Intervalo |
|---|---|---|
| Entrenamiento | Explorar y construir | Antes del 01/01/2022 a las 00:00 UTC |
| Validación | Comparar y elegir | Desde el 01/01/2022 a las 00:00 UTC, inclusive, hasta antes del 01/01/2023 a las 00:00 UTC |
| Test | Comprobar el resultado final, una sola vez | Desde el 01/01/2023 a las 00:00 UTC, inclusive |

Comprueba los límites, la asignación y los recuentos sin explorar la distribución ni consultar resultados de test durante el desarrollo. El conjunto completo es accesible desde el principio: **la reserva de test es metodológica, no una protección física**. Explora solo entrenamiento y ajusta con él transformaciones, estadísticas, agregados y modelos.

### Perfiles congelados (obligatorio)

Llamamos *perfiles y estadísticas* a lo que calculas sobre cada usuario o película, como su nota media. Se calculan con entrenamiento y **no se actualizan** con las valoraciones de validación ni de test. Es la base común del proyecto y debe completarse como se describe en las etapas.

### Perfiles progresivos (voluntario)

Después de completar lo anterior, puedes recalcular los perfiles usando para cada predicción solo la información estrictamente disponible antes de ella (por ejemplo, hasta el día anterior), documentando explícitamente este recorrido.

Es más complejo: exige ordenar cuándo está disponible cada dato y sus actualizaciones, no usar información futura ni la propia valoración de cada fila, y mantener una evaluación coherente en cada punto. Ten presente que los agregados calculados con todo el entrenamiento describen ese período en conjunto: no equivalen a una simulación cronológica fila a fila y no deben presentarse como si cada fila usara solo su propio pasado.

No da puntos extra ni cambia el reparto 8 + 1 + 1, aunque su calidad puede reconocerse dentro de los criterios existentes. Tampoco permite usar el test para volver a elegir o ajustar el modelo principal.

### Evitar la fuga de información

Si quieres predecir una valoración de 5 estrellas y usas una media que incluye esa misma valoración, la media revela parte de la respuesta: es una **fuga de información**. Por eso:

- Distingue los agregados que usas para describir el entrenamiento de las características con las que ajustas un modelo.
- Explica cómo evitas que cada ejemplo de entrenamiento contribuya a las características con las que se predice su propia valoración. No se exige una técnica concreta.
- Respeta los cortes temporales: excluir la valoración de la propia fila no impide por sí solo utilizar valoraciones futuras.
- Justifica que cada variable estaba disponible en el momento de la predicción. Que un dato figure hoy en una ficha no prueba que existiera entonces; excluye lo que no puedas justificar.

Si identificas y explicas el riesgo de autoetiqueta (la fuga descrita arriba) pero no consigues resolverlo, ese análisis se valora dentro del criterio de problema, datos y preparación según sus descriptores y las demás evidencias, sin puntos fijos. Las métricas y comparaciones contaminadas por la fuga no son evidencias válidas; se valoran las evidencias fiables y no se aplica una deducción adicional por ese mismo fallo.

### Usuarios y películas sin historial

Define cómo tratar a los usuarios y películas que no aparecen en entrenamiento. No elimines sus valoraciones para mejorar la métrica. Consulta el [protocolo](docs/protocolo.md) y el [recorrido](docs/recorrido.md) para ampliar estas indicaciones.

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
- [ ] Hacer un commit con el modelo ya fijado **antes** de evaluar en test y anotar su identificador en `docs/evaluacion.md`.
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

Los grupos se formarán mediante **sorteo aleatorio**, habitualmente en parejas y, si hace falta, en grupos de tres; el sorteo lo realiza el profesor con una **semilla fija** y se anuncia junto con el programa que lo genera, de modo que cualquier estudiante puede ejecutarlo y comprobar que salen las parejas publicadas. **El sorteo es definitivo**: se admite un cambio solo con **causa razonada**, presentada al profesor como muy tarde el **miércoles 13 de enero**, y siempre con decisión final del profesor —normalmente como intercambio entre dos parejas—; los ajustes que se admitan se publican junto a las parejas, de modo que todo quede a la vista. Si una pareja deja de funcionar durante el proyecto, **avisad cuanto antes**: la solución se acuerda con el profesor caso a caso, y la calificación individual (entrega propia, documento individual y cuestionario) permite notas distintas dentro de la misma pareja sin necesidad de disolverla.

**El plazo de entrega cierra el miércoles 27 de enero de 2027 a las 23:59.** Cada integrante debe entregar personalmente en **Moodle** el enlace al repositorio compartido de su equipo y el identificador del último commit que entrega: la entrega de otra persona del equipo no sustituye la propia. **Sin entrega individual no hay nota.** Su tratamiento: si falta la entrega individual, la tarea queda sin calificar provisionalmente y se contacta al estudiante por Moodle con un plazo de **tres días lectivos** para entregar o justificar; si transcurre el plazo sin entrega ni respuesta, la tarea se registra como **no presentada** y sus consecuencias pasan por las medias del período ya establecidas, con el contacto documentado. No se aplica un cero automático.

**Acceso al repositorio.** El profesor debe poder abrirlo antes del cierre. Si es privado, dad acceso en GitHub a `tulkas72`.

**Antes de entregar**, comprobad en la versión que entregáis que:

- el `README.md` permite reproducir el trabajo desde un clon limpio;
- los cuadernos se ejecutan en el orden indicado;
- están los documentos del análisis, `docs/uso-ia.md`, un documento individual por integrante y, si las habéis hecho, los de las ampliaciones;
- no hay datos, archivos CSV ni claves.

Los cuadernos pueden entregarse con las salidas visibles cuando sean tablas resumen o gráficos, pero sin volcados de datos.

Un retraso de hasta 48 horas en la entrega del enlace resta **0,5 puntos** de la nota de la tarea, una sola vez y sin valorar la calidad; un retraso mayor se trata con esa misma operativa de contacto y plazo.

Cada integrante incluirá en el repositorio compartido un documento individual identificado con la explicación de su aportación personal al trabajo del equipo, sus conclusiones, lo que ha aprendido y las dificultades encontradas, con las preguntas orientadoras «Si tuvieras más tiempo, ¿qué comprobarías o reforzarías de tu trabajo, y por qué?» y «¿Qué harías distinto si empezaras de nuevo?». Puede incluir también otras reflexiones. El documento individual vive solo en el repositorio: la entrega en Moodle es únicamente el enlace al repositorio y el identificador del commit, sin copia adicional del documento.

Las rutas de documentación de la siguiente organización —`docs/analisis.md` como índice, `docs/preparacion.md`, `docs/modelado.md`, `docs/evaluacion.md`, `docs/ampliacion-1-resultados.md` y `docs/ampliacion-2-resultados.md` para las evidencias de las ampliaciones que se realicen, `docs/uso-ia.md` para la trazabilidad común del uso de IA y `docs/individual/`—, junto con el reparto de código: **`notebooks/`** para la exploración, los experimentos y el análisis ejecutable, y **`src/`** solo para el código reutilizable que el equipo decida extraer. La plantilla ya incluye `src/movielens_split.py` para la preparación verificable de los datos. Desarrollar código nuevo en `src/` **no es obligatorio**: el trabajo puede resolverse con cuadernos claros y ejecutables que sigan las instrucciones del `README.md`. Las demás ubicaciones no recogidas en la tabla siguiente no forman parte de la estructura exigida.

Las personas de un mismo equipo pueden recibir notas diferentes. Las reflexiones son personales, aunque pueden compartir conclusiones derivadas del trabajo común: la coincidencia de conclusiones por sí sola no se penaliza. Si se detecta texto sustancialmente copiado, se revisará y se pedirá una explicación antes de aplicar una posible penalización.

**Tratamiento del resto de incumplimientos.** Los fallos de calidad o de forma del trabajo —documentos pobres o ausentes, instrucciones incompletas, análisis parcial— los gradúa la rúbrica con las evidencias fiables, sin penalización aparte. Si falta una evidencia individual exigida —el documento individual o la trazabilidad del uso de IA—, lo no demostrable no acredita y se pedirá la pieza que falte antes de cerrar la corrección, sin deducción por esa ausencia. La copia entre equipos o presentar como propio un texto o un trabajo que no lo es: lo copiado o no propio no cuenta como evidencia, se pedirá una explicación individual y se aplicará una única deducción de hasta 0,5 puntos sobre el bloque afectado —o de hasta 1 si se presenta como propio a sabiendas o se disimula—, fijando primero el nivel con las demás evidencias fiables y con mínimo 0, igual que la deducción por uso indebido del test. Los incumplimientos de instrucciones logísticas —versionar el conjunto de datos o salidas generadas, incluir claves o datos sensibles, o no avisar de la rama a corregir— se comunican para corregirlos dentro del plazo, sin deducción; las claves o datos sensibles deben retirarse y rotarse inmediatamente.

Se permite utilizar IA como apoyo; el régimen de IA de esta tarea es **libre con bitácora**: se puede usar libremente, con la trazabilidad que se describe a continuación. Cada estudiante es responsable de comprender, comprobar y explicar lo que entrega. La reflexión individual debe redactarla cada estudiante a partir de su propia experiencia: no se debe presentar como propio un texto generado por IA.

El equipo documenta en `docs/uso-ia.md` las herramientas de IA y los usos relevantes, las aportaciones incorporadas al trabajo y cómo se verificaron. Cada integrante indica en su documento individual su propio uso o no uso de IA, además de mantener su reflexión personal. Cuando se utilice IA, conserva en el repositorio el prompt inicial relevante y una selección de los prompts que hayan influido en decisiones, código o análisis importantes; para cada uno, indica qué aportó la respuesta y cómo se comprobó. No es necesario guardar todos los prompts ni usar un formato específico. No incluyas claves ni datos sensibles. Esta trazabilidad permite revisar el proceso, pero no garantiza reproducir exactamente las respuestas de la IA.

Una impresión de uso de IA no recorta la calificación por sí sola: la nota no se trunca por esa sola apreciación. La comprensión y el aprendizaje se valoran mediante las evidencias individuales, la reflexión personal y la trazabilidad; si hace falta, se solicitará al estudiante que explique una decisión o un resultado. Lo observado se refleja en los criterios pertinentes de la rúbrica. No se añade un procedimiento obligatorio adicional ni pesos o presunción de uso de IA en la calificación.

Después de la entrega habrá un **cuestionario individual de cuatro preguntas de desarrollo** (tipo ensayo). La cuarta es **sobre el propio uso de IA**: describir un uso concreto en tu trabajo —qué aportó, cómo se comprobó y qué se cambió de lo aportado por la IA— o justificar el no uso. Esa respuesta no tiene peso propio: cuenta como evidencia solo si demuestra algo pertinente, igual que las demás preguntas del cuestionario.

El repositorio debe explicar cómo preparar el entorno y obtener los datos, las versiones y configuraciones relevantes, los comandos o cuadernos en orden y cómo generar y verificar los resultados. Si se producen variaciones en los resultados, deben explicarse.

| Ruta desde la raíz | Evidencia observable |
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

Las evidencias deben permitir revisar lo realizado y relacionar resultados con el código y los datos utilizados. No se versionan el conjunto original, archivos CSV ni salidas de datos generadas; documenta cómo obtenerlos y prepararlos localmente.

El punto de partida del repositorio del equipo es el **repositorio plantilla** de la organización del centro: [`IES-Rafael-Alberti/plantilla-capstone-peliculas`](https://github.com/IES-Rafael-Alberti/plantilla-capstone-peliculas). Cread el repositorio de vuestro equipo a partir de él («Use this template») y trabajad allí; el `README.md` de la plantilla os sirve de guía.

Los tres documentos del análisis siguen este detalle, que orienta su elaboración y la revisión de las evidencias, sin que sea necesario duplicar íntegramente el contenido de los cuadernos:

- **`docs/preparacion.md` (etapas 1–3):** el problema (qué valoración se predice y sus límites), los datos (qué contiene una fila, la exploración realizada solo con entrenamiento y su calidad), la preparación (cortes temporales y recuentos, variables construidas y tratamiento de usuarios y películas sin historial) y las comprobaciones (disponibilidad temporal de la información y cómo se aborda la fuga, incluida la autoetiqueta). Se explica qué se hizo, por qué y con qué comprobaciones, con sus resultados y referencias al código que los genera. Condición: identificar y explicar la fuga de autoetiqueta sin resolverla correctamente permite puntuación parcial por el análisis realizado, sin que ello valide el modelo con fuga ni exija la resolución como requisito nuevo.
- **`docs/modelado.md` (etapas 4–5):** las dos referencias —media global y media por película, esta última con su alternativa para películas sin historial—, el modelo con información del usuario (variables, preparación y tratamiento de usuarios sin historial) y los resultados y comparaciones en validación, con referencia al código que los genera. La comparación conjunta, la elección del modelo y su justificación permanecen en `docs/evaluacion.md`.
- **`docs/evaluacion.md` (etapas 6–8):** la validación y la elección (métrica utilizada, comparación conjunta de referencias y modelo en las mismas valoraciones y justificación de la elección) y la evaluación en test, respetando su uso único: resultado final, errores y recuentos globales y por usuarios con y sin historial, comparación con la validación y grupos vacíos indicados sin inventar métrica. También la reflexión final: conclusiones, al menos una limitación de los datos y otra de la evaluación, y una mejora o pregunta futura sin darla por comprobada. Con referencias al código que genera los resultados y las demás condiciones (sin reelegir ni reajustar con test, sin sustituir desgloses por un único número global y sin consultar test para justificar la elección).

Se corregirá el **último commit anterior a la hora de cierre** en la rama elegida. Se utilizará la rama principal; si el equipo quiere que se corrija otra rama, debe indicarlo en el **`README.md`** del repositorio —el mejor sitio para que quede visible con el trabajo— y puede añadirlo también en el texto de su entrega en Moodle. Los commits posteriores no se corregirán salvo que exista una explicación muy justificada. El identificador entregado ayuda a dejar constancia de la versión, pero no demuestra que se haya subido al repositorio; tampoco la fecha registrada en un commit demuestra por sí sola que estuviera publicado y disponible antes del cierre.

**Procedimiento verificable de disponibilidad:** a la hora de cierre se registra el estado remoto de cada repositorio —identificador del commit en cabeza de la rama elegida y hora de la comprobación—. Ese registro, y no la fecha del commit, acredita qué estaba disponible cada equipo al cierre. Se corrige el commit indicado por el estudiante si consta en el registro; si no consta, se corrige lo registrado y se pide una explicación. Mientras el plazo siga abierto se puede reenviar el enlace y actualizar el identificador: cuenta la última entrega. Las incidencias justificadas —caída de la plataforma u otros impedimentos acreditados— se tratan como excepciones documentadas, sin penalización automática, corrigiendo lo que estuviera disponible según el registro del cierre.

## Correspondencia orientativa de evidencias con RA y CE

RA2: «Desarrolla aplicaciones de Inteligencia artificial utilizando entornos de modelado». Esta correspondencia es cualitativa y **separada de los puntos de la tarea**. **Ponderación:** todos los CE del RA2 ponderan igual —media aritmética de los CE acreditados dentro del RA—, sin desglose numérico por CE ni hojas de cálculo; la nota se explica por la rúbrica y la acreditación individual, no por pesos distintos de cada CE.

**Regla de atribución:** el repositorio aporta la evidencia del equipo; el documento individual y el cuestionario posterior a la entrega permiten atribuirla y comprobar qué demuestra cada estudiante. El cuestionario no suma puntos por CE por defecto: una respuesta se registra como evidencia solo si demuestra algo pertinente.

| CE verificable | Evidencia del equipo (repositorio) | Qué se pide como evidencia individual |
|---|---|---|
| **RA2.c**: definir el modelo según el problema planteado | Definición del problema, variables disponibles, justificación y selección del modelo en el análisis. | Justificar la elección del modelo frente a una alternativa, en función de lo que se quiere predecir y de la información disponible. |
| **RA2.d**: implementar la aplicación de IA | Código identificable y documentación de preparación, referencias, modelo y ejecución. | Señalar una aportación concreta al código o al cuaderno y mostrar cómo se comprobó su funcionamiento. Explicar el código del equipo ayuda a contrastar, pero no sustituye por sí solo la evidencia de implementación. |
| **RA2.e**: evaluar los resultados obtenidos | Métrica justificada, comparaciones de validación, evaluación final de regresión, recuentos, interpretación y límites. | Interpretar un resultado concreto del proyecto, distinguir qué se decidió en validación y qué se comprobó en la evaluación final, y señalar un límite de la conclusión. |

Estos CE son potenciales: ninguna evidencia ni ampliación los **acredita automáticamente**; su contribución dependerá de la evidencia concreta y de su revisión. Las ponderaciones de Séneca no se transfieren por defecto a los puntos de esta tarea. Durante la corrección se registrará la acreditación en **una fila por estudiante y CE** —referencia a la evidencia, estado y, si falta algo, qué debe aportar—, en el registro privado de seguimiento del módulo, de modo que la puntuación de la rúbrica quede separada de la acreditación individual, sin repartir los puntos de la tarea por CE.

## Rúbrica cualitativa — descriptores de los cinco criterios

Cada criterio se valora en cinco niveles, incluidas las ampliaciones: **Avanzado (100 %)**, **Adecuado (75 %)**, **En desarrollo (50 %)**, **Muy incompleto (25 %)** y **Sin evidencia evaluable (0 %)**. Se aplica el porcentaje al máximo del criterio y los descriptores concretos están en la tabla. «En desarrollo» corresponde a trabajo evaluable pero parcial —implementación, preparación o explicación incompletas, con aspectos importantes sin cubrir—, y «Muy incompleto», a un fragmento o descripción comprobable insuficiente para valorar el proceso completo.

| Bloque y evidencia | Avanzado (100 %) | Adecuado (75 %) | En desarrollo (50 %) | Muy incompleto (25 %) | Sin evidencia evaluable (0 %) |
|---|---|---|---|---|---|
| Regresión: problema, datos y preparación; análisis y código (máximo: 2) | Delimita el problema, documenta cortes, disponibilidad y riesgos, incluidos autoetiqueta y casos sin historial, realiza comprobaciones y justifica cómo ha abordado los riesgos. | Delimita el problema, documenta cortes y preparación, identifica los riesgos principales y realiza comprobaciones básicas, aunque la justificación sea incompleta. | Describe parcialmente el problema o la preparación; faltan comprobaciones o alguna explicación relevante. | Aporta solo una descripción o fragmento comprobable de los datos o la preparación, sin explicar la mayor parte del proceso. | No aporta evidencia evaluable sobre el problema, los datos o su preparación. |
| Regresión: referencias y modelo; código y análisis (máximo: 3) | Implementa y explica ambas referencias y el modelo con usuario; compara de forma coherente, explica casos sin historial, justifica sus decisiones y explica qué aporta el modelo frente a las referencias. | Implementa las referencias y el modelo y documenta su comparación y tratamiento de casos sin historial de forma comprobable, aunque la justificación sea limitada. | Hay implementación o comparación parcial, con explicaciones o tratamiento incompletos. | Solo aporta algún fragmento comprobable de una referencia o del modelo, sin comparación suficiente. | No aporta implementación ni comparación evaluable. |
| Regresión: evaluación y reflexión; resultados y análisis (máximo: 3) | Justifica la métrica y la elección del modelo, presenta resultados, recuentos y desgloses, respeta test e interpreta diferencias y limitaciones. | Presenta comparación, elección, test reservado, recuentos y desgloses, aunque alguna justificación o interpretación sea limitada. | Presenta resultados, pero faltan desgloses, justificaciones o reflexiones importantes. | Aporta algún resultado o comentario comprobable, sin evaluación suficiente. | No aporta resultados ni reflexión evaluables. |
| Clasificación opcional; código y análisis (máximo: 1) | Construye y compara clasificador y referencia, justifica etiqueta y métrica, explica la prevención de fuga, interpreta los resultados y realiza una evaluación válida en test. | Construye y compara clasificador y referencia, explica etiqueta, prevención de fuga y métrica, aunque alguna justificación o interpretación sea limitada. | Presenta implementación o comparación parcial, o faltan explicaciones importantes. | Solo aporta un fragmento comprobable de clasificación, sin comparación o explicación suficientes. | No se realiza o no se aporta evidencia evaluable de clasificación. |
| Agrupamiento opcional; código y análisis (máximo: 1) | Construye grupos solo con entrenamiento, justifica características y método e interpreta los grupos con evidencia y límites. | Construye grupos solo con entrenamiento, explica tamaños y diferencias, interpreta los grupos e indica una limitación, aunque la justificación sea limitada. | Presenta agrupamiento o interpretación parcial. | Solo aporta un fragmento comprobable de agrupamiento, sin descripción o interpretación suficientes de los grupos. | No se realiza o no se aporta evidencia evaluable de agrupamiento. |

Las tres filas de regresión suman un máximo de 8 puntos (2 + 3 + 3). Por ejemplo, en un criterio de 2 puntos los niveles equivalen, respectivamente, a **2 / 1,5 / 1 / 0,5 / 0 puntos**. «Sin evidencia evaluable» distingue la ausencia de evidencia o una evidencia que no permite evaluar el criterio de una evidencia escasa pero comprobable. Un incumplimiento del protocolo es una cuestión distinta y debe identificarse y revisarse sin asignarle automáticamente un nivel. Para el uso de test al ajustar o seleccionar un modelo de regresión se aplica la deducción del apartado 7, sin bajar automáticamente de nivel y volver a descontar por el mismo fallo; se valoran las demás evidencias. El tratamiento de otros incumplimientos es el descrito en «Entrega principal». Si se hace el test opcional de clasificación, también debe respetarse su reserva y la selección previa del modelo. En la nota se aplica lo establecido sobre redondeo: decimales en las calificaciones intermedias y redondeo habitual solo en la nota final media que se introduce en plataforma.

## No se exige

- Una herramienta, biblioteca, algoritmo o métrica de regresión concretos, ni alcanzar una cifra de error predeterminada.
- Una segunda descarga para las ampliaciones, realizar las ampliaciones o evaluar clasificación en test.
- Un recomendador completo, ordenación del catálogo, predecir visualizaciones o convertir valoraciones ausentes en negativas.
- Desarrollar código nuevo en `src/`: el análisis puede resolverse íntegramente con cuadernos claros y ejecutables que sigan las instrucciones del `README.md`.
- Despliegue, servicio web, base de datos, infraestructura en la nube o un formato adicional de entrega no aprobado.
- Versionar datos originales, CSV o salidas generadas.
- Guardar todos los prompts: basta una selección de los relevantes para documentar el uso de IA.

