# Sesión de 3 h — Seaborn, Plotly y EDA con Titanic

> Documento interno del profesorado. No publicar en el repositorio del alumnado ni en Moodle.
>
> **Duración:** 3 h según el horario del §5b, pensado para el lunes. El §5 es una alternativa reducida de 2 h para martes/miércoles; no se concatenan los dos horarios.

## 1. Encaje

**Ajuste docente 09/11:** hoy se priorizan pandas, Seaborn, Plotly y EDA. Si se abre ML al final, se cambia explícitamente a **UD3**: `03-machine-learning/01-teoria/05a-marco-crisp-dm.md`, enlazando con su guía `05-preparacion-datos-ml.md`. El código sklearn del apartado 4 de Titanic queda como material a reutilizar dentro de UD3, no como tarea adicional de UD2. Preparación para mañana en `03-machine-learning/99-profesor/00-CHECKLIST_ENTRADA_UD3.md`.

Después del piloto de Matplotlib, toca cerrar su tarea y empezar la visualización estadística y el EDA. En 2 horas **no caben** Seaborn, Plotly, EDA, preparación para ML y alternativas con profundidad. Esta sesión prioriza:

1. cerrar Matplotlib;
2. Seaborn como EDA estadístico;
3. Plotly como interacción puntual;
4. un EDA guiado con **Titanic**;
5. un **puente** a preparación para ML.

**Pandas avanzado** se usa como consulta y clínica de dudas; no se presupone una lectura previa que no se haya encargado. **Polars, DuckDB, cuDF y Altair** van a otra clase. Lo imprescindible hoy es practicar Seaborn, explorar un HTML y justificar las conclusiones del EDA. El pipeline de ML se retoma dentro de UD3, después de esa base.

## 2. Objetivos

Al terminar, el alumnado debería poder:

- elegir un gráfico de Seaborn para una pregunta de EDA;
- interpretar una distribución, una comparación por categorías y una relación;
- usar Plotly para una exploración interactiva y exportar un HTML;
- detectar nulos, outliers y patrones en Titanic;
- explicar qué habría que preparar antes de modelar (sin entrenar hoy).

## 3. Dataset y pregunta

**Dataset local:** `02-tratamiento-datos/05-recursos/datasets/titanic.csv` (891 filas, sin descargas).

**Pregunta conductora:** «¿Qué perfiles sobrevivieron más y qué datos habría que preparar antes de intentar predecir la supervivencia?».

No se usa Kaggle ni `sns.load_dataset`. Los notebooks `12_eda_guiado`, `13_houseprices_seaborn` y `14_titanic_seaborn` esperan las carpetas Kaggle `data/house_prices/` o `data/titanic/` y añaden modelado. Se conservan como referencia; no se ejecutan completos hoy.

El CSV tiene 891 registros de la partición de entrenamiento de Kaggle: es un subconjunto de los pasajeros, no el manifiesto completo. La tarifa `Fare` está expresada en libras esterlinas de la época. Las asociaciones observadas no permiten atribuir causas.

## 4. Material y reutilización

