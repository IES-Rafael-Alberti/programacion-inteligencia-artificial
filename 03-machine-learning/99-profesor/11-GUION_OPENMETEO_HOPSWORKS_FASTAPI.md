# Guion 11 — Open-Meteo → Hopsworks → FastAPI: obtener y servir datos

> PIA · UD3 · miércoles 2/12/2026 · **120 min** · [NUBE] para Open-Meteo y Hopsworks; [LOCAL] para la alternativa sin cloud y el servidor FastAPI de datos.
>
> Rutas relativas a la raíz de PIA.

## 1. Punto de partida confirmado

- **Avance confirmado:** cuaderno 09 ejecutado, 10 visto y demo de fuga del 13 realizada; no se repiten.
- **Explicado o presentado:** flujo CRISP-DM, construcción de datasets locales (vuelos + meteo) y primeras métricas/ingeniería con vuelos.
- **Pendiente de esta sesión:** cuadernos **06, 05 y 07**: obtener datos, mostrar una opción de almacenamiento y servirlos. Comprobar por separado el avance real de lunes y martes.

## 2. Objetivo de hoy

- **Al terminar, el alumnado podrá:**
  - Descargar datos horarios de Open-Meteo mediante su API pública y guardarlos en CSV/Parquet.
  - Explicar qué es una *feature store* y, si hay cuenta verificada, subir/leer un *feature group* en Hopsworks.
  - Levantar un pequeño servidor FastAPI que sirva muestras de ese CSV local con validación de entrada.
- **Mínimo alcanzable si falta tiempo:** el alumnado descarga los datos de Open-Meteo, guarda el CSV y muestra un `DataFrame`; el resto se aplaza.
- **No entra hoy:** entrenamiento de modelos, despliegue en producción, Docker, ni corrección/entrega de tareas.

## 3. Preparación previa docente

- [ ] **Archivos y datos disponibles:**
  - `03-machine-learning/02-ejemplos/06-openmeteo-clima.ipynb`
  - `03-machine-learning/02-ejemplos/05-hopsworks-feature-store.ipynb`
  - `03-machine-learning/02-ejemplos/07-fastapi-servidor-clima.ipynb`
  - `03-machine-learning/01-teoria/11-feature-store-hopsworks.md`
  - `03-machine-learning/01-teoria/09-despliegue-streamlit-fastapi.md` (consulta: comparativa Streamlit vs FastAPI)
  - `03-machine-learning/02-ejemplos/fastapi/Guia_FastAPI_Modelo.md`
- [ ] **Entorno y tramo necesario comprobados; límites de la validación anotados:**
  - El entorno `ud3` de Pixi **no incluye** `requests`, `fastapi`, `uvicorn` ni `hopsworks`.
  - Para ejecutar el cuaderno 06 hace falta un entorno con `requests` + `pandas` (+ `pyarrow` si se quiere Parquet).
  - Para ejecutar el cuaderno 07 hace falta un entorno con `fastapi`, `uvicorn`, `pandas` y `pydantic`.
  - Para ejecutar el cuaderno 05 hace falta instalar `hopsworks` y tener una cuenta con proyecto creado.
  - **Validación realizada por lectura, no por ejecución en este turno:** los tres cuadernos se han leído y se señalan las celdas o rutas que requieren adaptación antes del aula (ver bloques 2, 3 y 5).
- [ ] **Material que debe distribuirse y canal confirmado:**
  - Si se usa el repositorio: los cuadernos ya están en `03-machine-learning/02-ejemplos/`.
  - Si el alumnado no tiene el repo completo: copiar los tres cuadernos más el CSV de salida del bloque 1 en una carpeta plana.
- [ ] **Copia docente o alternativa ante fallos:**
  - Tener una copia local del CSV generado por el cuaderno 06 (`clima_sevilla.csv`) para continuar con FastAPI aunque falle la red en clase.
  - Preparar un `main.py` de FastAPI autocontenido que lea el CSV local y sirva `/datos`; no depender de que el alumnado ejecute el cuaderno 06 justo antes.

## 4. Archivos en orden de apertura

