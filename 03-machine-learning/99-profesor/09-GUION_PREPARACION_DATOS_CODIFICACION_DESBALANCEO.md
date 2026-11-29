# Guion — Preparación de datos: codificación, escalado y desbalanceo

> PIA · UD3 · lunes 30/11/2026 · 180 min (3 h) · plan vigente · [LOCAL].
>
> Rutas relativas a la raíz del módulo.

## 1. Punto de partida confirmado

- **Terminado o visto en sesiones anteriores:**
  - Cuaderno `09-ingenieria-caracteristicas-vuelos.ipynb` ejecutado.
  - Cuaderno `10-seleccion-variables-ames.ipynb` visto.
  - Demo de fuga de datos con `13-fuga-de-datos-vuelos.ipynb` realizada.
  - Guía `05d-ingenieria-de-caracteristicas.md` parcialmente vista el 24/11.
- **Pendiente de impartir y practicar:** codificación, escalado y desbalanceo con 11 y 12. Se introduce también la ruta de consulta para datos propios.
- **Pendiente real:**
  - Que el alumnado ejecute y comprenda los cuadernos `11-codificacion-y-escalado.ipynb` y `12-clases-desbalanceadas.ipynb`.
  - Dejar disponible una hoja de ruta (`05f-ruta-trabajo-con-datos.md`) para consulta durante el trabajo con datos propios.

## 2. Objetivo de hoy

- **Al terminar, el alumnado podrá:**
  - Elegir entre one-hot, ordinal, frecuencia y codificación por objetivo según el tipo de variable.
  - Comparar escaladores y justificar cuándo escalar.
  - Diagnosticar un desbalanceo de clases y probar pesos, submuestreo y sobremuestreo solo en entrenamiento.
  - Seguir la secuencia: EDA → limpieza estructural → unión si hay varias fuentes → split → preparación y selección → entrenamiento y evaluación.
- **Mínimo alcanzable si falta tiempo:**
  - Completar la codificación y el escalado del cuaderno 11 y la sección de diagnóstico del cuaderno 12.
- **No entra hoy:**
  - No se vuelve a impartir el 09, el 10 ni el 13; solo se citan como referencia si surgen dudas.
  - No se fija plazo ni se modifica la tarea «Cuadernos 10–13: ejecución y conclusiones» (504246).
  - No se instalan entornos ni dependencias nuevas.

## 3. Preparación previa docente

- [ ] Archivos y datos disponibles: cuadernos `11` y `12` publicados en Moodle; `13` y CSV de vuelos accesibles para quien necesite repasar la fuga.
- [ ] Entorno y tramo necesario comprobados: kernel `pia-ud2` o similar con pandas, NumPy y scikit-learn 1.9+; los cuadernos 11 y 12 no necesitan descargas de red.
- [ ] Material que debe distribuirse: la nueva hoja 05f. Hasta verificar su publicación, proyectar la copia local; los dos cuadernos ya constan publicados.
- [ ] Copia docente o alternativa ante fallos: FAQ `FAQ_CODIFICACION_ESCALADO_DESBALANCEO.md` para responder dudas puntuales; guiones anteriores como referencia, no como material a proyectar.

## 4. Archivos en orden de apertura

| Orden | Ruta visible desde la raíz | Para quién | Sección y momento de uso |
|---|---|---|---|
| 1 | `03-machine-learning/02-ejemplos/11-codificacion-y-escalado.ipynb` | Alumnado | Bloques 2–4: codificación y escalado. |
| 2 | `03-machine-learning/02-ejemplos/12-clases-desbalanceadas.ipynb` | Alumnado | Bloques 5–7: diagnóstico, remuestreo y umbral. |
| 3 | `03-machine-learning/99-profesor/FAQ_CODIFICACION_ESCALADO_DESBALANCEO.md` | Profesor | Consulta mientras el alumnado ejecuta. |
| 4 | `03-machine-learning/01-teoria/05f-ruta-trabajo-con-datos.md` | Profesor y alumnado | Bloques 1 y 9: presentar el mapa y recuperarlo al cierre. |

