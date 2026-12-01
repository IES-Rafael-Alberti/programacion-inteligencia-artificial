# Guía de parámetros: PyCaret, scikit-learn y cuML

Esta guía acompaña a [03: PyCaret con Ames](../02-ejemplos/03-bloque3-pycaret-modelado-automatico.ipynb) y [04: cuML frente a scikit-learn](../02-ejemplos/04-cuml-vs-sklearn-demo.ipynb). Primero explica los conceptos generales; después inventaría las opciones presentes en cada cuaderno. El último bloque se centra en el 04. **No es un catálogo completo de las bibliotecas** y documentar una celda no equivale a corregirla o ejecutarla.

## Antes de los cuadernos: ideas reutilizables

- Un **parámetro de llamada** determina una operación (`test_size=0.2`); un **hiperparámetro** configura el aprendizaje (`n_neighbors=5`). Los parámetros aprendidos, como coeficientes o medias, se obtienen durante `fit`.
- `X` contiene las variables predictoras; `y`, el objetivo. En clasificación, `y` indica clases; en regresión, una magnitud numérica. En aprendizaje no supervisado puede no haber `y`.
- Separa los datos antes de aprender transformaciones: entrenamiento para ajustar, validación para elegir y prueba o **reserva** para una comprobación final. En validación cruzada (CV), cada pliegue actúa como validación mientras los demás entrenan. Ajusta el preprocesado dentro de cada entrenamiento, no sobre todos los datos.
- Una **semilla** facilita reproducir una operación aleatoria en condiciones equivalentes; no iguala bibliotecas, dispositivos o versiones. Parámetros no escritos toman los valores predeterminados de la versión instalada, que pueden ser distintos.
- `fit` aprende; `predict` genera predicciones; `fit_transform` aprende y transforma. `accuracy` es la proporción de clases acertadas; MAE es la media de errores absolutos y se expresa en las unidades del objetivo. Una métrica debe elegirse según el problema, no solo por comodidad.

## 03 — PyCaret: estimación del precio de viviendas

### Recorrido y preparación

El cuaderno carga Ames, elimina `Id` con `drop(columns='Id')` y predice `SalePrice`. `columns` señala qué columna retirar; cambiarla afecta a las variables disponibles y un nombre inexistente causa error. Un identificador suele no describir la vivienda, pero no todos los identificadores son inútiles en todos los problemas. El CSV de competición llamado `train.csv` contiene la reserva interna que PyCaret separará: **no es el `test.csv` sin precios de Kaggle**.

### `RegressionExperiment.setup`: experimento, separación y CV

| Opción actual | Qué hace y efecto de cambiarla | Precaución |
|---|---|---|
| `data=datos` | Tabla de entrada, con predictores y objetivo. Otra tabla cambia el problema. | Revisar tipos, columnas y fugas; el tamaño condiciona la fiabilidad. |
| `target='SalePrice'` | Nombre de la columna numérica que se predice. Cambiarlo cambia el objetivo. | Debe existir; no incluir información futura entre predictores. |
| `train_size=0.70` | Aproximadamente 70 % para entrenamiento y CV; resto para reserva. Más entrenamiento deja menos reserva. | El redondeo depende del número de filas; una reserva pequeña produce una medida más variable. |
| `session_id=42` | Semilla del experimento. Otra semilla puede cambiar la partición y resultados. | No garantiza igualdad entre versiones o CPU/GPU. |
| `fold=3` | Tres pliegues en la CV por defecto: dos entrenan y uno valida en cada ronda. Más pliegues suelen costar más. | La reserva no es uno de ellos. Tres no es siempre la mejor elección. |
| `fold_strategy='kfold'` | Divide los datos de entrenamiento en pliegues para regresión. Una estrategia temporal o por grupos podría ser más adecuada. | K-fold convencional puede filtrar información si hay observaciones relacionadas o datos futuros. |
| `n_jobs=1` | Solicita un trabajo paralelo para las operaciones que lo respetan. `-1` solicita todos los procesadores disponibles. | No todos los componentes respetan este control; más paralelismo puede consumir más memoria. |
| `html=False` | Desactiva la presentación HTML de resultados del experimento; `True` cambia su visualización. | No modifica el algoritmo. |
| `verbose=False` | Reduce la salida de `setup`; `True` muestra más información. | No elimina la necesidad de comprobar errores y configuración. |
| `system_log=False` | Desactiva el registro de sistema de PyCaret; activarlo ayuda a diagnosticar. | No confundir con el registro de experimentos ni con una garantía de ausencia de otros archivos. |