| Orden | Ruta visible desde la raíz | Para quién | Sección y momento de uso |
|---|---|---|---|
| 1 | `03-machine-learning/02-ejemplos/06-openmeteo-clima.ipynb` | Proyectar y parejas | Bloque 1: descarga Open-Meteo |
| 2 | `03-machine-learning/02-ejemplos/05-hopsworks-feature-store.ipynb` | Proyectar | Bloque 2: demo de feature store (condicional) |
| 3 | `03-machine-learning/01-teoria/11-feature-store-hopsworks.md` | Consulta docente | Bloque 2: qué es y cuándo usarla |
| 4 | `03-machine-learning/02-ejemplos/07-fastapi-servidor-clima.ipynb` | Proyectar y parejas | Bloques 3–5: servidor de datos |
| 5 | `03-machine-learning/02-ejemplos/fastapi/Guia_FastAPI_Modelo.md` | Consulta del alumnado | Bloque 4: estructura de un `main.py` con Pydantic |
| 6 | `03-machine-learning/01-teoria/09-despliegue-streamlit-fastapi.md` | Consulta | Cierre: diferenciar Streamlit de FastAPI |

**Solo consulta:** `03-machine-learning/02-ejemplos/fastapi/main.py` (usa `outputs/modelo_regresion.pkl`, que no existe en el repo; sirve como referencia de sintaxis, no como archivo ejecutable tal cual).

**No abrir hoy:** cuadernos 09, 10 y 13 (ya vistos o ejecutados), ni cuadernos 03, 04, 11, 12 (otra sesión).

## 5. Cronograma

| Bloque | Minutos | Tipo | Archivo/sección | Evidencia o resultado |
|---|---|---|---|---|
| 1a | 0–7 | EXPLICACIÓN | `06-openmeteo-clima.ipynb` | Interpretar parámetros, unidades y estructura del JSON |
| 1b | 7–22 | PRÁCTICA GUIADA | `06-openmeteo-clima.ipynb` | CSV generado o bloqueo de entorno documentado |
| 2 | 22–40 | DEMOSTRACIÓN / EXPLICACIÓN | `05-hopsworks-feature-store.ipynb` + `11-feature-store-hopsworks.md` | Saber qué es un feature group; demo real solo si hay cuenta/red |
| 3 | 40–52 | EXPLICACIÓN | `07-fastapi-servidor-clima.ipynb` + `Guia_FastAPI_Modelo.md` | Diferenciar `/datos` de `/predict`; tipo y límites del parámetro `n` |
| 4 | 52–75 | PRÁCTICA GUIADA | `07-fastapi-servidor-clima.ipynb` o `main.py` propio | Servidor levantado localmente y `/datos` responde |
| 5 | 75–105 | TRABAJO AUTÓNOMO | `07-fastapi-servidor-clima.ipynb` o `main.py` propio | Endpoint con parámetro `n` probado con navegador/curl |
| 6 | 105–115 | PUESTA EN COMÚN | — | Una pareja muestra su endpoint y una limitación |
| 7 | 115–120 | CIERRE | — | Nota de avance guardada; entorno detenido |

Total: **120 min**.

## 6. Desarrollo lineal

### Bloques 1a (0–7) y 1b (7–22) — Open-Meteo

**Abrir:** `03-machine-learning/02-ejemplos/06-openmeteo-clima.ipynb`, secciones «Configuración de la consulta» y «Conversión a DataFrame».

**Propósito:** mostrar que muchos datos útiles se obtienen de APIs abiertas y que el paso a tabla analizable es el mismo que con CSV locales.

**1a · EXPLICACIÓN — profesor:**
- Explicar la URL de Open-Meteo: latitud, longitud, variables (`temperature_2m`, `relative_humidity_2m`) y `timezone=auto`.
- Preguntar antes de ejecutar: «¿qué esperáis que contenga `data['hourly']`? ¿filas o columnas?».
- Mostrar cómo `pd.DataFrame(data['hourly'])` convierte la respuesta JSON en tabla.