| Material | Uso | Acción |
|---|---|---|
| `03-practicas/02_matplotlib_hazlo_tu.ipynb` | Cerrar la tarea del piloto | Revisar entrega y registro; no reabrir la clase. |
| `05-recursos/datasets/titanic.csv` | Dataset único | Cargar en local. |
| `03-practicas/04_sesion_titanic.ipynb` | Cuaderno de la sesión | Ya creado: 19 celdas, checkpoints y sección de ML. |
| `03-practicas/entrega-titanic.md` | Entrega | ZIP y checklist de la sesión. |
| `99-profesor/practicas/04_sesion_titanic_SOLUCIONES.py` | Solución docente | Validada con 712/179 filas y 12 columnas. |
| `01-teoria/09-seaborn.md` | Referencia de Seaborn | Consulta, no lectura lineal. |
| `05-recursos/Seaborn_MegaChuleta.ipynb` | Chuleta | Proyectar solo lo necesario. |
| `02-ejemplos/14_titanic_seaborn.ipynb` | Referencia de gráficos | No ejecutar entero: usa Kaggle y sklearn. |
| `02-ejemplos/17_plotly_express_interactivo.ipynb` | Referencia de sintaxis Plotly | Adaptar a Titanic; no usar su dataset sintético. |
| `03-practicas/03_plotly_hazlo_tu.ipynb` | Práctica posterior | Se activa en otra clase. |
| `02-ejemplos/12_eda_guiado.ipynb` | Referencia de EDA | No ejecutar entero; pesa y depende de Kaggle. |
| `01-teoria/05-preparacion-datos-ml.md` | Puente a ML | Solo conceptos y checklist. |
| `02-ejemplos/04_pandas_avanzado_demo.ipynb` | Lectura previa | `groupby`, `pivot_table`, `merge`. |
| `02-ejemplos/05_pandas_avanzado_extendido.ipynb` | Consulta | Ventanas, estilos y casos. |
| `03-practicas/ejercicios_seleccionados/` | Clínica posterior | Tres ejercicios, no todos. |

## 5. Alternativa reducida de 2 h (martes/miércoles)

| Min | Tramo | Qué ocurre |
|---:|---|---|
| 0–10 | Matplotlib, entorno y pregunta | Recordar entrega existente; cargar el CSV. No resolver otra práctica ni repetir fundamentos. |
| 10–28 | Demo Seaborn | Tres llamadas y la diferencia recuento/media/tasa. |
| 28–60 | Práctica Seaborn | Apartado 1 del cuaderno; interpretar y consultar el EDA. |
| 60–70 | Descanso | — |
| 70–82 | Demo Plotly | Un gráfico, color categórico y exportación HTML. |
| 82–108 | Práctica Plotly | Apartado 2; abrir HTML y registrar interacciones. |
| 108–115 | EDA en parejas | Tabla de tasas, conclusiones y limitaciones del apartado 3. |
| 115–120 | Ticket y entrega | Registrar lo completado y el siguiente punto. ML se reserva para después. |

Dos explicaciones principales de 18 y 12 minutos. EDA se trabaja durante las prácticas y en la puesta en común, no como otra conferencia.

## 5b. Versión de 3 horas (lunes)

**Este es el horario que se sigue el lunes**, en lugar del §5. Dos explicaciones principales (18 y 15 min) y un encuadre opcional de ML de 7 min; el resto es trabajo del alumnado, apoyo y descanso.

| Min | Tramo | Qué ocurre |
|---:|---|---|
| 0–10 | Matplotlib, entorno y pregunta | Verificar la tarea existente y los archivos; abrir el cuaderno. |
| 10–28 | Demo Seaborn | Con Penguins local; transferir después las técnicas a Titanic. |
| 28–65 | Práctica Seaborn | Tres gráficos, una interpretación por gráfico y primeras comprobaciones EDA. |
| 65–75 | Descanso | — |
| 75–90 | EDA en parejas y puesta en común | Apartado 3: tabla, nulos y conclusiones. Dos parejas explican sus hallazgos. |
| 90–105 | Demo Plotly | Una dispersión con Penguins y exportación; no resolver el ejercicio Titanic. |
| 105–130 | Práctica Plotly | Titanic, HTML y registro real de hover/leyenda/zoom. |
| 130–140 | Descanso | — |
| 140–147 | Apertura UD3, si hay base | Abrir 05a/CRISP-DM y enlazar el problema con lo ya visto en los datos. |
| 147–170 | Continuación o transición | Priorizar pendientes de gráficos/EDA/HTML; si se termina, introducir X/y y el orden anti-fuga desde la guía 05 de UD3. El recorrido sklearn se prepara para mañana. |
| 170–175 | Clínica pandas | Una duda de `groupby`/`pivot_table`; `merge` como reto. |
| 175–180 | Ticket y entrega | Guardar, entregar y registrar el último apartado realmente trabajado. |

