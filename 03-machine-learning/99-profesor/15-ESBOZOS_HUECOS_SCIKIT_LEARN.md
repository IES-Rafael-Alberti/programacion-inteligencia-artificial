# UD3 — Esbozos para completar el recorrido de scikit-learn

> Propuesta docente, sin fechas ni duración de sesión asignada. No son guiones de clase ni cuadernos ya implementados. Punto de partida: regresión y clasificación ya trabajadas; Bank Marketing con PyCaret está preparado, no se da por impartido.

## 1. Preprocesado y pipelines — entender el código que ya usamos

- **Pregunta:** ¿quién aprende la mediana y las categorías, y por qué no debe hacerlo con los datos de prueba?
- **Caso:** recuperar Titanic del primer clasificador de la UD3. Usar edad y tarifa para ilustrar la rama numérica; una columna categórica para la otra rama. Mostrar qué sale de cada rama, sin rehacer todo el modelo.
- **Recorrido:** separar los datos → `SimpleImputer`, `StandardScaler` donde proceda y `OneHotEncoder(handle_unknown="ignore")` → `ColumnTransformer` para aplicar ramas distintas → `Pipeline` para encadenar la preparación y el estimador. Distinguir `fit`, `transform` y `predict`. Mostrar una categoría no vista en entrenamiento y comprobar que la predicción no falla.
- **Práctica:** añadir una columna a la rama que corresponda y comprobar cómo cambia la salida. Explicar por qué no se ajusta el preprocesado antes de separar, ni antes de la validación cruzada.
- **Herramienta:** scikit-learn para ver las piezas; PyCaret como contraste breve de lo que ya hace `setup`. Reutilizar el cuaderno del primer clasificador y el capítulo III, sin repetir toda la teoría de codificación y escalado.

## 2. Selección de modelos — no todo es Grid Search

- **Pregunta:** ¿cómo elegimos modelo o hiperparámetros sin elegir también sobre el examen final?
- **Caso:** reutilizar Wine del bloque de Grid Search, con datos incluidos en scikit-learn. Mantener el problema y la partición; cambiar cómo se buscan y evalúan configuraciones.
- **Recorrido:** reservar prueba → fijar un `StratifiedKFold` común → comparar candidatos con `cross_validate` → comparar `GridSearchCV` y `RandomizedSearchCV` sobre el mismo pipeline, dominio de hiperparámetros y presupuesto de configuraciones → evaluar una sola vez en prueba tras cerrar la decisión. F1 macro como criterio principal en Wine; indicar que no es el F1 binario de Bank Marketing.
- **Práctica:** reducir o aumentar `n_iter` y leer `cv_results_`: media, dispersión y número de configuraciones. Explicar qué decisión se tomó y por qué una ejecución no demuestra que la búsqueda aleatoria siempre sea mejor.
- **Herramienta:** scikit-learn para controlar pliegues, métricas y presupuesto. Relacionar después con `compare_models` de PyCaret: comparar familias de modelos no equivale a afinar los hiperparámetros de uno. Grupos y series temporales, solo como criterio para saber cuándo no usar estos pliegues.

## 3. Clustering — formar grupos sin etiqueta

- **Pregunta:** ¿qué agrupaciones encuentra K-means cuando no le damos una respuesta correcta?
- **Caso:** puntos 2D con `make_blobs`, sin pasar las etiquetas al algoritmo. Crear una segunda variante alargando un grupo o cambiando la escala de un eje, para que se vea cuándo el supuesto de K-means no encaja.
- **Recorrido:** dibujar sin colorear → probar `k=2,3,4` → observar grupos y centroides → comparar inercia y silueta. La inercia suele disminuir al aumentar `k`; ni eso ni una silueta alta convierten un grupo en una categoría real.
- **Práctica:** multiplicar una coordenada por una constante y comparar con y sin escalado. Justificar en qué espacio se midieron las distancias. No usar exactitud ni F1 como si los números de clúster fueran etiquetas de clase.
- **Herramienta:** scikit-learn. DBSCAN solo como ampliación posterior si interesa contrastar formas no convexas; no es necesario para la primera práctica.

## 4. Reducción de dimensionalidad — qué conserva PCA y qué pierde

- **Pregunta:** ¿qué ganamos al pasar de muchas variables a dos componentes y qué información dejamos fuera?
- **Caso:** Wine, con 13 variables numéricas de distintas escalas. Recuperar primero lo que el grupo vio en el cuaderno 10 de Ames, donde PCA aparecía como un método más en la comparación.
- **Recorrido:** contrastar selección de columnas con creación de componentes → escalar → ajustar `PCA` → visualizar PC1 y PC2 → leer `explained_variance_ratio_` y varianza acumulada. Las etiquetas pueden colorear el gráfico después; no participan en el ajuste de PCA. Varianza conservada no es lo mismo que rendimiento predictivo.
- **Práctica:** comparar dos componentes con los necesarios para conservar el 95 % de la varianza. Si se lleva a predicción, poner `StandardScaler` y `PCA` dentro del `Pipeline` y comparar con una versión sin PCA usando los mismos pliegues.
- **Herramienta:** scikit-learn. Visualización primero; comparación predictiva como ampliación, sin introducir t-SNE en el mismo recorrido.

**Orden propuesto:** pipelines → selección de modelos → clustering → PCA. Los dos últimos son independientes: se puede intercambiar su orden, pero no conviene mezclar K-means y PCA en el primer ejemplo. Al concretar cada cuaderno: una ejecución base, un cambio controlado y una conclusión breve. Lo que necesite apuntes aparte se decide después de ver qué explicación cabe bien junto al código.
