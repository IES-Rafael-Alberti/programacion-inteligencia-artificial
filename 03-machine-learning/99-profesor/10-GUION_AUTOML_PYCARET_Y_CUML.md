# Guion — AutoML con PyCaret y cuML vs scikit-learn (UD3)

> PIA · UD3 · martes 1/12/2026 · 120 min · plan vigente.
>
> [LOCAL] para los respaldos; la carga de `diamond` necesita red o caché.
>
> Rutas relativas a la raíz del módulo PIA.

## 1. Punto de partida confirmado

- **Confirmado el 29/11:** se ejecutó el 09, se vio el 10 y se hizo la demo del 13. No consta hasta dónde llegó cada estudiante.
- **Explicado o presentado, pero pendiente de práctica:** Lab1 de películas sigue sin arranque oficial confirmado; parte del alumnado lo trabaja por su cuenta.
- **Pendiente real:** cuadernos 03–07 y 11–12 de UD3. Este guion cubre los cuadernos 03 (PyCaret) y 04 (cuML vs scikit-learn) en una sesión de 2 h.

## 2. Objetivo de hoy

- **Al terminar, el alumnado podrá:**
  - Configurar un experimento de PyCaret con `setup`/`RegressionExperiment` y comparar 2–3 modelos candidatos con una métrica justificada.
  - Leer una tabla de comparación de PyCaret e identificar qué cambia al variar la métrica de ordenación y el número de modelos.
  - Distinguir cuándo cuML puede acelerar un modelo de scikit-learn y cuándo la comparación es injusta por el tamaño del dataset, la transferencia CPU↔GPU, el criterio de evaluación o la partición.
  - Comparar una regresión logística de scikit-learn con su equivalente en cuML si hay GPU y entorno RAPIDS verificados. Sin ellos, ejecutar solo scikit-learn y registrar «GPU no probada».
- **Mínimo alcanzable si falta tiempo:**
  - Ver la demo de PyCaret con el respaldo verificable (`load_diabetes`) y completar la comparación de 2 modelos.
  - Ver la demo de cuML con un solo modelo y discutir las condiciones que afectan la comparación, aunque no se ejecute en GPU.
- **No entra hoy:**
  - Instalación de entornos, paquetes ni kernels.
  - Cambios en Moodle, manifiestos, `pixi.toml` o publicación al repo remoto.
  - Ejecutar el notebook 03 con el dataset `diamond` si no hay red (no se ha verificado localmente).
  - Ampliaciones tipo AutoGluon, scikit-learn+Optuna o FLAML; se dejan como contexto docente, no como bloque de instalación.

## 3. Preparación previa docente

- [ ] **Entorno comprobado:** `pixi` con la feature `ud3-pycaret` está instalado e importable (`PyCaret 3.3.2`, Python 3.11.15, NumPy 1.26.4, pandas 2.1.4, scikit-learn 1.4.2). No hace falta crear ni mezclar con el entorno `ud3`.
- [ ] **Respaldo verificable sin red:** smoke test ejecutado en `ud3-pycaret` desde carpeta temporal con `load_diabetes` (scikit-learn). Resultado: `lr` MAE CV 45,9369; `ridge` MAE CV 53,3540. Se usará este respaldo si el notebook 03 no puede cargar `diamond` por falta de red. El dataset es el conjunto de ejemplo de progresión de la enfermedad (escala numérica), no unidades clínicas ni diagnóstico.
- [ ] **Notebook 03:** `03-machine-learning/02-ejemplos/03-bloque3-pycaret-modelado-automatico.ipynb`. Usa `get_data('diamond')` de PyCaret; no se ha ejecutado localmente. Prever acceso a red o el respaldo `load_diabetes`.
- [ ] **Notebook 04:** `03-machine-learning/02-ejemplos/04-cuml-vs-sklearn-demo.ipynb`. La primera celda importa RAPIDS sin guarda; la carga conjunta de datos también pide California Housing por red. Para el recorrido CPU sin red, saltar ambas celdas, ejecutar `import time; from sklearn.datasets import load_breast_cancer; X_cls, y_cls = load_breast_cancer(return_X_y=True)` y ejecutar solo el tramo CPU de la sección 2 (antes de `try:`). Comprobado en `ud3` en `manwe` (exactitud 0,965); cuML/GPU no se ha probado en aula.
- [ ] **Copia docente / alternativa ante fallo:** tener a mano el snippet del smoke test de PyCaret y una celda de cuML CPU aislada. Si el alumnado no tiene el entorno, proyectar la demo del profesor.
- [ ] **Material que debe distribuirse:** ninguno. Los cuadernos ya están en el repositorio. No se publica nada en Moodle hoy.