**Prioridad:** apartados 0–3 del cuaderno. El apartado 4 queda como referencia reutilizable para el inicio de UD3, no se activa como tarea de UD2. Sus resultados de referencia ya validados son 712 filas de train, 179 de test, 12 columnas y ausencia de NaN en ambas matrices. No entrenar modelos ni explicar hoy cada API de scikit-learn desde cero.

**Puntos de control:** hacia el minuto 60, gráficos y frases; minuto 90, tabla y conclusiones; minuto 128, HTML abierto e interacción registrada. Si el grupo no llega, se continúa desde su punto real: no se sustituye práctica pendiente por una demo para poder tachar contenidos.

## 6. Demo de Seaborn (18 min)

Cargar **Penguins**, con datos distintos de los del ejercicio Titanic, desde la raíz de `02-tratamiento-datos/`. Se reutiliza como apoyo `02-ejemplos/11a-penguins-seaborn.ipynb`; no se modifica ni se recorre entero.

```python
from pathlib import Path
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

demo = pd.read_csv(Path("05-recursos/datasets/penguins.csv"))
sns.set_theme(style="whitegrid", palette="muted")
demo.head()
```

**Tres gráficos, una pregunta cada uno:** usar un Axes nuevo en cada llamada y añadir títulos/unidades. Leer la pregunta → elegir representación → ejecutar → interpretar → señalar una limitación.

1. **Cuántos por especie y sexo** — `sns.countplot(data=demo, x="species", hue="sex")`.
2. **Masa media por especie y sexo** — `sns.barplot(data=demo, x="species", y="body_mass_g", hue="sex", errorbar=None)`.
3. **Distribución de longitud de aleta por especie** — `sns.boxplot(data=demo, x="species", y="flipper_length_mm")`.

**Qué decir en cada uno:**

- `countplot` cuenta; `barplot` agrega (media por defecto). Con un objetivo 0/1 como `Survived`, esa media es una proporción: es lo que transferirán a Titanic.
- `errorbar=None` desactiva explícitamente el intervalo de confianza para centrarse hoy en la altura; no confundir intervalo con valores mínimo/máximo.
- Las filas con datos ausentes no entran en todas las representaciones; mirar qué variable falta.
- En la caja, los puntos fuera de bigotes son candidatos a revisar, no errores demostrados.
- Histogramas y correlaciones quedan en las chuletas. Si se abre un heatmap, no incluir identificadores como `PassengerId` ni tratar `Pclass` como medida continua sin justificarlo.

## 7. Práctica de Seaborn (37 min el lunes)

En parejas, tres gráficos y una frase por gráfico:

1. Recuento por `Survived_label` y `Sex`.
2. Tasa media de `Survived` por `Pclass` y `Sex`, con `errorbar=None`.
3. Distribución de `Fare` por `Pclass`, con boxplot.

Mantener `hue_order=["female", "male"]` en recuento y tasas: con el orden inferido automáticamente los colores pueden intercambiarse entre gráficos y confundir la comparación.

**Comprobación hacia el minuto 60 (lunes):**

- [ ] Cada gráfico tiene título y unidades.
- [ ] La interpretación distingue recuento de tasa.
- [ ] Hay una limitación explícita (nulos, muestra, categorías).

## 8. Demo de Plotly (15 min el lunes)

Reutilizar Penguins para modelar la interacción, sin resolver el ejercicio Titanic:

```python
import plotly.express as px

fig = px.scatter(
    demo, x="flipper_length_mm", y="body_mass_g", color="species",
    hover_data=["island", "sex"], opacity=0.7,
    title="Aleta y masa por especie",
)
fig.show()
```

Después, exportar:

- `fig.write_html("demo_penguins.html", include_plotlyjs=True, full_html=True)`.
- Abrir el archivo, hacer hover, ocultar una especie en la leyenda, ampliar y restaurar. No añadir hoy un catálogo de facetas y animaciones.