**1b · PRÁCTICA GUIADA — alumnado:**
- Ejecutar en parejas el cuaderno 06 con una ciudad distinta de Sevilla (p. ej., Cádiz, Madrid, Barcelona).
- Comprobar que el `DataFrame` tiene `time` como índice y las otras dos como columnas; al guardar, `time` debe ser una columna del CSV.

**Consigna que se puede leer en voz alta:**

> Descargad los datos horarios de una ciudad, convertid la respuesta en `DataFrame`, y guardad el resultado en CSV. Si no os funciona la celda de guardado, comprobad primero si existe la carpeta `data/`.

**Resultado esperado:** un archivo `data/clima_<ciudad>.csv` con, como mínimo, las tres columnas esperadas.

**Comprobación antes de avanzar:** una pareja muestra `head()` y confirma que el índice `time` es de fecha/hora. Leer las tres primeras filas del CSV para comprobar el encabezado.

**Incompatibilidades detectadas en el cuaderno 06 (a corregir antes o durante la clase, sin editar el notebook compartido):**
- La celda `df.to_csv('data/clima_sevilla.csv')` asume que existe la carpeta `data/`. Si no existe, falla con `FileNotFoundError`. Solución: crear la carpeta manualmente (`mkdir data`) o añadir `import os; os.makedirs('data', exist_ok=True)` en una celda previa.
- El cuaderno guarda también Parquet, que requiere `pyarrow` instalado.
- Necesita conexión a Internet para `api.open-meteo.com`.

**Si se atascan:**
- Si falla la red: usar la copia docente `clima_sevilla.csv` para continuar con FastAPI y dejar anotado que Open-Meteo no se pudo probar.
- Si falta `requests` y hay red: guardar la respuesta JSON con `curl` y construir el `DataFrame` a partir del objeto `hourly`, no del JSON entero. Si no está preparada esta variante, usar el CSV de respaldo.

**Transición:** guardar el CSV en un lugar accesible para el bloque 4.

---

### Bloque 2 — DEMOSTRACIÓN / EXPLICACIÓN: ¿qué es una feature store? (22–40)

**Abrir:** `03-machine-learning/02-ejemplos/05-hopsworks-feature-store.ipynb` y, como apoyo conceptual, `03-machine-learning/01-teoria/11-feature-store-hopsworks.md`.

**Propósito:** entender el concepto de *feature store* y ver cómo Hopsworks materializa el flujo "subir una vez, leer desde varios sitios".

**Profesor:**
- Explicar el diagrama: EDA/preprocesado → feature store → entrenamiento / inferencia / API.
- Leer en voz alta la tabla "Cuándo usarla / Cuándo no es necesaria" de `11-feature-store-hopsworks.md`.
- Mostrar el cuaderno 05: `hopsworks.login()`, `get_feature_store()`, `get_or_create_feature_group()`, `insert()`, `read()`.

**Alumnado:**
- Observar la demo proyectada.
- Si hay cuenta verificada, seguir los pasos 1–3 del cuaderno con el CSV del bloque 1.
- Si no hay cuenta, anotar los tres métodos y qué hace cada uno.

**Consigna que se puede leer en voz alta:**

> Una *feature store* centraliza las transformaciones que varios modelos van a usar. Hoy la vemos como concepto; solo la ejecutamos si tenemos cuenta y red verificadas.

**Resultado esperado:**
- Con cuenta/red: un *feature group* `meteo_sevilla` creado y leído correctamente.
- Sin cuenta/red: el alumnado sabe qué hacen `login`, `get_or_create_feature_group`, `insert` y `read`.

**Comprobación antes de avanzar:** una persona del grupo nombra una ventaja y un caso en el que no merece la pena usar feature store.

**Incompatibilidades detectadas en el cuaderno 05 (a corregir antes o durante la clase):**
- El cuaderno lee `dataset_meteo.csv`, pero el cuaderno 06 genera `data/clima_sevilla.csv`. Para que la cadena funcione hay que renombrar/copiar el archivo o cambiar la ruta en la celda de carga.
- La librería `hopsworks` no está declarada en los entornos Pixi del módulo. Si no se dispone de un entorno aislado ya comprobado antes de clase, usar la alternativa local. No instalar durante la sesión.
- `hopsworks.login()` requiere una cuenta y, normalmente, una API key. No se puede dar por hecho que funcione sin configuración previa.