## 4. Archivos en orden de apertura

| Orden | Ruta visible desde la raíz | Para quién | Sección y momento de uso |
|---|---|---|---|
| 1 | `03-machine-learning/02-ejemplos/03-bloque3-pycaret-modelado-automatico.ipynb` | Profesor y alumnado | Bloque 1–3: introducción, setup y `compare_models` con PyCaret. |
| 2 | `03-machine-learning/02-ejemplos/04-cuml-vs-sklearn-demo.ipynb` | Profesor y alumnado | Bloque 4–6: un modelo cuML vs scikit-learn, con o sin GPU. |
| 3 | `pixi.toml` | Solo consulta docente | Ver líneas 34–43: feature `ud3-pycaret` y por qué es un entorno aislado. |

**Solo consulta:**
- `03-machine-learning/01-teoria/00-indice-ml-scikit-cuml.md` — contexto docente sobre dónde encajan PyCaret y cuML en el resto de UD3.
- `00-planificación/GUIA_NUBE-LOCAL-Y-CURSOS-AWS-ACADEMY.md` — si surge la pregunta de dónde probar GPU cuando no haya tarjeta local.

**No abrir hoy:**
- Cuadernos 05–07, 08–10, 11–13; guiones 04–09; Moodle; correcciones de UD2.

## 5. Cronograma

| Bloque | Minutos | Tipo | Archivo/sección | Evidencia o resultado |
|---|---|---|---|---|
| 1 | 0–5 | EXPLICACIÓN | Ninguno (contexto oral) | El alumnado sabe qué dos herramientas se van a probar y por qué no se instala nada. |
| 2 | 5–25 | DEMOSTRACIÓN | `03-bloque3-pycaret-modelado-automatico.ipynb`, secciones 1–3 | Setup de PyCaret y comparación de 2–3 modelos con métrica justificada. |
| 3 | 25–50 | PRÁCTICA GUIADA | Mismo notebook + respaldo `load_diabetes` | Ejecutar `setup` y limitar los candidatos con `compare_models(include=...)`; justificar la métrica. |
| 4 | 50–60 | PUESTA EN COMÚN | Mismo notebook | Comparar qué modelo salió primero y por qué cambia con la métrica. |
| 5 | 60–65 | DESCANSO / TRANSICIÓN | Cambiar a RAPIDS comprobado o a `ud3` para CPU | Cuaderno guardado, intérprete identificado. |
| 6 | 65–85 | DEMOSTRACIÓN | `04-cuml-vs-sklearn-demo.ipynb`, sección 2 | Regresión logística: comparar CPU/GPU solo si las dos ejecuciones son posibles. |
| 7 | 85–110 | PRÁCTICA GUIADA | Mismo notebook | Ejecutar el tramo disponible y anotar si se probó GPU. |
| 8 | 110–120 | CIERRE | Ninguno | Recoger evidencias, anotar avance y próximo paso. |

**Total: 120 minutos.**

## 6. Desarrollo lineal

### Bloque 1 — EXPLICACIÓN: Qué vamos a probar hoy (0–5 min)

**Abrir:** nada todavía; solo explicación oral.

**Propósito:** situar PyCaret y cuML en el mapa de UD3 sin confundirlas con scikit-learn ni con el AutoML de producción.

