# Ingeniería de características: qué información le das al modelo

Esta guía complementa el cuaderno `09-ingenieria-caracteristicas-vuelos.ipynb` y enlaza con [Preparación de datos para ML](05-preparacion-datos-ml.md) (imputación, codificación básica, escalado dentro del pipeline) y con [Medidas de error](05c-medidas-de-error.md) (métricas y protocolo de evaluación). La ingeniería de características va un paso antes: decide **qué información se le va a dar al modelo** y en qué forma.

## 1. Qué es y qué no es ingeniería de características

**No es** rellenar nulos, codificar categorías con One‑Hot ni escalar columnas numéricas. Eso es preprocesado estándar que se ajusta y aplica dentro de un `ColumnTransformer` después de separar entrenamiento y prueba.

**Es** crear nuevas variables a partir de las existentes para que el algoritmo pueda detectar patrones que de otro modo no vería. Ejemplos:

  - De una fecha `"2025-03-15 18:30"` extraer día de la semana (sábado) y hora redondeada a franjas.
  - De `distance` y `air_time` calcular una velocidad media `distance / air_time`.
  - Agrupar categorías poco frecuentes (`dest`) en «otras».
  - Crear interacciones entre columnas (como `temp * humid`).

Las variables nuevas deben cumplir dos condiciones:

  1. **Tener sentido físico**: describir algo que pueda influir en el objetivo.
  2. **Ser calculables en producción**: si el modelo se usa para predecir un vuelo antes de que salga, no puedes incluir `arr_delay` ni `air_time`, que solo se conocen después.

## 2. Fechas y horas

Una columna `datetime` contiene mucha información implícita que un algoritmo numérico no aprovecha si se la das como un solo número (timestamp). Descomponerla permite capturar periodicidades estacionales.

```python
import pandas as pd

# Supón que tienes una columna time_hour en formato datetime
X["mes"] = X["time_hour"].dt.month
X["dia_semana"] = X["time_hour"].dt.dayofweek  # lunes=0, domingo=6
X["hora"] = X["time_hour"].dt.hour
X["fin_de_semana"] = X["dia_semana"].isin([5, 6]).astype(int)
```

### El problema de la hora como número

Si codificas la hora como `0..23`, el algoritmo tratará la 23 y la 0 como extremos lejanos, cuando en realidad son consecutivas. La solución son **variables cíclicas**:

```python
import numpy as np

hora_rad = 2 * np.pi * X["hora"] / 24
X["hora_sin"] = np.sin(hora_rad)
X["hora_cos"] = np.cos(hora_rad)
```

Ahora 23 y 0 están cerca en el círculo trigonométrico y la periodicidad queda explícita.

## 3. Ratios y agregados

Cuando tienes varias magnitudes relacionadas, un ratio puede describir mejor el fenómeno que cada una por separado:

```python
# Ejemplo físico: velocidad media
X["velocidad_media_mph"] = 60 * X["distance"] / X["air_time"].where(X["air_time"] > 0)
```

Ojo: si `air_time` solo se conoce después del vuelo, esta variable es una **fuga** y no se puede usar para predecir retrasos antes del vuelo (se explica en el cuaderno).

Los **agregados por grupo** resumen información de filas similares:

```python
# Distancia media por aerolínea (solo con datos de entrenamiento)
media_por_aerolinea = X_train.groupby("carrier")["distance"].mean()
X_train["dist_media_carrier"] = X_train["carrier"].map(media_por_aerolinea)
X_test["dist_media_carrier"] = X_test["carrier"].map(media_por_aerolinea).fillna(X_train["distance"].mean())
```

La clave está en calcular la media **solo con el conjunto de entrenamiento** y aplicarla al test con un valor por defecto para las categorías nuevas. Si usaras todo el dataset, incluyendo test, habrías mirado datos futuros.

## 4. Categóricas: one‑hot frente a ordinal

- **One‑Hot Encoding** (`OneHotEncoder`): cada categoría se convierte en una columna binaria. Adecuado cuando no hay orden natural. Expandir 100 categorías en 100 columnas es posible, pero ralentiza los modelos lineales y puede causar sobreajuste si hay pocos ejemplos por categoría.
- **Ordinal Encoding** (`OrdinalEncoder`): asigna un número a cada categoría. Solo si las categorías tienen un orden claro (ej: “bajo”, “medio”, “alto”).

### Alta cardinalidad

Cuando hay muchas categorías (ciudades, códigos postales), One‑Hot genera demasiadas columnas. Opciones:

1. **Agrupar las menos frecuentes**: definir un umbral (ej: 5 apariciones) y unificarlas en una categoría “otras”.
2. **Target encoding** (codificación por objetivo): sustituir la categoría por una estimación de la media del objetivo (en clasificación binaria, la proporción de positivos). Calcula las codificaciones de entrenamiento fuera de pliegue: la etiqueta de una fila no debe contribuir a codificar esa misma fila. Para validación y test, aplica el mapa ajustado exclusivamente en sus respectivos datos de entrenamiento. El suavizado ayuda con categorías raras, pero no evita la fuga por sí solo.

## 5. Escalado: cuándo importa y cuándo no

- **Sí importa** en modelos lineales (regresión logística, SVM) y en algoritmos que usan distancias (k‑NN, k‑means). `StandardScaler` (media 0, desviación 1) y `MinMaxScaler` (entre 0 y 1) son los más comunes.
- **No importa** en árboles de decisión y bosques aleatorios, porque dividen por umbrales, no por distancias. Escalarlos no cambia el resultado, solo el tiempo de ejecución.

Regla práctica: incluye el escalador en el pipeline; si luego usas un bosque, no hará daño.

## 6. Desbalanceo

Cuando una clase es mucho más frecuente que la otra, el modelo puede aprender a predecir siempre la mayoría y aun así tener una exactitud alta. Soluciones:

1. **`class_weight='balanced'`** (en regresión logística, SVM): da más peso a los errores en la clase minoritaria.
2. **Ajustar el umbral de decisión**: después de entrenar, mover el punto de corte (por defecto 0,5) para mejorar la exhaustividad o la precisión.
3. **Remuestreo** (oversampling / undersampling): duplicar ejemplos de la clase minoritaria o eliminar algunos de la mayoría. **Solo se aplica al entrenamiento**, nunca al test.

El primer paso es siempre **medir**: ¿cuál es la proporción de clases? Un `DummyClassifier` que predice siempre la mayoría nos da la línea base.

## 7. Fugas típicas al crear variables

La fuga de datos es la principal causa de métricas optimistas irreales. Aparece cuando:

- **Variables conocidas después del desenlace**: `arr_delay` para predecir `dep_delay`.
- **Agregados que miran el futuro**: calcular la media de retrasos de enero con datos de todo el mes para predecir un vuelo del 5 de enero.
- **Codificaciones calculadas con test**: ajustar un `OneHotEncoder` o un `TargetEncoder` con categorías que solo aparecen en test.
- **Imputación con estadísticas de test**: rellenar nulos con la media del conjunto completo.

La regla de oro: **todo lo que se ajuste (fit) debe usar solo datos de entrenamiento**. Las transformaciones luego se aplican (transform) a entrenamiento y test.

## 8. Código mínimo con scikit‑learn

```python
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

# Supón que X_train, X_test, y_train ya están separados
# Definir columnas
num_cols = ["distance", "temp", "wind_speed"]
cat_cols = ["carrier", "origin"]

# Pipeline de preprocesado: imputar y escalar dentro, nunca antes de separar
preprocessor = ColumnTransformer([
    ("num", Pipeline([
        ("imputar", SimpleImputer(strategy="median")),
        ("escalar", StandardScaler()),
    ]), num_cols),
    ("cat", Pipeline([
        ("imputar", SimpleImputer(strategy="most_frequent")),
        ("codificar", OneHotEncoder(handle_unknown="ignore")),
    ]), cat_cols),
])

# Modelo completo
model = Pipeline([
    ("prep", preprocessor),
    ("clf", LogisticRegression(class_weight="balanced", random_state=42))
])

# Validación cruzada dentro de entrenamiento
cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring="balanced_accuracy")
print(f"Exactitud equilibrada media: {cv_scores.mean():.3f} (±{cv_scores.std():.3f})")
```

## 9. Errores frecuentes

1. **Crear variables con fuga** y no darse cuenta porque el código “funciona”.
2. **No comparar con una línea base** (`DummyClassifier`).
3. **Informar solo la media** sin desviación entre pliegues.
4. **Usar One‑Hot para 500 categorías** sin agrupar.
5. **Escalar variables que ya son ratios** (pérdida de interpretabilidad).
6. **Aplicar remuestreo también al test** (contamina la evaluación).

## 10. Dónde se usa en el curso

- **Cuaderno `09-ingenieria-caracteristicas-vuelos.ipynb`**: ejemplo práctico con datos de vuelos y meteorología, incluyendo detección de fugas, creación de variables temporales y tratamiento de alta cardinalidad.
- **Guía de evaluación `05c-medidas-de-error.md`**: protocolo para medir el rendimiento sin engañarse.
- **Preprocesado básico `05-preparacion-datos-ml.md`**: imputación, codificación y escalado dentro de un pipeline.

La ingeniería de características es creatividad con disciplina: inventar variables que capturen el fenómeno, pero siempre respetando la separación entre lo que se sabía antes de predecir y lo que se supo después.