**Alternativa sin cloud (si no hay cuenta o red):**
- Ilustrar la reutilización: guardar el CSV con un nombre versionado (`feature_store_local/meteo_sevilla_v1.csv`) y leerlo con `pd.read_csv` desde otro notebook. Esto muestra el intercambio de una tabla, no equivale a una *feature store*.

**Transición:** cerrar la demo. Pasar a FastAPI, que es la parte obligatoria del día.

---

### Bloque 3 — EXPLICACIÓN: de un CSV a una API (40–52)

**Abrir:** `03-machine-learning/02-ejemplos/07-fastapi-servidor-clima.ipynb` y `03-machine-learning/02-ejemplos/fastapi/Guia_FastAPI_Modelo.md`.

**Propósito:** distinguir entre "tener datos" y "servir datos" mediante una API REST con validación.

**Profesor:**
- Explicar que FastAPI es un framework para construir APIs, no una interfaz gráfica.
- Mostrar el código del cuaderno 07: `app = FastAPI()`, carga del CSV, `@app.get("/datos")` con parámetro `n`. El cuaderno tipa `n` como entero pero no limita su rango; comprobar que se rechazan explícitamente valores fuera de `1..len(df)` en la copia de aula.
- Comparar con `Guia_FastAPI_Modelo.md`: allí el endpoint es `/predict` y recibe un objeto Pydantic; aquí servimos datos, no predicciones.
- Preguntar: «¿qué ventaja tiene que `n` sea un parámetro tipificado frente a leerlo como string genérico?».

**Alumnado:**
- Leer el cuaderno 07 y la guía.
- Predecir qué devolverá `df.sample(n).to_dict(orient="records")` antes de ejecutar.

**Consigna que se puede leer en voz alta:**

> Hoy no entrenamos un modelo. Servimos los datos meteorológicos que acabamos de obtener. Más adelante podremos añadir un `/predict` si entrenamos un modelo con esos datos.

**Resultado esperado:** el alumnado entiende la diferencia entre `/datos` (GET, parámetro `n`) y `/predict` (POST, cuerpo JSON).

**Comprobación antes de avanzar:** una persona describe qué cambiaría en `/datos` para devolver solo las últimas 24 h en vez de filas aleatorias.

**Incompatibilidades detectadas en el cuaderno 07 (a corregir antes o durante la clase):**
- El cuaderno lee `data/clima_sevilla.csv`; depende del bloque 1. Si el alumnado usó otra ciudad, debe cambiar la ruta.
- La celda `uvicorn nombre_modulo:app --reload` está marcada como código Python, pero contiene un comando de terminal y un nombre de módulo ficticio. No ejecutarla como Python: copiar la celda de la aplicación a `main.py` y lanzar `python -m uvicorn main:app` desde la carpeta del script, con el intérprete preparado.
- FastAPI y uvicorn no están en el entorno `ud3` de Pixi.

**Transición:** pasar de leer el cuaderno a escribir/levantar un `main.py` propio.

---

### Bloque 4 — PRÁCTICA GUIADA: levantar FastAPI con datos locales (52–75)

**Abrir:** editor de texto + terminal; referencia en `03-machine-learning/02-ejemplos/07-fastapi-servidor-clima.ipynb`.

**Propósito:** tener un endpoint HTTP funcionando que sirva datos reales.

**Profesor:**
- Crear un `main.py` mínimo (ver consigna) que lea el CSV del bloque 1.
- Levantar el servidor con `uvicorn main:app --reload`.
- Mostrar `http://127.0.0.1:8000/docs` y probar `/datos` desde el navegador.

**Alumnado:**
- En parejas, crear su `main.py` en la misma carpeta donde está el CSV.
- Levantar uvicorn y comprobar que `http://127.0.0.1:8000/datos?n=3` devuelve JSON.

**Consigna que se puede leer en voz alta:**

> Cread un `main.py` que cargue vuestro CSV y exponga `/datos` con un parámetro `n`. Levantad el servidor y abrid la URL en el navegador. No copiéis el código del cuaderno sin entender qué hace cada línea.