**Solo consulta:**
- `03-machine-learning/01-teoria/05-preparacion-datos-ml.md` — repaso del split antes de transformar.
- `03-machine-learning/01-teoria/05d-ingenieria-de-caracteristicas.md` — si surge una duda sobre creación de variables.
- `03-machine-learning/01-teoria/05e-seleccion-de-variables.md` — si se menciona la selección dentro del pipeline.
- `03-machine-learning/01-teoria/05c-medidas-de-error.md` — para interpretar exactitud equilibrada, precisión y exhaustividad.

**No abrir hoy:**
- Cuadernos `09`, `10` y `13`: ya se usaron; no repetirlos como bloques de clase.
- Cualquier notebook que requiera `weather.csv` (p. ej. `01-bloque1-pandas-eda-visualizacion.ipynb`): ese CSV no está disponible.

## 5. Cronograma

| Bloque | Minutos | Tipo | Archivo/sección | Evidencia o resultado |
|---|---|---|---|---|
| 1 | 0:00–0:10 | EXPLICACIÓN | Ninguno nuevo | El alumnado sabe qué dos cuadernos va a usar y cuál es la regla anti-fuga. |
| 2 | 0:10–0:40 | PRÁCTICA GUIADA | `11-codificacion-y-escalado.ipynb` §1–2 | Celdas de codificación ejecutadas; checkpoint de talla ordinal superado. |
| 3 | 0:40–0:55 | PRÁCTICA GUIADA | `11-codificacion-y-escalado.ipynb` §3 | Tabla de escaladores generada; diferencia entre StandardScaler y RobustScaler explicada. |
| 4 | 0:55–1:10 | DESCANSO / TRANSICIÓN | — | Guardar cuaderno, preparar el segundo notebook. |
| 5 | 1:10–1:25 | EXPLICACIÓN / DEMOSTRACIÓN | `12-clases-desbalanceadas.ipynb` §1–2 | Prevalencia ~10 % detectada; respuesta al checkpoint de exactitud bruta vs. equilibrada. |
| 6 | 1:25–1:55 | PRÁCTICA GUIADA | `12-clases-desbalanceadas.ipynb` §3–4 | Tabla de estrategias ejecutada; el alumnado compara base, pesos y remuestreos. |
| 7 | 1:55–2:25 | TRABAJO AUTÓNOMO | Cuadernos 11/12 o datos propios | Avance documentado en el cuaderno o en una celda de notas; al menos una conclusión escrita. |
| 8 | 2:25–2:40 | PUESTA EN COMÚN | Ninguno nuevo | Dos o tres intervenciones breves: qué codificación/escalador eligieron y por qué. |
| 9 | 2:40–2:50 | EXPLICACIÓN | `05f-ruta-trabajo-con-datos.md` | El alumnado conoce la hoja de ruta para no perderse en sus datos propios. |
| 10 | 2:50–3:00 | CIERRE | — | Guardar, anotar hasta dónde se llegó y qué consultar antes de la siguiente sesión. |

Total: 180 min.

## 6. Desarrollo lineal

### Bloque 1 — EXPLICACIÓN: Apertura y objetivo (0:00–0:10)

**Abrir:** `03-machine-learning/01-teoria/05f-ruta-trabajo-con-datos.md`; mostrar solo el orden general y señalar dónde encajan 11 y 12.

**Propósito:** situar la sesión: no es más teoría de ML, es el momento de transformar variables sin fugas y de tratar clases desbalanceadas.

**Profesor:**
- Recordar la regla: *fit solo con entrenamiento; transform con entrenamiento y test*.
- Preguntar: «¿Qué pasa si ajustamos el escalador con todo el dataset?».
- Anunciar que 09, 10 y 13 quedan para repaso autónomo; hoy se trabaja con 11 y 12.

**Alumnado:** escuchar, responder la pregunta y abrir el cuaderno 11.

**Consigna que se puede leer en voz alta:**

> Hoy vais a ejecutar dos cuadernos enteros. Antes de cada bloque hay una pregunta; no la saltéis, porque es la que luego tendréis que explicar en las conclusiones.

**Resultado esperado:** todos tienen abierto el cuaderno 11 en un kernel funcional.

**Comprobación antes de avanzar:** al menos tres personas confirman que la primera celda de importaciones se ejecuta sin error.

**Si se atascan:** reiniciar el kernel y ejecutar la primera celda; no reinstalar nada.