Con PyCaret **3.3.2**, lo no indicado incluye `preprocess=True`, imputación simple numérica por media y categórica por moda, `normalize=False` y `transform_target=False`. El pipeline prepara variables numéricas y categóricas; se ajusta dentro de cada pliegue de CV. No implica que todos los tipos o ausencias tengan significado correcto sin revisión. La escala del objetivo sigue siendo USD. `get_config('X_train')` y `get_config('X_test')` consultan respectivamente las matrices de entrenamiento y reserva; consultar no vuelve a partir los datos.

### `compare_models`, predicción y medida

| Opción actual | Qué hace y efecto de cambiarla | Precaución |
|---|---|---|
| `include=['lr', 'ridge']` | Prueba regresión lineal y Ridge. Añadir candidatos amplía la comparación y el coste. | Solo son dos configuraciones; Ridge regulariza y no siempre gana. |
| `sort='MAE'` | Ordena por error absoluto medio, menor mejor. Otra métrica puede dar otro ganador. | Los errores grandes pesan más en RMSE que en MAE; en 3.3.2 el valor por defecto de regresión es `R2`, no MAE. |
| `cross_validation=True` | Compara mediante CV del entrenamiento. `False` usa la reserva. | Si se usa la reserva para elegir, deja de ser una evaluación final independiente. |
| `n_select=1` | Devuelve el mejor estimador. Con varios devuelve una lista de seleccionados. | El código posterior espera un único modelo, no una lista. |
| `errors='raise'` | Propaga errores de entrenamiento; `ignore` permite omitir candidatos fallidos. | Ignorar errores puede ocultar que no se compararon todos. |
| `verbose=False` | Reduce la salida; cambiarlo no altera la selección. | `pull()` recupera la última tabla disponible; úsalo inmediatamente tras la comparación. |

`predict_model(mejor_modelo, verbose=False)` recibe el estimador seleccionado. Al **omitir** `data`, usa la reserva de `setup`; con una tabla explícita predice sobre esa tabla, que debe tener las variables adecuadas. `verbose` controla la salida. `mean_absolute_error(SalePrice, prediction_label)` compara valores reales y predicciones: un MAE de 20 000 USD significaría una diferencia absoluta media de 20 000 USD, no que cada error valga esa cantidad. El MAE de CV y el de reserva usan observaciones distintas y no tienen por qué coincidir.

### Referencia independiente de Ames: opciones de `setup` recuperadas

Estas opciones estaban en la referencia histórica y se presentan con los nombres de **PyCaret 3.3.2**. La columna «actual» indica el valor del cuaderno 03 o, si no se escribió, el valor predeterminado de la firma de **regresión**, no una configuración recomendada universalmente. Algunas solo actúan al activar otra opción.

