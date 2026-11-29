# Selección de variables: elegir sin perder

Esta guía acompaña al cuaderno `10-seleccion-variables-ames.ipynb`. En modelos predictivos, elegir qué columnas usamos no es un detalle de limpieza: influye en el sobreajuste, el coste computacional y la interpretabilidad. Con 80 variables y 1 460 filas como en el dataset de Ames, el problema es real, no teórico.

Si no has visto la preparación básica de datos para ML, empieza en [`05-preparacion-datos-ml.md`](05-preparacion-datos-ml.md). Sobre cómo medir el error, consulta [`05c-medidas-de-error.md`](05c-medidas-de-error.md). Este documento trata solo de **elegir variables**.

## 1. Por qué no se usan todas las columnas

La tentación es darle al modelo todo lo que tenemos, por si acaso. Estos son los riesgos:

- **Ruido**: variables sin relación real con el objetivo empeoran la estimación.
- **Colinealidad**: dos columnas muy correlacionadas reparten su influencia de forma arbitraria y aumentan la varianza del modelo.
- **Sobreajuste (*overfitting*)**: cuantas más variables para las mismas filas, más fácil es memorizar ruido en lugar de aprender patrones.
- **Coste computacional**: entrenar y predecir con 1 000 variables es más lento que con 20; en producción, puede ser inviable.
- **Interpretabilidad**: un modelo con 80 coeficientes no se explica en una reunión; con 10, sí.

La pregunta no es «¿qué columnas elimino?», sino «¿cuáles añaden información genuina para predecir?».

## 2. Filtros: mirar cada variable por separado

Los métodos de filtro evalúan cada predictor de forma independiente, sin considerar el modelo final. Son rápidos e ideales para un primer descarte.

### 2.1. Varianza casi nula (`VarianceThreshold`)

Variables con valores idénticos o casi idénticos no aportan información. Cuidado: si no están escaladas, una columna con valores grandes puede tener varianza alta aunque sea constante en proporción.

```python
from sklearn.feature_selection import VarianceThreshold
selector = VarianceThreshold(threshold=0.01)
X_selected = selector.fit_transform(X_scaled)
```

### 2.2. Correlación entre predictoras

Dos variables numéricas muy correlacionadas dicen lo mismo; se puede eliminar una. No confundas con la correlación con el objetivo (eso ya lo miran otros filtros). La correlación alta entre predictoras es un problema de **multicolinealidad**.

```python
corr_matrix = X.corr().abs()
upper = corr_matrix.where(np.triu(np.ones(corr_matrix.shape), k=1).astype(bool))
to_drop = [column for column in upper.columns if any(upper[column] > 0.9)]
```

### 2.3. Filtros estadísticos (`chi2`, `f_regression`, `mutual_info`)

`SelectKBest` aplica una función de puntuación y retiene las *k* mejores. Cada métrica supone una relación distinta con el objetivo:

- **`chi2`**: solo para variables no negativas (frecuencias o conteos). Mide dependencia entre dos variables categóricas.
- **`f_regression`**: puntúa la asociación lineal de cada columna con un objetivo numérico mediante un estadístico F. Véase el ejemplo siguiente.
- **`mutual_info_regression` / `mutual_info_classif`**: captura relaciones no lineales, sin asumir linealidad. Más lento, pero más general.

```python
from sklearn.feature_selection import SelectKBest, f_regression
selector = SelectKBest(f_regression, k=20)
X_selected = selector.fit_transform(X_train, y_train)
```

**Ventaja**: muy rápidos, independientes del modelo.

**Límite**: miran cada variable por separado; pueden perder combinaciones que sí son útiles juntas.

### 2.4. ¿Por qué quedan unas columnas y otras no? Un filtro lineal paso a paso

Imagina que queremos predecir el precio de una vivienda:

1. **Puntúa cada columna por separado.** Se calcula la correlación de Pearson
   con el precio. Su signo indica la dirección; su magnitud indica cuánto se
   aproxima la relación a una recta.
2. **Convierte esa correlación en una puntuación F.** Para una columna no
   constante, con `n > 2` y sin correlación perfecta, `F = (n − 2) × r² / (1 − r²)`,
   donde `n` es el número de filas de entrenamiento y `r` la correlación.
   Con las mismas filas, ordenar por F equivale a ordenar por `|r|`: una
   correlación fuerte negativa puntúa igual que una positiva de igual magnitud.
3. **Ordena y corta.** `SelectKBest` conserva las `k` columnas con mayor
   puntuación. Si fijamos `k=2`, no está haciendo una prueba de significación
   ni buscando automáticamente el mejor número de columnas.

| Columna (correlaciones ilustrativas) | Correlación con el precio | F con 22 filas | ¿Se queda con `k=2`? |
|---|---:|---:|---|
| Superficie habitable | +0,80 | 35,56 | Sí |
| Antigüedad | −0,60 | 11,25 | Sí |
| Número de habitaciones | +0,10 | 0,20 | No |