**Profesor:**
- "Hasta ahora hemos entrenado modelos celda a celda con scikit-learn. Hoy vamos a ver dos atajos: uno que automatiza el preprocesado y la comparación de modelos (PyCaret) y otro que acelera modelos clásicos en GPU (cuML)."
- "No vamos a instalar nada. El entorno `ud3-pycaret` ya está preparado y verificado. Si alguien no lo tiene, seguirá la demo proyectada."
- "Al final de cada bloque vais a poder decir: ¿qué modelo ganó, con qué métrica y bajo qué condiciones?"

**Alumnado:** escucha y responde: ¿qué partes del pipeline de ML creen que consume más tiempo?

**Consigna que se puede leer en voz alta:**

> Probamos PyCaret en su entorno aislado. Después comparamos con cuML solo si el equipo preparado lo permite; en caso contrario trabajamos en CPU.

**Resultado esperado:** el grupo sabe que hay dos bloques separados por herramienta y kernel.

**Comprobación antes de avanzar:** al menos tres estudiantes nombren una fase del pipeline (carga, split, preprocesado, entrenamiento, evaluación).

**Si se atascan:** no importa; la pregunta sirve de transición.

**Transición:** abrir el cuaderno 03.

---

### Bloque 2 — DEMOSTRACIÓN: PyCaret, setup y comparación rápida (5–25 min)

**Abrir:** `03-machine-learning/02-ejemplos/03-bloque3-pycaret-modelado-automatico.ipynb`, secciones "Carga de datos" y "Configuración del entorno de trabajo con `setup`".

**Propósito:** mostrar que PyCaret es un envoltorio que automatiza el preprocesado y la comparación, pero que la métrica y los modelos elegidos deben decidirse.

**Historia:** "Un cliente nos pide una primera estimación del precio de un diamante. No queremos programar paso a paso la limpieza; queremos una primera tabla de candidatos en pocos minutos."

**Datos/unidades:** el cuaderno propone `diamond` (características de diamantes, precio en dólares). Si no hay red, se usa el respaldo `load_diabetes` de scikit-learn: diez variables escaladas más target numérico (escala de progresión, no diagnóstico clínico).

**Profesor:**
1. Mostrar la celda de carga con `get_data('diamond')`. Advertir: este paso **requiere red** y no se ha verificado offline.
2. Si `diamond` falla, ejecutar el respaldo docente:

```python
from pycaret.regression import RegressionExperiment
from sklearn.datasets import load_diabetes

exp = RegressionExperiment()
df = load_diabetes(as_frame=True).frame
exp.setup(
    data=df,
    target='target',
    session_id=42,
    fold=3,
    n_jobs=1,
    html=False,
    verbose=False,
)
best = exp.compare_models(
    include=['lr', 'ridge'],
    sort='MAE',
    verbose=False,
    errors='raise',
)
```

3. Mostrar `exp.pull()[['Model', 'MAE']]` e interpretar la salida del respaldo: `lr` 45,9369 frente a `ridge` 53,3540. Explicar que MAE mide el error absoluto medio en las mismas unidades que el objetivo.
4. Cambiar `sort='R2'` y mostrar cómo el orden puede variar. Preguntar: ¿cuál métrica importa más para el problema?

**Alumnado:** observa, predice cuál modelo ganará con R2 y anota la pregunta.

**Consigna que se puede leer en voz alta:**

> Fijaos en tres cosas: qué hace `setup` automáticamente, qué modelos comparamos y por qué elegimos MAE o R2.

**Resultado esperado:** tabla de comparación con al menos dos modelos y una métrica dominante.

**Comprobación antes de avanzar:** un estudiante resuma: "`setup` hace split, escalado, imputación... y `compare_models` entrena varios modelos con validación cruzada".

**Si se atascan:** si el entorno no arranca, proyectar la salida del smoke test y seguir.

**Transición:** guardar el notebook; pasar a la práctica guiada del mismo cuaderno.

---

### Bloque 3 — PRÁCTICA GUIADA: Ejecutar PyCaret con presupuesto de tiempo (25–50 min)

**Abrir:** mismo cuaderno 03, secciones de `setup` y `compare_models`.

**Propósito:** que el alumnado toque los parámetros y vea el coste de comparar más modelos o más folds.