| Opción y valor actual | Qué hace, efecto de cambiarla y advertencia |
|---|---|
| `test_data=None` | Una tabla externa sustituye la reserva creada por `train_size`; debe ser compatible y separada de entrenamiento. No confundas una prueba sin etiquetas con una evaluación que necesita valores reales. |
| `ignore_features=None` | Una lista excluye columnas del modelado. Útil para identificadores o fugas; excluir una variable útil puede empeorar el modelo. |
| `numeric_features=None` | Una lista fuerza el tratamiento numérico; corrige inferencias erróneas. Un código numérico categórico puede no representar cantidades. |
| `categorical_features=None` | Una lista fuerza tratamiento categórico. Más categorías pueden aumentar dimensiones; verifica que no sean identificadores únicos. |
| `date_features=None` | Declara fechas para generar componentes. Comprueba formato, zona temporal y disponibilidad en predicción; fechas futuras pueden causar fuga. |
| `imputation_type='simple'` | Selecciona imputación simple, iterativa o desactivada con `None`. Iterativa cuesta más; desactivarla exige que el resto tolere ausencias. |
| `numeric_imputation='mean'` | La imputación simple numérica usa la media; por ejemplo, `median` resiste mejor extremos. Una ausencia puede tener significado propio. |
| `categorical_imputation='mode'` | Imputa categorías con la moda; otra estrategia puede expresar ausencias de otro modo. La categoría más común no siempre es la respuesta real. |
| `normalize=False` | Activa escalado numérico al poner `True`. Puede ayudar a modelos sensibles a escala; no es automáticamente necesario para árboles. La transformación se aprende solo en entrenamiento. |
| `transformation=False` | Activa transformación de características numéricas para modificar su distribución. No transforma el objetivo; no garantiza normalidad ni mejora. |
| `rare_to_value=None` | Un umbral de frecuencia agrupa categorías raras; por ejemplo, `0.01` agrupa las que están por debajo del 1 %. Puede reducir ruido pero ocultar categorías importantes. |
| `bin_numeric_features=None` | Lista de columnas numéricas que se discretizan en intervalos. Reduce detalle y puede perder relaciones finas; no es sinónimo de normalizar. |
| `feature_selection=False` | Activa selección de variables. Reduce dimensionalidad, pero puede descartar señales útiles; validar dentro de CV. |
| `feature_selection_method='classic'` | Método de selección cuando se activa; cambiarlo modifica el criterio y coste. No tiene efecto por sí solo con selección desactivada. |
| `polynomial_features=False` | Si se activa crea términos polinómicos e interacciones; puede captar relaciones no lineales, pero crece el número de columnas y el riesgo de sobreajuste. |
| `remove_multicollinearity=False` | Activa eliminación de variables muy correlacionadas; puede estabilizar algunos modelos, pero descartar información útil. Correlación no prueba causalidad. |
| `multicollinearity_threshold=0.9` | Umbral de correlación para esa eliminación; reducirlo puede eliminar más variables. Solo interviene cuando se activa la eliminación. |
| `remove_outliers=False` | Activa eliminación de observaciones consideradas atípicas en entrenamiento. Puede reducir influencia de errores, pero un extremo válido también puede ser importante. |
| `outliers_method='iforest'` | Método detector cuando se activa eliminación; otro detector cambia qué observaciones considera raras. No identifica automáticamente errores. |
| `outliers_threshold=0.05` | Proporción esperada de atípicos para el detector; aumentarla puede descartar más entrenamiento. No es una probabilidad de error de cada fila. |
| `transform_target=False` | Solo regresión: permite transformar el objetivo durante el ajuste; al activarla cambian el ajuste y la interpretación interna. No confundir con `transformation`. |
| `transform_target_method='yeo-johnson'` | Método para transformar el objetivo cuando se activa; otro método tiene restricciones propias. Por sí solo no activa la transformación. |
| `fix_imbalance=False` | Solo clasificación: activa remuestreo de clases en entrenamiento. Puede ayudar con minorías, pero altera el entrenamiento y no sustituye métricas apropiadas. No se aplica a la reserva. |
| `fix_imbalance_method='SMOTE'` | Solo clasificación: método por defecto si se activa el remuestreo; requiere suficientes ejemplos minoritarios y puede generar ejemplos poco realistas. |

`combine_rare_levels` y `rare_level_threshold` eran nombres de la referencia antigua: **no son argumentos de `setup` 3.3.2**; en esta versión se usa `rare_to_value`. `silent` tampoco está en la firma; `verbose` controla la salida. En clasificación, los valores predeterminados de partición y validación pueden diferir de regresión: no copies una estrategia sin considerar clases, tiempo y grupos.

