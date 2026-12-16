# Wine: selección de características frente a PCA

Ampliación individual y opcional para quienes hayan terminado Digits. Duración: **25–30 minutos**. El objetivo es comparar qué ocurre al conservar cinco variables originales o al construir cinco componentes.

1. Abre el [cuaderno 18](../../02-ejemplos/18-pca-wine.ipynb) y ejecuta hasta el anexo predictivo para tener `X_train` e `y_train`. Trabaja solo en CPU y con entrenamiento.
2. Añade la siguiente celda al final de tu copia. Completa las tres filas de `variantes` con `"passthrough"`, `SelectKBest(f_classif, k=5)` y `PCA(n_components=5)`, respectivamente.

```python
from sklearn.decomposition import PCA
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

pliegues = list(
    StratifiedKFold(n_splits=5, shuffle=True, random_state=42).split(X_train, y_train)
)
variantes = {
    "Todas las variables": None,  # Sustituye por "passthrough"
    "Selección de 5 variables": None,  # Completa
    "PCA con 5 componentes": None,  # Completa
}
assert all(paso is not None for paso in variantes.values()), "Completa las tres variantes"
for nombre, reduccion in variantes.items():
    modelo = Pipeline([
        ("escalado", StandardScaler()),
        ("reduccion", reduccion),
        ("clasificador", LogisticRegression(max_iter=1000)),
    ])
    notas = cross_val_score(modelo, X_train, y_train, cv=pliegues, scoring="f1_macro")
    print(f"{nombre}: {notas.mean():.3f} ± {notas.std():.3f}")
```

3. Compara el F1 macro medio y su dispersión. Explica cuál elegirías si tienes que nombrar las variables originales utilizadas. Si las diferencias son pequeñas, no proclames un ganador: explica qué evidencia adicional pedirías.

El selector usa las etiquetas del entrenamiento de cada pliegue; PCA no usa etiquetas y construye combinaciones de las variables. Mantén ambos dentro del pipeline: ajustarlos antes de la validación cruzada filtraría información de los pliegues de validación.

Consulta el [entregable](entregable_seleccion_vs_pca_wine.md) y la [rúbrica formativa con RA/CE](rubrica_seleccion_vs_pca_wine.md). No se requiere GPU, ajuste de hiperparámetros, evaluación en test, repositorio ni envío a Moodle.