**Profesor:**
- "Vais a ejecutar la misma estructura, pero con una decisión propia: 2 o 3 modelos, 3 o 5 folds, y una métrica. Tened en cuenta que más modelos = más tiempo."
- Repartir la ayuda: quien use `diamond` elija `include=['lr', 'dt', 'rf']` y `sort='MAE'`; quien use `load_diabetes` use `['lr', 'ridge', 'lasso']`.

**Alumnado:**
- En parejas o individualmente, ejecutar una celda de setup y una de `compare_models`.
- Anotar en un papel o celda markdown:
  - modelo ganador,
  - métrica obtenida,
  - tiempo aproximado,
  - por qué eligieron esa métrica.

**Consigna que se puede leer en voz alta:**

> Ejecutad `setup` con `session_id` fijo, luego `compare_models` con 2 o 3 candidatos. Elegid una métrica y justificadla en una frase. Si `diamond` no carga, usad `load_diabetes`.

**Resultado esperado:** cada estudiante tiene una tabla de comparación y una frase de justificación.

**Comprobación antes de avanzar:** al menos la mitad del grupo muestra la tabla y sabe cuál es la métrica principal.

**Si se atascan:**
- Si `setup` pide confirmación: añadir `html=False, verbose=False`.
- Si `compare_models` tarda mucho: reducir a 2 modelos y `fold=3`.
- Si el entorno no existe: apuntarse la métrica de la demo del profesor.

**Transición:** recoger pantallas; puesta en común.

---

### Bloque 4 — PUESTA EN COMÚN: Qué cambia la métrica en PyCaret (50–60 min)

**Abrir:** tabla de resultados del bloque anterior (pantalla compartida o pizarras digitales).

**Propósito:** consolidar que la herramienta no decide por nosotros; la métrica y el problema sí.

**Profesor:**
- Pide a 2–3 parejas que lean su ganador, métrica y justificación.
- Escribe en la pizarra: problema de regresión → MAE/RMSE/R2; problema de clasificación → accuracy/F1/precisión/exhaustividad.
- Pregunta: "Si dos modelos cambian de orden al pasar de MAE a R2, ¿significa que uno es mejor que el otro?"

**Alumnado:** interviene brevemente; toma nota.

**Consigna que se puede leer en voz alta:**

> La herramienta ordena modelos según la métrica que le pedimos. Cambiar la métrica puede cambiar el ganador.

**Resultado esperado:** el grupo distingue entre la comodidad de PyCaret y la responsabilidad de elegir métrica.

**Comprobación antes de avanzar:** alguien da un ejemplo concreto de cuándo MAE es preferible a R2.

**Si se atascan:** ofrecer ejemplo: "Si un error de 10 000 $ es tan grave en una casa cara como en una barata, MAE. Si castigar grandes errores importa más, RMSE."

**Transición:** guardar todo; descanso de 5 min y cambio de kernel.

---

### Bloque 5 — DESCANSO / TRANSICIÓN: Cambio de herramienta y kernel (60–65 min)

**Abrir:** nada; solo instrucciones.

**Propósito:** dejar claro que PyCaret y cuML viven en espacios distintos.

**Profesor:**
- "PyCaret es un envoltorio de alto nivel. cuML, en cambio, son modelos individuales que corren en GPU cuando se puede."
- Guardar el cuaderno 03. Salir del entorno `ud3-pycaret`: elegir el intérprete RAPIDS verificado o `ud3` para ejecutar solo CPU.

**Alumnado:** guarda, cambia de kernel si es necesario, abre el cuaderno 04.

**Consigna que se puede leer en voz alta:**

> Guardad el cuaderno 03 y abrid el 04. Si no hay RAPIDS, seguid el recorrido CPU de la preparación; no ejecutéis todas las celdas.

**Resultado esperado:** todos tienen abierto el cuaderno 04.

**Comprobación antes de avanzar:** circulad y confirmad que el 75 % del grupo tiene el cuaderno 04 abierto.

**Si se atascan:** ayudar a seleccionar el kernel; si no hay kernel con cuML, seguir en modo observación.

