# Ruta de trabajo con datos: del EDA a la evaluación

Esta guía es una lista de pasos para aplicar a tus propios datos lo visto en
UD3. Cada paso indica qué hacer, qué no hacer, y qué material del repositorio
lo acompaña. Usa los enlaces relativos para saltar rápido a la referencia.

> **Regla de oro:** todo lo que aprende parámetros (`fit`) se ajusta solo con
> el conjunto de entrenamiento. Luego se aplica (`transform` o `predict`) a
> entrenamiento, validación y test. Romper este orden es la causa más común
> de métricas optimistas irreales.

## 0. Antes de empezar: pareja exacta entre notebook y guía

| Paso | Guía teórica | Cuaderno práctico | Estado |
|---|---|---|---|
| Preparación básica (split, imputación, codificación, escalado) | [`05-preparacion-datos-ml.md`](05-preparacion-datos-ml.md) | [`02-bloque2-scikitlearn-modelos-basicos.ipynb`](../02-ejemplos/02-bloque2-scikitlearn-modelos-basicos.ipynb) | Disponible |
| Medidas de error | [`05c-medidas-de-error.md`](05c-medidas-de-error.md) | Mismo cuaderno 02, secciones de métricas | Disponible |
| Ingeniería de características | [`05d-ingenieria-de-caracteristicas.md`](05d-ingenieria-de-caracteristicas.md) | [`09-ingenieria-caracteristicas-vuelos.ipynb`](../02-ejemplos/09-ingenieria-caracteristicas-vuelos.ipynb) | Ya visto en clase |
| Selección de variables | [`05e-seleccion-de-variables.md`](05e-seleccion-de-variables.md) | [`10-seleccion-variables-ames.ipynb`](../02-ejemplos/10-seleccion-variables-ames.ipynb) | Ya visto en clase |
| Codificación y escalado | [Ingeniería de características, §4–5](05d-ingenieria-de-caracteristicas.md) y esta guía, §6 | [`11-codificacion-y-escalado.ipynb`](../02-ejemplos/11-codificacion-y-escalado.ipynb) | Disponible |
| Clases desbalanceadas | **Esta guía, §8** | [`12-clases-desbalanceadas.ipynb`](../02-ejemplos/12-clases-desbalanceadas.ipynb) | Disponible |
| Fuga de datos | [`05d-ingenieria-de-caracteristicas.md`](05d-ingenieria-de-caracteristicas.md), §7 | [`13-fuga-de-datos-vuelos.ipynb`](../02-ejemplos/13-fuga-de-datos-vuelos.ipynb) | Demo ya hecha |

**Para empezar sin buscar datos:** usa el [minicuaderno de EDA de UD2](../../02-tratamiento-datos/02-ejemplos/18_mini_eda_matplotlib_plotly.ipynb), que genera datos sintéticos si no encuentra su CSV. El cuaderno [`01-bloque1-pandas-eda-visualizacion.ipynb`](../02-ejemplos/01-bloque1-pandas-eda-visualizacion.ipynb) espera un `weather.csv` que no está en el repositorio; úsalo solo como referencia o adapta la carga a tus datos.

## 1. EDA y visualización

**Qué hacer:**
- Cargar los datos y revisar tipos, nulos, rangos y distribuciones.
- Hacer gráficos descriptivos: histogramas, boxplots, dispersión, series temporales si aplica.
- Anotar sospechas: valores imposibles, duplicados, columnas constantes, sesgos de muestreo.

**Qué no hacer:**
- No decidir transformaciones mirando el test. El EDA global es descriptivo, no predictivo.
- No imputar ni escalar todavía.

**Material:**
- [Pasos de EDA](../../02-tratamiento-datos/01-teoria/04-eda-pasos.md) y [minicuaderno de EDA](../../02-tratamiento-datos/02-ejemplos/18_mini_eda_matplotlib_plotly.ipynb), ambos de UD2.
- Para visualización con vuelos: cuaderno 09, sección de exploración inicial.

## 2. Limpieza estructural