**No es una sentencia sobre la utilidad real.** Habitaciones podría ser útil
en combinación con superficie. Si el precio dependiera de `(distancia − 10)²`,
con distancias repartidas simétricamente alrededor de 10, la correlación lineal
podría ser cero aun cuando la distancia determine el precio. Y dos columnas
casi duplicadas pueden quedar arriba a la vez: el filtro no compara predictoras
entre sí. Comprueba si seleccionar mejora el MAE en validación respecto a usar
todas las columnas. Repite el cálculo del ranking dentro de cada pliegue de
entrenamiento, nunca sobre el test.

## 3. Métodos embebidos (*embedded*): el modelo elige

El algoritmo de aprendizaje lleva incorporado un mecanismo de selección. Dos ejemplos clásicos:

### 3.1. Regularización L1 (Lasso)

**¿Qué es regularizar?** Al ajustar un modelo, no buscamos solo que se
equivoque poco en entrenamiento. También podemos penalizar soluciones que
dependen de coeficientes muy grandes, para reducir el riesgo de sobreajuste.
La regla de ajuste pasa de minimizar solo el error a minimizar
`error de entrenamiento + alpha × penalización`. Con `alpha=0` desaparece la
penalización; si `alpha` es demasiado alto, el modelo puede perder señales
útiles y subajustar. Por eso se comprueba su efecto en validación.

**¿Por qué Lasso puede seleccionar?** Lasso usa la suma de los valores
absolutos de los coeficientes (L1). Puede dejar algunos exactamente a cero:
esas columnas no contribuyen al modelo ajustado. Ridge penaliza la suma de
cuadrados (L2) y suele reducir los coeficientes sin anularlos. Regularizar,
por tanto, no significa necesariamente seleccionar.

Por ejemplo, si ya tenemos la superficie habitable, el número de habitaciones
puede añadir poca señal. Lasso podría anular su coeficiente, pero con
predictoras muy correlacionadas la elección puede cambiar entre pliegues:
un cero no demuestra que la variable sea inútil. Como se penalizan
coeficientes, importan las unidades; en variables numéricas suele convenir
escalar dentro del pipeline, sin ajustar el escalado en validación ni test.

```python
from sklearn.linear_model import LassoCV
modelo = LassoCV(cv=5).fit(X_train, y_train)
# Variables con coeficiente no nulo
variables_seleccionadas = X.columns[modelo.coef_ != 0]
```

### 3.2. Importancia de bosques

Los árboles y bosques calculan una medida de importancia (reducción de impureza o permutación). `SelectFromModel` retiene las variables cuya importancia supera un umbral.

```python
from sklearn.ensemble import RandomForestRegressor
from sklearn.feature_selection import SelectFromModel
selector = SelectFromModel(
    RandomForestRegressor(n_estimators=100, random_state=42),
    threshold="median"
)
X_selected = selector.fit_transform(X_train, y_train)
```

**Aviso crítico**: las importancias con variables correlacionadas **reparten el peso de forma engañosa**. Si `GarageArea` y `GarageCars` miden lo mismo, el bosque puede dar importancia a una e ignorar la otra, aunque ambas sean relevantes. Además, las variables categóricas de muchos niveles suelen recibir importancia artificialmente alta en árboles.

**Ventaja**: seleccionan considerando interacciones entre variables.

**Inconveniente**: dependen del modelo y pueden ser inestables con datos pequeños.

## 4. Wrappers: buscar la mejor combinación

Los *wrappers* evaluan subconjuntos de variables entrenando el modelo completo cada vez. La búsqueda exhaustiva es imposible (con *p* variables hay *2^p* subconjuntos), así que se usan estrategias heurísticas.

### 4.1. Eliminación recursiva (RFE)

`RFE` (*Recursive Feature Elimination*) empieza con todas las variables, entrena el modelo, elimina las menos importantes y repite hasta quedarse con el número deseado.

```python
from sklearn.feature_selection import RFE
from sklearn.linear_model import LinearRegression
selector = RFE(estimator=LinearRegression(), n_features_to_select=15, step=1)
selector.fit(X_train, y_train)
```

### 4.2. Eliminación recursiva con validación cruzada (RFECV)

`RFECV` automatiza la elección del número óptimo de variables mediante validación cruzada. Es más fiable, pero **muy costoso**: entrena el modelo decenas o cientos de veces.

```python
from sklearn.feature_selection import RFECV
selector = RFECV(
    estimator=LinearRegression(),
    cv=5,
    scoring="neg_mean_absolute_error",
    min_features_to_select=5
)
selector.fit(X_train, y_train)
print("Número óptimo:", selector.n_features_)
```

**Ventaja**: encuentran combinaciones que los filtros individuales pasan por alto.

**Coste**: tiempo de ejecución elevado, especialmente con modelos complejos.

## 5. Reducción de dimensionalidad: PCA y t‑SNE