En cualquier dataset, `compare_models(exclude=[...])` excluye candidatos en lugar de enumerarlos con `include`; no combines ambos sin comprobar la API. Su `fold` puede sustituir la configuración de CV para esa llamada. Elegir más modelos con `n_select` produce una lista; elegir por una métrica distinta cambia qué significa «mejor». La selección repetida sobre la reserva termina contaminándola.

## 04 — scikit-learn frente a cuML: parámetros y límites

El cuaderno usa Breast Cancer para clasificación, Wine para KNN, datos sintéticos para K-Means y dígitos para UMAP. También carga California Housing, pero no ajusta un regresor con ese conjunto. Los ejemplos muestran una mecánica, **no una competición justa entre CPU y GPU**. Los imports y conversiones requieren versiones y hardware compatibles; disponer de un paquete o una salida guardada no demuestra que CUDA funcione ahora.

### Datos y partición

| Opción actual | Qué hace y efecto de cambiarla | Precaución |
|---|---|---|
| `return_X_y=True` en `load_breast_cancer`, `fetch_california_housing` y `load_wine` | Devuelve directamente pareja `(X, y)`; con `False` devuelve un objeto con más información. | California puede requerir descarga si no está en caché; no es entrenamiento por sí mismo. |
| `test_size=0.2` | Reserva aproximadamente el 20 % para prueba o validación. Aumentarlo da más ejemplos de evaluación y menos para aprender. | En la búsqueda manual esa parte es validación, no prueba final independiente. |
| `random_state=42` en `train_test_split` | Fija el reparto aleatorio. Cambiar la semilla cambia las filas asignadas. | No controla la aleatoriedad posterior del modelo. |
| `stratify=y_cls` o `stratify=df['target']` | Procura mantener proporciones de clases en ambas partes. `None` no estratifica. | KNN sobre Wine no lo especifica; clases muy pequeñas pueden impedir estratificar. No resuelve dependencia temporal o por grupos. |

Ejemplo general: en 100 observaciones con 20 positivas, una reserva estratificada del 20 % tendrá aproximadamente 4 positivas; el reparto exacto depende de tamaños y redondeos. `accuracy_score(y_real, y_pred)` calcula aciertos / total: 95 % puede ocultar que nunca se detecta una minoría del 5 %.

### Regresión logística y escalado

| Opción actual | Qué hace y efecto de cambiarla | Precaución |
|---|---|---|
| `max_iter=5000` en CPU y GPU | Máximo de iteraciones del optimizador. Subirlo puede ayudar a converger y costar más. | No garantiza convergencia ni equivalencia entre implementaciones. La celda no escala datos. |
| `max_iter=1000` en el pipeline GPU | Mismo límite, pero para otro ajuste. Reducirlo puede parar antes. | Se ajusta con todos los datos, sin evaluación final. |
| `StandardScaler()` sin argumentos explícitos | Aprende medias y escalas por característica y las aplica después. Cambiar sus opciones modifica centrado o escalado. | Ajustar con toda la tabla antes de dividir causa fuga; las variables constantes y matrices dispersas requieren atención. |
| `Pipeline([('scaler', ...), ('logreg', ...)])` | Encadena escalado y clasificador con nombres. Cambiar orden cambia el procedimiento. | Los nombres identifican pasos, no son algoritmos; el pipeline de esta celda solo comprueba que `fit` termine. |

La logística clasifica pese a su nombre. Si una variable mide euros y otra milímetros, sus escalas pueden dificultar la optimización; un escalador ajustado únicamente en entrenamiento ayuda a tratar ese problema. Parámetros como `C`, `solver` y `tol` **no se escriben en la celda**: las bibliotecas pueden tener valores y opciones diferentes, por lo que fijar solo `max_iter` no iguala modelos. Conversiones `cp.asarray` y `cp.asnumpy` trasladan o adaptan datos; su coste no aparece en el tiempo indicado.