**Qué hacer:**
- Corregir tipos de datos (`datetime`, `category`, numéricos).
- Eliminar o corregir valores imposibles (negativos donde no procede, fechas futuras).
- Tratar duplicados reales: decidir si son errores de carga o registros legítimos.
- Documentar qué campos no tienen utilidad por definición. Si descartas columnas porque su variación observada es baja, decide con entrenamiento.

**Qué no hacer:**
- No imputar nulos con la media global todavía (se hace después del split).
- No codificar ni escalar.
- No eliminar columnas "por si acaso" sin anotar el motivo.

**Diferencia clave:**

| Limpieza estructural | Preprocesado de modelado |
|---|---|
| Corrige errores del dataset. | Transforma valores válidos para el algoritmo. |
| No aprende parámetros. | Sí aprende parámetros (media, categorías, escalas). |
| Puede aplicarse a todo el dataset con criterio documentado. | Se ajusta solo con entrenamiento. |

**Material:** [pasos de EDA y calidad de datos](../../02-tratamiento-datos/01-teoria/04-eda-pasos.md) y [cuaderno 08](../02-ejemplos/08-construir-dataset-vuelos-meteo.ipynb), donde se revisan claves y tipos antes de unir.

## 3. Unión de varias fuentes (si aplica)

**Qué hacer:**
- Identificar la clave de unión y comprobar duplicados.
- Revisar el tipo de relación (uno a uno, uno a muchos, muchos a uno o muchos a muchos) y comprobarlo con `validate` cuando proceda.
- Documentar las filas antes y después de la unión y las que quedaron sin correspondencia.

**Qué no hacer:**
- No unir fuentes que contengan información del futuro respecto al objetivo.
- No usar el resultado de la unión para decidir imputaciones globales antes del split.

**Material:**
- Cuaderno [`08-construir-dataset-vuelos-meteo.ipynb`](../02-ejemplos/08-construir-dataset-vuelos-meteo.ipynb).
- [Guía de creación de datasets propios](06-guia-creacion-datasets-propios.md).
- Datos en `03-machine-learning/02-ejemplos/datos-vuelos-meteo/`.

## 4. Definir objetivo y separar particiones

**Qué hacer:**
- Elegir la columna objetivo `y` y las predictoras `X`.
- Separar `train`/`test` (y, si es necesario, `validation`) antes de ajustar cualquier transformación.
- En clasificación con filas independientes, considerar `stratify=y`. Si hay grupos repetidos o estructura temporal, respetar primero esa estructura.
- Si hay temporalidad, respetar el orden cronológico (`TimeSeriesSplit` o corte por fecha).

**Qué no hacer:**
- No calcular estadísticas de todo el dataset para imputar antes del split.
- No mirar distribuciones del test para decidir transformaciones.
- No dejar una copia del objetivo dentro de `X`.

**Material:**
- [`05-preparacion-datos-ml.md`](05-preparacion-datos-ml.md) y [cuadernos 02](../02-ejemplos/02-bloque2-scikitlearn-modelos-basicos.ipynb) y [13](../02-ejemplos/13-fuga-de-datos-vuelos.ipynb).

## 5. Ingeniería de características

**Qué hacer:**
- Crear variables nuevas a partir de las existentes: fechas descompuestas, ratios, agregados por grupo.
- Asegurarse de que cada variable nueva es calculable en producción (no usa información del futuro).
- Calcular agregados por grupo **solo con el conjunto de entrenamiento** y mapearlos al test con un valor por defecto.

**Qué no hacer:**
- No incluir variables que solo se conocen después de que ocurra el desenlace.
- No calcular medias globales usando el test.

**Material:**
- [`05d-ingenieria-de-caracteristicas.md`](05d-ingenieria-de-caracteristicas.md).
- Cuaderno 09, secciones de fechas cíclicas, ratios y agrupaciones.

## 6. Codificación y escalado