**Atención**: esto no es selección de variables, es **transformación**. PCA crea nuevas componentes (combinaciones lineales de las originales) que explican la máxima varianza. Las componentes no son interpretables como «la variable *GarageArea*»; son mezclas.

```python
from sklearn.decomposition import PCA
pca = PCA(n_components=0.95)  # Mantener el 95 % de varianza
X_pca = pca.fit_transform(X_scaled)
```

**Hay que estandarizar antes de PCA**; de lo contrario, las variables con mayor escala dominan las componentes.

**Usos principales**:

- Comprimir datos para visualización (2‑3 componentes).
- Eliminar colinealidad (las componentes son ortogonales).
- Reducir ruido cuando hay muchas variables correlacionadas.

**No sirve para** «elegir las variables importantes»; la componente 1 no corresponde a una columna concreta. Si necesitas saber qué columnas originales influyen, usa selección, no PCA.

**Diferencia clara**:

- **Seleccionar** → mantener columnas originales, interpretables.
- **Transformar** → crear nuevas columnas, no interpretables directamente.

## 6. Cómo se mide: dentro de un `Pipeline`, siempre sobre entrenamiento

La selección de variables es una decisión que aprende de los datos; por tanto, **debe incluirse dentro del `Pipeline`** y ajustarse solo con el entrenamiento. Si se selecciona mirando todo el conjunto, hay fuga de datos y la métrica en test será optimista.

### 6.1. Validación cruzada sobre entrenamiento

Para comparar métodos, se usa validación cruzada sobre el conjunto de entrenamiento, **con la selección dentro de cada pliegue**. Así se evita que la selección vea datos del pliegue de validación.

```python
from sklearn.pipeline import Pipeline
from sklearn.model_selection import cross_val_score

pipeline = Pipeline([
    ("preprocesado", preprocesador),
    ("seleccion", SelectKBest(f_regression, k=20)),
    ("modelo", LinearRegression())
])

scores = cross_val_score(pipeline, X_train, y_train,
                         cv=5, scoring="neg_mean_absolute_error")
print(f"MAE medio: {-scores.mean():.1f} ± {scores.std():.1f}")
```

### 6.2. Estabilidad de la selección

Un buen método no solo da buen error, sino que selecciona variables similares en distintos pliegues. Si en cada partición elige un conjunto distinto, la selección es inestable y probablemente poco fiable.

Para verificarlo, se puede ejecutar `RFECV` con `cv` repetido (*RepeatedKFold*) y contar cuántas veces se selecciona cada variable.

## 7. Código mínimo

```python
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.feature_selection import (SelectKBest, f_regression,
                                       SelectFromModel, RFECV)
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LassoCV
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# Cargar datos
df = pd.read_csv("train.csv")
X = df.drop(columns=["SalePrice", "Id"])
y = df["SalePrice"]

# Separar antes de cualquier transformación
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Preprocesado: imputación y codificación
numeric_features = X_train.select_dtypes(include=np.number).columns
categorical_features = X_train.select_dtypes(exclude=np.number).columns

numeric_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False))
])

preprocessor = ColumnTransformer([
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])

# Pipeline con selección
pipe = Pipeline([
    ("pre", preprocessor),
    ("select", SelectKBest(f_regression, k=30)),
    ("model", LassoCV(cv=5, random_state=42))
])

pipe.fit(X_train, y_train)
print("MAE en validación cruzada (train):",
      -pipe.score(X_train, y_train))  # score devuelve R², aquí negativo MAE

# Evaluar una vez en test
from sklearn.metrics import mean_absolute_error
y_pred = pipe.predict(X_test)
print("MAE en test:", mean_absolute_error(y_test, y_pred))
```

## 8. Errores frecuentes

- **Seleccionar antes de separar entrenamiento/test**: fuga de datos garantizada.
- **No incluir la selección en el pipeline**: el modelo ve datos de validación durante la selección.
- **Usar PCA para interpretar variables importantes**: las componentes no son columnas originales.
- **Confiar ciegamente en importancias de bosques con variables correlacionadas**.
- **Olvidar escalar antes de filtros basados en distancia o PCA**.
- **No comparar con una referencia** (`DummyRegressor`): si reducir variables empeora respecto a usar todas, algo falla.
- **Buscar el número óptimo de variables con el mismo pliegue que se usa para evaluar**: validación cruzada anidada o conjunto de validación separado.

## 9. Dónde se usa en el curso

- **Cuaderno práctico**: [`10-seleccion-variables-ames.ipynb`](../02-ejemplos/10-seleccion-variables-ames.ipynb) compara filtros, embebidos, wrappers y PCA sobre el dataset de Ames.
- **Teoría de evaluación**: [`05c-medidas-de-error.md`](05c-medidas-de-error.md) explica el protocolo de validación cruzada y comparación con referencia.
- **Capstone (P3)**: la selección de variables es parte de la experimentación para el modelo final; se puntúa la justificación y el protocolo correcto.