### Random Forest: bosque de clasificación

| Opción actual | Qué hace y efecto de cambiarla | Precaución |
|---|---|---|
| `n_estimators=200` CPU; `n_estimators=300` GPU | Número de árboles. Más árboles suelen aumentar tiempo y memoria; la mejora de calidad puede estabilizarse. | Las dos configuraciones hacen cantidades distintas de trabajo; esta sección muestra accuracy, no tiempos. |
| `random_state=42` en ambos | Semilla de los componentes aleatorios. Otro valor cambia el bosque. | Misma semilla no implica mismos árboles: algoritmos y valores por defecto pueden diferir. |
| `max_depth=10` o `12` en la búsqueda GPU | Limita profundidad de cada árbol. Más profundidad permite reglas más complejas y puede sobreajustar o costar más. | No aparece explícito en la comparación CPU/GPU inicial; no hay que atribuirle el mismo valor por defecto. |
| `n_estimators=200` o `400` en la búsqueda | Prueba dos tamaños junto con las dos profundidades. | Son **dos parejas** `(200, 10)` y `(400, 12)`, no las cuatro combinaciones de un producto cartesiano. |

La búsqueda crea cada modelo con `random_state=42` y `**params`, que expande una pareja del listado como argumentos. Se queda con el mayor `accuracy` de una única partición (`test_size=0.2`, estratificada); no hace CV. Esa puntuación ya se ha usado para seleccionar: reserva una prueba adicional para valorar el resultado final. Una profundidad mayor no garantiza mejor generalización.

### KNN: vecinos más próximos y colisión de imports

`n_neighbors=5` pide que cinco vecinos participen en la decisión. Con `1` la predicción puede ser más sensible al ruido; con más vecinos se suaviza, pero se pueden borrar patrones locales. Debe haber suficientes ejemplos de entrenamiento. La escala y la distancia importan: una variable de gran magnitud puede dominar; esta celda no incorpora escalado.

**Límite verificable:** primero se importa `KNeighborsClassifier` de scikit-learn y luego el mismo nombre desde cuML. El segundo import sustituye al primero. Por tanto, `knn_cpu = KNeighborsClassifier(...)` también referencia la clase de cuML: la etiqueta «CPU» no demuestra scikit-learn. Además, el import de cuML está fuera de `try`; si falla, la celda se detiene. Medir solo `fit` deja fuera `predict`, que es una parte importante del trabajo de KNN. Para una comparación futura hacen falta alias distintos, datos y condiciones equivalentes; aquí no se modifica el código.

### K-Means: generación y agrupamiento

| Opción actual | Qué hace y efecto de cambiarla | Precaución |
|---|---|---|
| `n_samples=200000` en `make_blobs` | Genera 200 000 observaciones; más ejemplos aumentan trabajo y memoria. | Son datos sintéticos, no reflejan necesariamente un problema real. |
| `centers=10` | Genera diez centros de grupos sintéticos; cambiarlo modifica los datos. | No es lo mismo que el número de grupos solicitado al algoritmo. |
| `n_features=20` | Genera veinte características. Más dimensiones cambian distancias, coste y dificultad. | K-Means es sensible a escalas y geometría. |
| `random_state=0` en `make_blobs` | Reproduce la generación bajo condiciones equivalentes. Otra semilla genera otra muestra. | No fija la inicialización de los estimadores. |
| `n_clusters=10` en CPU y GPU | Solicita diez grupos. Otro valor cambia la partición; K-Means no descubre por sí solo el número correcto. | Que coincida con los centros generados no demuestra que se recuperen exactamente. |
| `n_init=10` solo CPU | Ejecuta varias inicializaciones y conserva la mejor según inercia. Más reinicios cuestan más y pueden mejorar estabilidad. | GPU deja `n_init` por defecto; depende de versión. Las inicializaciones y otros valores también pueden diferir. |
| `astype('float32')` solo GPU | Convierte las características antes de crear el DataFrame GPU. Reduce precisión y normalmente memoria frente a `float64`. | CPU y GPU no reciben necesariamente el mismo tipo; conversión previa fuera del reloj. |