**Transición:** pasar al cuaderno 11, sección 1.

---

### Bloque 2 — PRÁCTICA GUIADA: Codificación de variables categóricas (0:10–0:40)

**Abrir:** `03-machine-learning/02-ejemplos/11-codificacion-y-escalado.ipynb`, secciones 1 y 2.

**Propósito:** decidir cómo convertir texto en números sin inventar orden ni distancia.

**Profesor:**
- Dejar que el alumnado ejecute las celdas en orden.
- Circular y preguntar en cada mesa: «¿Por qué one-hot para color y ordinal para talla?».
- No resolver las preguntas del cuaderno; pedir que las anoten.

**Alumnado:**
- Ejecutar las celdas de datos, one-hot, ordinal, frecuencia y target encoding.
- Completar mentalmente las predicciones antes de ejecutar.
- Anotar una duda concreta si no entiende `fit_transform` vs. `transform`.

**Consigna que se puede leer en voz alta:**

> Ejecutad hasta el checkpoint de target encoding. Cuando lleguéis a la codificación por objetivo, fijaros en qué recibe la media global una categoría que no apareció en entrenamiento.

**Resultado esperado:**
- Tabla one-hot de color mostrada.
- Checkpoint ordinal y checkpoint frecuencia superados.
- Valor codificado de `lyocell` igual a la media global (aproximadamente).

**Comprobación antes de avanzar:** tres voluntarios dicen cuántas columnas genera one-hot y qué número corresponde a «mediana».

**Si se atascan:** remitir al FAQ, pregunta «¿Por qué no pongo JFK = 0, LGA = 1 y EWR = 2?».

**Transición:** guardar el cuaderno 11 y continuar en la sección 3.

---

### Bloque 3 — PRÁCTICA GUIADA: Escalado de variables numéricas (0:40–0:55)

**Abrir:** `03-machine-learning/02-ejemplos/11-codificacion-y-escalado.ipynb`, sección 3.

**Propósito:** comparar escaladores y entender que escalar no es obligatorio para todos los modelos.

**Profesor:**
- Preguntar antes de ejecutar: «¿Qué escalador deformará más los precios normales?».
- Hacer una pequeña pausa tras la tabla para que interpreten el efecto del valor atípico 999.
- Recordar: los árboles no necesitan escalar; regresión logística, SVM y k-NN sí.

**Alumnado:**
- Ejecutar la comparación de escaladores.
- Escribir en una celda de markdown una frase: "Con RobustScaler los precios normales se quedan casi iguales porque...".

**Consigna que se puede leer en voz alta:**

> Comparad los cuatro escaladores y decidid cuál usaríais si sospecháis que hay un error de tecleo en el precio.

**Resultado esperado:** tabla `df_escalado` con RobustScaler manteniendo los valores normales y destacando el atípico; checkpoint superado.

**Comprobación antes de avanzar:** alguien explica por qué StandardScaler arrastra todos los valores hacia cantidades pequeñas.

**Si se atascan:** sugerir mirar la fila V1 (precio 999) en cada columna de la tabla.

**Transición:** descanso; guardar el cuaderno 11.

---

### Bloque 4 — DESCANSO / TRANSICIÓN (0:55–1:10)

**Abrir:** ninguno.

**Propósito:** descansar y preparar el cuaderno 12.

**Profesor:** indicar que tras el descanso se abre el cuaderno 12 y no se vuelve al 11.

**Alumnado:** guardar, levantarse, al volver abrir el cuaderno 12.

**Transición:** apertura del cuaderno 12, sección 1.

---

### Bloque 5 — EXPLICACIÓN / DEMOSTRACIÓN: Diagnóstico de desbalanceo (1:10–1:25)

**Abrir:** `03-machine-learning/02-ejemplos/12-clases-desbalanceadas.ipynb`, secciones 1 y 2.

**Propósito:** medir antes de intervenir; entender por qué la exactitud bruta engaña.

**Profesor:**
- Ejecutar junto al alumnado la celda de generación de datos (o proyectarla si el aula lo permite).
- Preguntar: «Si siempre predigo 'no impago', ¿qué exactitud tengo?».
- Mostrar el conteo de clases y la prevalencia.