**Resultado esperado:**
- Terminal mostrando `Uvicorn running on http://127.0.0.1:8000`.
- Navegador/curl devolviendo un JSON con `n` filas del CSV.

**Comprobación antes de avanzar:** cada pareja muestra una respuesta JSON válida.

**Si se atascan:**
- Si falta `fastapi` o `uvicorn`: usar el entorno que haya sido comprobado antes de clase. Si solo funciona en el equipo docente, proyectar la ejecución y dejar que las parejas diseñen y comprueben el resultado; no dar por ejecutada la práctica individual.
- Si el puerto 8000 está ocupado: `uvicorn main:app --reload --port 8001`.
- Si el CSV no se encuentra: revisar desde qué carpeta se lanzó uvicorn; el path relativo parte de ahí.

**Transición:** guardar `main.py` y dejar el servidor corriendo para el bloque 5.

---

### Bloque 5 — TRABAJO AUTÓNOMO: ampliar el endpoint (75–105)

**Abrir:** editor + terminal; referencia en `03-machine-learning/02-ejemplos/fastapi/Guia_FastAPI_Modelo.md`.

**Propósito:** practicar la modificación de un endpoint con validación y prueba desde cliente.

**Alumnado (en parejas):**
- Añadir un endpoint `/resumen` que devuelva el número de filas, la fecha mínima y la fecha máxima del dataset.
- Si sobra tiempo, añadir `/rango` con parámetros `inicio` y `fin` de tipo `datetime.date` para que FastAPI valide las fechas. Probar con fechas presentes en el CSV y una fecha inválida (422).
- Probar ambos endpoints con navegador, `curl` o la documentación automática (`/docs`).

**Consigna que se puede leer en voz alta:**

> Ampliad la API con `/resumen` y `/rango`. Usad la documentación automática para probarlos. Si no llegáis a `/rango`, dejadlo como comentario con la idea.

**Resultado esperado:**
- `/resumen` devuelve un JSON con `filas`, `fecha_inicio`, `fecha_fin`.
- `/rango` devuelve las filas filtradas si se pasan fechas del CSV, o un error 422 si la fecha es inválida.

**Condición de parada:** cuando una pareja tenga `/resumen` funcionando y haya probado `/rango` o `/datos` con al menos dos valores distintos de `n`.

**Ayuda permitida:**
- Revisar `Guia_FastAPI_Modelo.md` para ver cómo se declaran parámetros tipizados.
- Preguntar al profesor por el filtro de fechas con pandas (`df.loc[rango]` o `df.between`).

**Si se atascan:**
- Si no funciona la fecha: convertir la columna `time` a `datetime` al cargar el CSV (`parse_dates=["time"]`).
- Si no llegan a `/rango`: dejar un comentario con el filtro propuesto y probar solo `/resumen`.

**Transición:** detener el servidor (`Ctrl+C`) y preparar una nota breve de lo conseguido.

---

### Bloque 6 — PUESTA EN COMÚN (105–115)

**Quién interviene:** dos parejas elegidas al azar, una con la ruta fácil (`/datos`) y otra con `/resumen` o `/rango`.

**Formato:** 2 min por pareja: muestran la URL, la respuesta JSON y una limitación.

**Pregunta para cerrar:**

> ¿Qué parte de este flujo (Open-Meteo → Hopsworks → FastAPI) se podría automatizar para que cada mañana tengamos datos actualizados sirviéndose solos?

**Conclusión que recoger:**
- Open-Meteo aporta los datos crudos.
- Hopsworks centraliza variables para reutilizarlas; la carpeta versionada solo ilustra el intercambio local de una tabla.
- FastAPI expone esos datos a otros programas.

**Transición:** pasar al cierre y registro.

---

### Bloque 7 — CIERRE (115–120)

**Qué guardar:**
- El CSV generado en el bloque 1.
- El `main.py` con los endpoints `/datos` y, si se alcanzó, `/resumen` y `/rango`.
- Captura o nota de la respuesta JSON de cada endpoint probado.