La inercia mide suma de distancias cuadráticas a los centros: menor en el entrenamiento no demuestra por sí sola que los grupos sean útiles. La semilla de los datos no fija la del modelo, que aquí no se especifica.

### UMAP: proyección exploratoria

| Opción actual | Qué hace y efecto de cambiarla | Precaución |
|---|---|---|
| `n_neighbors=15` | Tamaño del vecindario considerado al construir la representación. Menos vecinos enfatizan relaciones más locales; más pueden priorizar estructura más amplia. | No garantiza que los grupos visuales sean clases reales. |
| `min_dist=0.1` | Controla lo juntas que pueden aparecer observaciones en la proyección. Un valor menor suele permitir grupos más compactos. | No es una distancia mínima exacta entre todos los pares ni una medida de calidad de clasificación. |
| `n_components=2` | Produce dos dimensiones para visualizar. Más componentes retienen una representación de mayor dimensión. | Una proyección 2D pierde información; no interpretes todas las distancias literalmente. |
| `random_state=0` | Fija la semilla del algoritmo. Otra semilla puede cambiar la proyección. | Reproducibilidad y rendimiento dependen de la versión y ejecución. |
| `astype('float32')` | Convierte las características de dígitos antes de pasarlas a GPU. | Cambia precisión y memoria; no demuestra equivalencia numérica con otra implementación. |

`load_digits()` devuelve el conjunto; `digits.data` son sus variables. `fit_transform(X_gdf)` aprende y genera la proyección sobre esos datos; si se evalúa un modelo posterior, hay que evitar que la proyección aprenda de la prueba.

### XGBoost: qué pretendía configurar la celda

| Opción escrita | Qué significaría y efecto de cambiarla | Precaución |
|---|---|---|
| `DMatrix(X_tr, label=y_tr)` y `DMatrix(X_te, label=y_te)` | Datos y etiquetas de entrenamiento y prueba en el formato de XGBoost. Cambiar `label` cambia las respuestas asociadas. | La etiqueta debe corresponder a cada fila. La celda no llega a ejecutarse por sintaxis inválida. |
| `objective='binary:logistic'` | Objetivo para clasificación binaria con predicción de probabilidad. Otro objetivo cambia la tarea y salida. | No es lo mismo que la métrica `logloss` ni que accuracy. |
| `tree_method='gpu_hist'` | Método GPU histórico de construcción de árboles. | Es legado: XGBoost 2.0 lo declaró obsoleto; en documentación actual se usa `tree_method='hist'` con `device='cuda'`. Consulta versión instalada y compatibilidad CUDA. |
| `max_depth=6` | Profundidad máxima de árbol. Mayor profundidad puede captar reglas más complejas y sobreajustar. | Afecta coste y memoria; no equivale al número de árboles. |
| `learning_rate=0.1` | Reduce la contribución de cada ronda. Menor valor suele necesitar más rondas. | No garantiza mejora y debe evaluarse junto con el número de rondas. |
| `eval_metric='logloss'` | Selecciona pérdida logarítmica para evaluación. Penaliza probabilidades erróneas, especialmente las seguras. | No cambia automáticamente la métrica de selección del ejemplo ni muestra evaluación sin conjunto de evaluación configurado. |
| `num_boost_round=200` en `xgb.train` | Número de rondas de boosting. Más rondas cuestan más y pueden sobreajustar. | Se pasa a `train`, no al diccionario de parámetros. |
| `n_estimators=200` escrito dentro del diccionario | Nombre habitual para número de estimadores en la interfaz estilo scikit-learn. | **Sintaxis Python inválida** dentro de ese diccionario: el `try` no captura errores de compilación. No se puede afirmar que la celda entrene. |
| `> 0.5` y `.astype(int)` | Convierte probabilidades en clases 0/1 con umbral estricto: exactamente 0,5 se convierte en 0. Cambiarlo altera sensibilidad y falsos positivos. | El umbral debe decidirse según costes y validación; accuracy no explica todo. |