**Transición:** demo de cuML.

---

### Bloque 6 — DEMOSTRACIÓN: cuML, un modelo y sus condiciones (65–85 min)

**Abrir:** `03-machine-learning/02-ejemplos/04-cuml-vs-sklearn-demo.ipynb`, sección 2 («Regresión logística: CPU vs GPU»).

**Propósito:** mostrar que cuML no siempre gana; depende del dataset, la transferencia de datos, el criterio y la GPU.

**Historia:** "Tenemos un dataset mediano y queremos saber si merece la pena moverlo a GPU. La respuesta corta es: depende."

**Datos/unidades:**
- Sección 2: `load_breast_cancer`, 569 filas × 30 características, clasificación binaria.

**Profesor:**
1. Si el intérprete RAPIDS está preparado, ejecutar la celda de versiones y recuento de dispositivos. Si no, omitirla.
2. Cargar solo `load_breast_cancer` y ejecutar la regresión logística de la sección 2 con la misma partición.
3. Con RAPIDS verificado, ejecutar también el tramo GPU. En CPU, detenerse antes de `try:`; comparar la calidad obtenida con la que se esperaría comprobar en GPU, sin inventar tiempos ni aceleraciones.
4. Destacar los cuatro condicionantes escritos en el cuaderno:
   - **Tamaño del dataset:** en 569 filas la CPU puede ganar por el coste de copiar a GPU.
   - **Partición:** `train_test_split` con `stratify` en clasificación.
   - **Criterio de evaluación:** `accuracy_score` no es lo mismo que F1 o AUC.
   - **Transferencia CPU↔GPU:** `cp.asarray` y `cp.asnumpy` quedan fuera de la medición de `fit` del cuaderno. La primera ejecución tampoco aísla inicialización o sincronización GPU, así que estos tiempos no son un benchmark.

**Alumnado:** observa, anota si hay GPU y cuánto tarda cada versión.

**Consigna que se puede leer en voz alta:**

> No miréis solo quién es más rápido. Mirad cuántas filas hay, cuánto cuesta mover los datos y con qué métrica comparáis.

**Resultado esperado:** una ejecución con mensaje claro de CPU o GPU y un tiempo registrado.

**Comprobación antes de avanzar:** un estudiante enumere dos condiciones que afectan la comparación.

**Si se atascan:** si la GPU falla, leer el mensaje de error en voz alta y explicar que es un fallback normal, no un fallo de la clase.

**Transición:** pasar a la práctica guiada con un solo modelo.

---

### Bloque 7 — PRÁCTICA GUIADA: Ejecutar un modelo en cuML y documentar condiciones (85–110 min)

**Abrir:** mismo cuaderno 04, sección 2 o 4.

**Propósito:** que el alumnado ejecute un único modelo y reflexione sobre por qué los tiempos varían.

**Profesor:**
- "Vais a ejecutar una sola sección: la 2 (regresión logística) o la 4 (K-Means). No activéis todo el cuaderno."
- "Anotad en una celda markdown: ¿hay GPU?, ¿qué modelo usasteis?, ¿tiempo CPU?, ¿tiempo GPU o mensaje de fallback?, ¿cuántas filas y columnas?"

**Alumnado:**
- Ejecuta la sección elegida.
- Completa una mini-ficha:
  - Dataset: Breast Cancer / Wine / blobs propios.
  - Filas × columnas.
  - GPU disponible: Sí / No / No sé.
  - Tiempo CPU (s):
  - Tiempo GPU (s) o mensaje de fallback:
  - Métrica usada:

**Consigna que se puede leer en voz alta:**

> Ejecutad solo un modelo de cuML vs scikit-learn. Rellenad la mini-ficha con filas, columnas, GPU sí/no, tiempos y métrica.

**Resultado esperado:** cada estudiante tiene una mini-ficha con al menos tiempo CPU y estado de GPU.

**Comprobación antes de avanzar:** circulad y verificad que nadie esté ejecutando secciones de red, instalación o cuadernos ajenos.