**Alumnado:**
- Ejecutar las celdas de generación y conteo.
- Responder mentalmente el checkpoint de prevalencia.

**Consigna que se puede leer en voz alta:**

> Antes de tocar nada, tenemos que saber cuántos impagos hay. Un modelo que acierte todos los no impagos tendrá una exactitud muy alta y será inútil.

**Resultado esperado:** prevalencia cercana al 10 %; aserción superada; checkpoint de exactitud bruta respondido.

**Comprobación antes de avanzar:** alguien dice la diferencia entre exactitud y exactitud equilibrada en este caso.

**Si se atascan:** remitir al FAQ, pregunta «¿Hay que equilibrar siempre?».

**Transición:** pasar a la sección 3 del cuaderno 12.

---

### Bloque 6 — PRÁCTICA GUIADA: Remuestreo, pesos y umbral (1:25–1:55)

**Abrir:** `03-machine-learning/02-ejemplos/12-clases-desbalanceadas.ipynb`, secciones 3, 4 y 5.

**Propósito:** comparar intervenciones y entender que ninguna es siempre la mejor.

**Profesor:**
- Dejar ejecutar las celdas de conteos tras submuestreo y sobremuestreo.
- Insistir: la validación no se toca; el remuestreo ocurre solo dentro del entrenamiento de cada pliegue.
- Preguntar: «¿Por qué el modelo base puede ser mejor que el balanceado?».
- Mostrar brevemente el ajuste de umbral con validación.

**Alumnado:**
- Ejecutar las celdas de estrategias y comparar la tabla resumen.
- Anotar una conclusión: cuál de las estrategias elegiría si le preocupan más los falsos negativos.

**Consigna que se puede leer en voz alta:**

> Ejecutad hasta la discusión del apartado 4. Elegid una estrategia y justificadla con dos números de la tabla: precisión y exhaustividad.

**Resultado esperado:**
- Tabla resumen con base, `class_weight='balanced'`, submuestreo y sobremuestreo.
- Conclusión escrita sobre cuándo conviene cada intervención.

**Comprobación antes de avanzar:** dos personas comparan base vs. una intervención usando precisión y exhaustividad.

**Si se atascan:** remitir al FAQ, pregunta «¿Ponderar, remuestrear y mover el umbral son equivalentes?».

**Transición:** pasar al trabajo autónomo.

---

### Bloque 7 — TRABAJO AUTÓNOMO: Aplicar a datos propios o profundizar en 11/12 (1:55–2:25)

**Abrir:** cuadernos 11 y 12, o un dataset propio/Lab1.

**Propósito:** que el alumnado tome decisiones reales de codificación, escalado y desbalanceo.

**Profesor:** circular, responder dudas puntuales, no resolver el ejercicio por el alumnado.

**Alumnado:**
- Opción A: modificar una celda del cuaderno 11 (cambiar una categoría o añadir un valor atípico) y explicar qué cambia.
- Opción B: si tiene datos propios o del Lab1, identificar una variable categórica y una numérica, decidir cómo las trataría y por qué.
- Opción C: en el cuaderno 12, probar un umbral distinto y anotar el efecto.

**Consigna que se puede leer en voz alta:**

> Elegid una de las tres opciones y escribid, en una celda de markdown o en un archivo de notas, una decisión que hayáis tomado y dos números que la justifiquen.

**Resultado esperado:** cada estudiante tiene al menos una decisión documentada con evidencia numérica.

**Condición de parada:** se acaban los 30 min; no hace falta terminar todo.

**Si se atascan:** reducir el alcance a una sola variable o a una sola métrica.

**Transición:** recoger voluntades para la puesta en común.

---

### Bloque 8 — PUESTA EN COMÚN: Decisiones y justificaciones (2:25–2:40)

**Abrir:** ninguno nuevo.

**Propósito:** verbalizar las decisiones y corregir malentendidos.

**Profesor:**
- Pedir dos o tres intervenciones breves.
- En cada una, preguntar: «¿Qué variable trataste?», «¿Qué decisión tomaste?», «¿Con qué dos números la justificas?».
- Si alguien confunde validación y entrenamiento al remuestrear, corregir en público.

**Alumnado:** voluntariamente, explicar su decisión en una o dos frases.

**Consigna que se puede leer en voz alta:**