**Qué hacer:**
- Separar columnas numéricas y categóricas.
- Elegir codificación según el tipo de variable:
  - **One-hot:** categóricas sin orden.
  - **Ordinal:** categóricas con orden explícito.
  - **Frecuencia o target encoding:** alta cardinalidad; siempre dentro del entrenamiento de cada pliegue.
- Elegir escalador según los modelos que se vayan a probar:
  - `StandardScaler` para modelos lineales y distancias.
  - `RobustScaler` si hay valores atípicos.
  - No escalar si el modelo solo usa árboles, aunque incluirlo no daña.
- Usar `handle_unknown="ignore"` en one-hot y un valor reservado en ordinal.

**Qué no hacer:**
- No aplicar `fit_transform` al test.
- No usar `LabelEncoder` para predictoras.
- No codificar ordinalmente una variable sin orden.

**Material:**
- Cuaderno 11 completo.
- [Ingeniería de características, §4–5](05d-ingenieria-de-caracteristicas.md).

## 7. Selección de variables

**Qué hacer:**
- Probar filtros (`SelectKBest`, `VarianceThreshold`) y métodos embebidos (Lasso, importancia de bosques).
- Incluir la selección dentro del `Pipeline` para que se ajuste solo con entrenamiento.
- Comparar con usar todas las variables.

**Qué no hacer:**
- No seleccionar mirando todo el dataset.
- No usar PCA para "elegir variables importantes": PCA crea componentes nuevas, no conserva las originales.

**Material:**
- [`05e-seleccion-de-variables.md`](05e-seleccion-de-variables.md).
- Cuaderno 10.

## 8. Desbalanceo de clases

**Qué hacer:**
- Medir primero sin intervenir: proporción de clases, `DummyClassifier` como referencia.
- Probar una intervención cada vez:
  - `class_weight="balanced"`.
  - Submuestreo aleatorio del entrenamiento.
  - Sobremuestreo aleatorio del entrenamiento.
  - Ajuste del umbral con validación.
- Comparar con las mismas particiones y las mismas métricas.

**Qué no hacer:**
- No remuestrear la validación ni el test.
- No combinar pesos y remuestreo sin entender cómo se amplifica la minoritaria.
- No usar SMOTE como solución automática, especialmente con identificadores o códigos postales.

**Material:**
- Cuaderno 12 completo.
- [Ingeniería de características, §6](05d-ingenieria-de-caracteristicas.md) y [medidas de error](05c-medidas-de-error.md).

## 9. Evaluación y referencia

**Qué hacer:**
- Elegir métricas según el coste de los errores.
- Comparar siempre con una referencia trivial (dummy, mayoritaria o media).
- Reportar media y desviación de validación cruzada, no una sola cifra.
- Evaluar una sola vez en test, sin volver a cambiar el modelo.

**Qué no hacer:**
- No optimizar el modelo mirando el test.
- No informar solo exactitud si las clases están desbalanceadas.

**Material:**
- [`05c-medidas-de-error.md`](05c-medidas-de-error.md).

## 10. Checklist final antes de entrenar

- [ ] `train_test_split` ocurre antes de cualquier `fit` o `fit_transform`.
- [ ] La imputación, codificación, escalado y selección están dentro de un `Pipeline`.
- [ ] El test solo recibe `transform` o `predict`.
- [ ] No hay columnas que usen información del futuro.
- [ ] La validación y el test conservan la proporción real de clases (sin remuestreo).
- [ ] He comparado con una referencia trivial.
- [ ] He guardado el pipeline completo, no solo el modelo.

## 11. Dónde encaja esta ruta en el curso

- Esta guía acompaña a los cuadernos 11 y 12 de UD3.
- Para crear un dataset desde cero, consulta [`06-guia-creacion-datasets-propios.md`](06-guia-creacion-datasets-propios.md).
- Para el laboratorio de películas, consulta [`08-guia-dataset-peliculas-que-hacer.md`](08-guia-dataset-peliculas-que-hacer.md).
- Para desplegar el modelo entrenado, consulta [`09-despliegue-streamlit-fastapi.md`](09-despliegue-streamlit-fastapi.md).