**Si se atascan:**
- Si `cuml` no importa: anotar "GPU/cuML no disponible" y medir solo CPU.
- Si la celda tarda mucho: reducir `n_estimators`, `n_samples` o `max_iter`.
- Si hay error de memoria GPU: detener y explicar que la GPU del aula tiene límite.

**Transición:** recoger evidencias; cierre.

---

### Bloque 8 — CIERRE: Qué guardar y qué queda pendiente (110–120 min)

**Abrir:** ninguno.

**Propósito:** consolidar lo aprendido y dejar anotado el punto de parada.

**Profesor:**
- "Hoy no hemos aprendido un modelo nuevo; hemos aprendido a usar dos herramientas que aceleran o automatizan pasos que ya conocíamos."
- Pide a 2 estudiantes que lean su mini-ficha de cuML.
- Recuerda: "PyCaret decide nada; nosotros elegimos métrica y modelos. cuML no siempre gana; depende del tamaño, la transferencia y la GPU."
- Anunciar que la siguiente sesión retomará los cuadernos 05–07 (Hopsworks / Open-Meteo / FastAPI) según planificación previa, pero se confirmará al inicio.

**Alumnado:**
- Guarda los notebooks.
- Entrega la mini-ficha si el profesor la recoge (no es una entrega formal de Moodle; solo seguimiento de clase).

**Consigna que se puede leer en voz alta:**

> Guardad el notebook y anotad: una ventaja y una limitación de PyCaret, y una ventaja y una limitación de cuML.

**Resultado esperado:** cada estudiante tiene una anotación breve.

**Comprobación antes de avanzar:** algunos voluntarios lean sus dos limitaciones.

**Si se atascan:** no se prolonga; se recoge en la siguiente sesión.

**Transición:** fin de clase.

## 7. Si falta tiempo o falla el entorno

- **Conservar:**
  - Demo de PyCaret con el respaldo `load_diabetes` verificado.
  - Demo de cuML con un solo modelo, aunque sea solo CPU.
  - Discusión sobre métrica y condiciones de comparación.
- **Recortar o aplazar:**
  - La práctica guiada de PyCaret se reduce a ejecutar solo 2 modelos en lugar de 3.
  - La práctica guiada de cuML se reduce a ver la demo del profesor.
  - La puesta en común se acorta a 5 min.
- **Alternativa ante fallo:**
  - Si el entorno `ud3-pycaret` no arranca en algún equipo, proyectar la salida del smoke test y que el alumnado copie la estructura en una celda propia.
  - Si no hay GPU en ningún equipo, ejecutar solo las celdas CPU del cuaderno 04 y discutir qué pasaría con GPU.
- **Qué no se debe dar por ejecutado o terminado:**
  - El notebook 03 con `diamond` no se ha verificado offline; no afirmar que funciona sin red.
  - La comparación cuML vs CPU no se puede generalizar; cada resultado depende del equipo, dataset y métrica.
  - Lab1 de películas no se arranca en esta sesión.

## 8. Cierre y registro

- **Qué guardar:**
  - `03-bloque3-pycaret-modelado-automatico.ipynb` con las celdas ejecutadas propias.
  - `04-cuml-vs-sklearn-demo.ipynb` con la mini-ficha de cuML.
- **Qué entregar, si ya está acordado:** nada en Moodle. Solo seguimiento de clase si el profesor lo pide.
- **Qué anotar como hecho/pendiente:**
  - Hecho: cuadernos 03 y 04 vistos/ejecutados según alcance real.
  - Pendiente: cuadernos 05–07 y 11–12 de UD3; arranque oficial de Lab1.
- **Qué comunicar al grupo:**
  - "PyCaret y cuML son herramientas útiles, pero no mágicas. La clave sigue siendo entender qué métrica, qué datos y qué condiciones hay detrás de cada número."
- **Qué actualizar en la hoja de ruta tras la confirmación del profesor:**
  - Marcar cuadernos 03 y 04 como vistos/ejecutados en la fecha correspondiente.
  - Dejar constancia de que no se publicó en Moodle ni se instaló nada nuevo.