**Qué entregar:** nada nuevo; esto es práctica de aula.

**Qué anotar como hecho/pendiente:**
- Registrar por separado si se descargaron datos, si se ejecutó Hopsworks o solo se explicó, y si FastAPI respondió en los equipos del alumnado.

**Qué comunicar al grupo:**
- "Hoy hemos visto el camino completo: conseguir datos, pensar dónde guardarlos y servirlos. El modelo llega después."

## 7. Si falta tiempo o falla el entorno

- **Conservar:**
  - El flujo conceptual: Open-Meteo → almacenamiento → FastAPI.
  - La práctica mínima: descargar CSV y levantar `/datos`.
- **Recortar o aplazar:**
  - La demo de Hopsworks se reduce a explicación teórica si no hay cuenta/red verificada.
  - `/resumen` y `/rango` se dejan como ejercicio autónomo fuera de clase si faltan más de 15 min.
- **Alternativa ante fallo:**
  - Sin red: usar el CSV docente preparado y construir FastAPI sobre él.
  - Sin `hopsworks`: mostrar una reutilización local del CSV y explicar qué no reproduce del servicio.
  - Sin FastAPI instalado: mostrar el código y probar la lógica con `curl` a un servidor que ya tenga el profesor levantado, o explicar el mecanismo sin ejecución.
- **Qué no se debe dar por ejecutado o terminado:**
  - No afirmar que `/datos` sirve predicciones; hoy solo sirve datos.
  - No dar por hecho que el alumnado tiene `hopsworks` funcionando sin haber verificado cuenta y entorno.
  - No considerar que el cuaderno 07 funciona "tal cual" sin sacar el código a un archivo `.py` y lanzar uvicorn.

## 8. Cierre y registro

- **Qué guardar:**
  - `data/clima_*.csv` (o el CSV docente usado como alternativa).
  - `main.py` del servidor FastAPI.
  - Nota con las URLs probadas y las respuestas.
- **Qué entregar, si ya está acordado:** nada; es seguimiento de aula.
- **Qué anotar como hecho/pendiente:**
  - Diferenciar obtención, concepto o ejecución real de Hopsworks y servicio local; anotar qué bloque quedó pendiente.
- **Qué comunicar al grupo:** servir datos y servir una predicción son dos trabajos distintos. Esta práctica no modifica Lab1 ni la tarea 10–13.
- **Qué actualizar en la hoja de ruta tras la confirmación del profesor:** marcar cuadernos 05, 06 y 07 como vistos o ejecutados según el avance real.

## 9. Preparación y validación real pendiente (no ejecutada en este turno)

Antes del miércoles 2/12 el docente debe:

1. **Entorno de ejecución:** decidir si se usa `ud3` ampliado con `requests`, `fastapi`, `uvicorn` y opcionalmente `hopsworks`, o un entorno nuevo. No usar `pip` global sin avisar.
2. **Cuaderno 06:** comprobar que la carpeta `data/` existe o añadir una celda con `os.makedirs('data', exist_ok=True)` en una copia local/docente.
3. **Cuaderno 05:** verificar que se dispone de cuenta de Hopsworks, proyecto creado y API key configurada; si no, preparar la alternativa local.
4. **Cuaderno 07:** decidir si se ejecuta desde el notebook con `nest_asyncio` o, preferiblemente, se saca el código a `main.py` y se levanta con uvicorn.
5. **Rutas de CSV:** unificar el nombre del archivo entre bloques (`clima_sevilla.csv` del 06, `dataset_meteo.csv` del 05, y `data/clima_sevilla.csv` del 07) para evitar que el alumnado se pierda.
6. **Copia de respaldo:** tener un CSV meteorológico local preparado por si falla Open-Meteo.
7. **Prueba real:** ejecutar los tres cuadernos y el `main.py` en el entorno elegido; anotar tiempos reales y posibles errores.

> **Nota honesta:** este guion se ha construido leyendo los cuadernos y detectando incompatibilidades de rutas y dependencias. No se ha ejecutado ningún servicio, no se ha instalado ninguna librería y no se ha conectado a Hopsworks en su elaboración.