Como referencia de sintaxis actual, no como modificación del cuaderno:

```python
params = {'objective': 'binary:logistic', 'tree_method': 'hist',
          'device': 'cuda', 'max_depth': 6, 'learning_rate': 0.1,
          'eval_metric': 'logloss'}
# xgb.train(params, dtrain, num_boost_round=200)
```

Necesita una instalación XGBoost compatible con CUDA, datos preparados y una versión que admita `device`; no se ha probado aquí.

### Límites verificables y cómo leer los tiempos

1. **Logística:** CPU cronometra solo `fit`, GPU incluye construcción y `fit`; conversiones previas y predicciones quedan fuera. Es una sola ejecución. La sección no escala.
2. **Random Forest:** 200 árboles frente a 300; se presentan accuracies, no cronometraje equivalente. La búsqueda posterior usa una sola validación.
3. **KNN:** el import de cuML sobrescribe al de scikit-learn; ninguna etiqueta demuestra una comparación CPU real. Además se mide ajuste, no predicción.
4. **K-Means:** CPU fija diez reinicios y GPU no; solo GPU convierte a `float32`; tampoco se cronometra lo mismo exactamente. La semilla de generación no es la del modelo.
5. **Pipeline y UMAP:** el primero se ajusta sobre todos los datos sin prueba; la segunda es una representación exploratoria, no una puntuación de generalización.
6. **XGBoost:** sintaxis inválida, `gpu_hist` legado y ningún resultado ejecutable demostrable desde esa celda tal cual.
7. **CUDA y medición:** las operaciones GPU pueden ser asíncronas. Sin sincronizar apropiadamente antes y después del tramo medido, un reloj de CPU puede no recoger todo el trabajo; una operación posterior puede sincronizarlo. Incluso con sincronización, iguala qué se mide y separa ajuste, predicción y transferencias. Calienta, repite, informa de distribución, calidad, tipos, datos, hardware, hilos y versiones. Una GPU puede perder en datasets pequeños por costes fijos.
8. La lectura estática y las salidas guardadas no prueban ejecución actual, GPU disponible ni resultados reproducibles. Ninguna celda ni parámetro se ha corregido desde esta guía.

## Fuentes para contrastar

- [Código de PyCaret 3.3.2: regresión y firmas](https://github.com/pycaret/pycaret/blob/3.3.2/pycaret/regression/oop.py) y [clasificación](https://github.com/pycaret/pycaret/blob/3.3.2/pycaret/classification/oop.py). Los valores de la referencia histórica se contrastaron también con las firmas instaladas 3.3.2; otras versiones pueden variar.
- scikit-learn: [`train_test_split`](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html), [`StandardScaler`](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html), [logística](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html), [Random Forest](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html), [KNN](https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.KNeighborsClassifier.html) y [K-Means](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html).
- NVIDIA: [API cuML](https://docs.rapids.ai/api/cuml/stable/api/), [logística](https://docs.nvidia.com/cuml/latest/api/generated/cuml.linear_model.LogisticRegression/), [Random Forest](https://docs.nvidia.com/cuml/latest/api/generated/cuml.ensemble.RandomForestClassifier/), [K-Means](https://docs.nvidia.com/cuml/latest/api/generated/cuml.cluster.KMeans/) y [UMAP](https://docs.nvidia.com/cuml/latest/api/generated/cuml.manifold.UMAP/). Comprueba la documentación de la versión instalada.
- XGBoost: [parámetros](https://xgboost.readthedocs.io/en/stable/parameter.html), [uso de GPU](https://xgboost.readthedocs.io/en/stable/gpu/) y [cambios de la versión 2.0](https://github.com/dmlc/xgboost/blob/master/NEWS.md).