**Mensaje:** Plotly aporta hover, zoom y facetas; no sustituye a Seaborn para un informe estático. El HTML autónomo pesa más porque incluye la librería.

## 9. Práctica de Plotly (25 min el lunes)

Cada pareja:

1. estudia edad y tarifa de Titanic;
2. crea **una** dispersión con color `Survived_label` (texto: dos categorías), no una escala continua para 0/1;
3. exporta el HTML;
4. lo abre en el navegador y prueba hover, leyenda y zoom.

**Comprobación hacia el minuto 128 (lunes):** HTML autónomo abierto y registro de hover/leyenda/zoom. En este CSV faltan 177 edades: la dispersión Age–Fare tiene 714 puntos con ambos valores. No rellenar edades solo para aumentar el número de puntos ni presentar la gráfica como si incluyera las 891 filas.

## 10. EDA en parejas y puesta en común (15 min el lunes)

Preguntas y salidas esperadas:

```python
titanic.shape
titanic.isna().sum().sort_values(ascending=False)
titanic["Survived"].mean()
titanic.groupby(["Sex", "Pclass"])["Survived"].mean()
```

El alumnado escribe primero y dos parejas contrastan en voz alta. Referencias para el profesor, no respuestas que dictar:

1. La supervivencia observada se asocia con sexo y clase; no demuestra causalidad.
2. `Age`: 177 ausentes; `Cabin`: 687; `Embarked`: 2. Tarifa con valores extremos que hay que contextualizar.
3. Son 891 pasajeros del subconjunto disponible; generalizar al barco completo o a otras poblaciones exige más información. No afirmar un sesgo concreto sin evidencia.

**Pivot table para conectar con pandas avanzado:**

```python
titanic.pivot_table(index="Pclass", columns="Sex", values="Survived", aggfunc="mean")
```

Esto es la excusa para recordar `groupby`/`pivot_table` sin dar otra clase de pandas.

## 11. Puente a preparación para ML (7 min + práctica, solo si cabe)

No se entrena un modelo hoy. Se plantea qué haría falta:

- **Train/test** y por qué no se mira el test.
- **Fuga de información**: imputar o escalar antes de separar.
- **Nulos**: `Age`, `Cabin`, `Embarked`.
- **Categóricas**: `Sex`, `Embarked`, `Pclass`.
- **Escalado**: `Age`, `Fare`.
- La métrica y el modelo se decidirán en UD3; no añadir hoy otra explicación de evaluación.

**Checklist de salida:**

- [ ] ¿Qué columnas se eliminarían y por qué?
- [ ] ¿Qué se imputa y con qué criterio?
- [ ] ¿Qué se codifica y qué se escala?
- [ ] ¿Dónde se separa train/test?
- [ ] ¿Qué información no debería llegar al entrenamiento?

El apartado 4 del cuaderno conserva una plantilla que se encajará en UD3. Hoy basta enlazar conceptualmente desde la guía 05 de esa unidad: separar → aprender transformaciones con train → aplicar las mismas a ambos conjuntos. Se excluyen tanto `Survived` como su copia `Survived_label` de X. `Pclass` es categórica aunque se guarde como entero.

El EDA anterior utiliza todo el CSV como ejercicio descriptivo. El split posterior sirve para practicar la mecánica; **no** se presentaría como evaluación independiente de decisiones que ya se tomaron mirando todo el conjunto. Al modelar en UD3, reservar el conjunto de evaluación antes de explorar/seleccionar variables y aprender cualquier imputación/escalado solo con train.

## 12. Entregables y orden

1. Cierre de Matplotlib: ZIP del piloto, si aún no se ha entregado.
2. `04_sesion_titanic.ipynb` con los tres gráficos de Seaborn y sus frases.
3. `titanic_interactivo.html` abierto y comprobado.
4. Tres conclusiones del EDA y una limitación.
5. Sección 4: registrar «se retoma en UD3», sin exigir pipeline ni entrenamiento en esta entrega de seguimiento de UD2.
6. Ticket y registro.