> Contad solo la decisión y los números; no leáis todo el cuaderno.

**Resultado esperado:** el grupo ha oído al menos dos decisiones distintas y una corrección metodológica si fue necesaria.

**Si se atascan:** si nadie interviene, el profesor muestra una decisión del FAQ como ejemplo.

**Transición:** abrir la hoja de ruta `05f-ruta-trabajo-con-datos.md`.

---

### Bloque 9 — EXPLICACIÓN: Ruta de trabajo con datos (2:40–2:50)

**Abrir:** `03-machine-learning/01-teoria/05f-ruta-trabajo-con-datos.md`.

**Propósito:** dar al alumnado una lista de pasos para no perderse cuando trabaje con sus propios datos.

**Profesor:**
- Recorrer la hoja de ruta en pantalla en menos de 10 min.
- Detenerse solo en dos puntos: el split antes de cualquier ajuste y la prohibición de remuestrear validación/test.
- Señalar que el notebook `01-bloque1-pandas-eda-visualizacion.ipynb` pide `weather.csv`, que no está disponible.

**Alumnado:** leer la hoja de ruta y marcar los pasos que ya conoce.

**Consigna que se puede leer en voz alta:**

> Esta hoja es para consultar cuando trabajéis con vuestros datos. El orden importa: split antes de codificar, escalar o seleccionar.

**Resultado esperado:** el alumnado sabe dónde encontrar la hoja de ruta y cuáles son los dos errores que más hay que evitar.

**Transición:** cierre.

---

### Bloque 10 — CIERRE: Guardar, recoger evidencias y anotar (2:50–3:00)

**Abrir:** ninguno nuevo.

**Propósito:** consolidar lo hecho y dejar claro qué sigue pendiente.

**Profesor:**
- Pedir que guarden los cuadernos con las salidas.
- Recordar que la tarea 10–13 sigue abierta sin plazo fijado; no hay que entregar hoy.
- Anotar en el diario hasta dónde llegó el grupo.

**Alumnado:**
- Guardar cuadernos 11 y 12.
- Anotar una pregunta pendiente para la siguiente sesión.

**Consigna que se puede leer en voz alta:**

> Guardad los cuadernos con las salidas de hoy. La próxima sesión seguiremos con el trabajo autónomo o retomaremos Lab1, según lo que el profesor confirme.

**Resultado esperado:** todos los cuadernos guardados; el profesor tiene anotado el punto de avance.

**Qué actualizar en la hoja de ruta tras la confirmación del profesor:**
- Marcar como vistos los cuadernos 11 y 12.
- Dejar pendiente la aplicación a datos propios o Lab1.

## 7. Si falta tiempo o falla el entorno

- **Conservar:** codificación (one-hot/ordinal) y escalado en el cuaderno 11; diagnóstico de desbalanceo en el cuaderno 12.
- **Recortar o aplazar:** trabajo autónomo sobre datos propios; puesta en común; explicación final de la ruta de trabajo.
- **Alternativa ante fallo:** si el kernel no arranca, proyectar la primera tabla del cuaderno 11 y resolver las predicciones en papel; si no hay proyector, leer las conclusiones del cuaderno 12 en voz alta.
- **Qué no se debe dar por ejecutado o terminado:** ninguna celda que el alumnado no haya ejecutado en su propio equipo; la comprensión del remuestreo solo en entrenamiento.

## 8. Cierre y registro

- **Qué guardar:** cuadernos 11 y 12 con las salidas de la sesión.
- **Qué entregar:** nada hoy; la tarea 10–13 mantiene su enunciado actual y sin fecha límite.
- **Qué anotar como hecho/pendiente:**
  - Hecho: sesión de codificación, escalado y desbalanceo.
  - Pendiente: aplicación a datos propios; confirmar si se retoma Lab1 en la siguiente sesión.
- **Qué comunicar al grupo:**
  - "Hoy habéis ejecutado los cuadernos 11 y 12. El 09, el 10 y el 13 quedan para repaso; no los vamos a volver a impartir como bloques de clase."
- **Qué actualizar en la hoja de ruta tras la confirmación del profesor:**
  - Marcar cuadernos 11 y 12 como vistos.
  - Registrar si se llegó a aplicar la ruta a datos propios o a Lab1.