**ZIP:** `apellido_nombre_titanic.zip` con el cuaderno y el HTML. Estructura y checklist en [entrega-titanic.md](../03-practicas/entrega-titanic.md).

**Valoración:** binaria (hecho/no hecho) y checklist de 5 puntos. No se corrige gráfico a gráfico; se eligen dos ejemplos en la puesta en común.

## 13. Contingencias

- **Sin red:** todo funciona con `titanic.csv` local; no usar `sns.load_dataset` ni Kaggle.
- **Plotly falla:** comprobar versión (`plotly>=6`) y kernel; si no, continuar con Seaborn y dejar el HTML para casa.
- **Falta tiempo:** continuar el bloque base y dejar ML para otra sesión; no recortar la ejecución del alumnado para acumular demos.
- **Grupo rápido:** añadir `pairplot` o una tabla de tasas por `Embarked`.
- **Grupo lento:** gráficos en curso y registro concreto de incidencias; completar el EDA en pareja con apoyo. La proyección no sustituye a ejecutarlo.

## 14. Continuidad

- **Sesión siguiente (2 h):** partir del último apartado real; terminar gráficos/EDA/ML si procede. Solo después, clínica de pandas y alternativas. cuDF y Altair quedan como demo opcional o autoestudio.
- **UD3:** modelado con scikit-learn; la preparación de datos se retoma allí con el pipeline ya iniciado.
- **Autoestudio:** `04/05` de pandas avanzado, `13_houseprices_seaborn`, `15/16` Altair, `24–27` Polars, `20–22` cuDF.

## 15. Antes de clase

- [x] Entorno `ud2` creado en `pixi.toml`/`pixi.lock`: Python 3.12.16, Matplotlib 3.11.2, Seaborn 0.13.2, Plotly 6.9.0, scikit-learn 1.9.1, PyArrow 21.0.0.
- [x] Comprobado que `05-recursos/datasets/titanic.csv` carga y tiene 891 filas.
- [x] Cuaderno `03-practicas/04_sesion_titanic.ipynb` creado: 19 celdas, checkpoints y sección de ML.
- [x] Solución `99-profesor/practicas/04_sesion_titanic_SOLUCIONES.py` validada: 712/179 filas, 12 columnas y cero NaN.
- [ ] Revisar la tarea existente de Matplotlib y recordar su entrega; no crear otra si ya está activa.
- [ ] Recursos Moodle para trabajar: `04_sesion_titanic.ipynb`, `entrega-titanic.md` (archivo o página) y **`05-recursos/datasets/titanic.csv`**. Quien descargue solo el cuaderno debe poner el CSV a su lado. Si se distribuye el repositorio completo, se conserva su estructura.
- `titanic.csv` ya está publicado en el repositorio del alumnado (`origin/main`, `ef0f9163`); quien actualice el repositorio obtiene el archivo. Quien descargue solo el notebook por Moodle necesita descargar también el CSV. `penguins.csv` está versionado solo en el repositorio docente para las demos. El CSV no se incluye en el ZIP de respuestas del estudiante.
- [ ] Consulta: `09-seaborn.md` y, si interesa, MegaChuleta; `11a-penguins-seaborn.ipynb` y `penguins.csv` para la demostración del profesor. No subir soluciones privadas.
- [ ] Preparar/verificar tarea «Sesión Titanic» con un ZIP, sin nota numérica, completitud/registro hecho-no hecho y posibilidad de continuar. Debe admitir el HTML de varios MB dentro del ZIP. No publicar desde esta revisión ni tocar notas.
- [ ] Preparar la pregunta conductora y el cronómetro.
- No proyectar `14_titanic_seaborn` entero: usa Kaggle y sklearn.
