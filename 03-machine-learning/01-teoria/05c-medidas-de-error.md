# Evaluar modelos: métricas y protocolo

Esta guía acompaña a los cuadernos de UD3 (`01-primer-clasificador-titanic.ipynb` y
`02-bloque2-scikitlearn-modelos-basicos.ipynb`). Responde a dos preguntas
distintas que suelen confundirse:

1. **Con qué número** resumo el rendimiento: las métricas.
2. **Cómo obtengo ese número sin engañarme**: el protocolo de evaluación.

La segunda pesa más que la primera. Un modelo mal evaluado con la métrica
correcta sigue siendo una conclusión falsa.

## 1. Qué significa evaluar

Evaluar es estimar cómo se comportará el modelo con datos que no ha visto. De ahí
tres reglas que valen para cualquier algoritmo, también para los que no son redes
neuronales:

- **Se mide sobre datos reservados.** El test no participa en ninguna decisión:
  ni en el preprocesado, ni en la selección de variables, ni en los
  hiperparámetros, ni en la elección de la métrica.
- **Se compara con una referencia.** `DummyClassifier` (clase más frecuente) o
  `DummyRegressor` (media o mediana). Sin esa base, un número no dice nada.
- **Se informa de la variabilidad.** Un 0,81 en un test de 180 casos no es 0,81
  exacto. Si se compara entre particiones o pliegues, hay que dar media y
  dispersión, no la mejor cifra.

## 2. Nomenclatura: el mismo concepto en dos idiomas

La traducción descuidada es la principal fuente de confusión en esta unidad.
«Precisión» en español coloquial significa «acierto», pero como métrica es otra
cosa muy distinta de *accuracy*.

| Inglés | Español | Qué mide |
|---|---|---|
| **accuracy** | **exactitud** | proporción total de aciertos |
| **precision** | **precisión** | de lo que predije como positivo, cuánto lo era |
| **recall** / sensitivity | **exhaustividad** / sensibilidad | de los positivos reales, cuántos detecté |
| specificity | especificidad | de los negativos reales, cuántos descarté bien |
| F1-score | F1 | equilibrio entre precisión y exhaustividad |

Regla práctica: en clase y en los informes, di **exactitud** para `accuracy` y
**precisión** solo para `precision`. Si se mezclan, la conclusión cambia de
significado sin que el número cambie.

## 3. Clasificación: la matriz primero

Todo sale de la matriz de confusión, con las **filas como clase real** y las
**columnas como clase predicha**:

| | Predice 0 | Predice 1 |
|---|---|---|
| **Real 0** | verdadero negativo (TN) | falso positivo (FP) |
| **Real 1** | falso negativo (FN) | verdadero positivo (TP) |

En Titanic, un falso negativo es un superviviente predicho como muerto; un falso
positivo, un muerto predicho como superviviente. No son errores intercambiables.

### Métricas que conviene conocer

| Métrica | Fórmula | Cuándo se usa |
|---|---|---|
| **Exactitud** (*accuracy*) | `(TP+TN)/total` | clases equilibradas y errores de coste parecido |
| **Precisión** | `TP/(TP+FP)` | el falso positivo es caro (marcar una compra legítima como fraude) |
| **Exhaustividad** (*recall*) | `TP/(TP+FN)` | el falso negativo es caro (no detectar una enfermedad) |
| **Especificidad** | `TN/(TN+FP)` | interesa descartar bien los negativos |
| **F1** | `2 × precisión × exhaustividad / (precisión + exhaustividad)` | resume ambas métricas con su media armónica |
| **Exactitud equilibrada** | media del *recall* por clase | hay desbalanceo y quieres que todas las clases cuenten igual |

El desbalanceo es la trampa principal: con un 90 % de negativos, un modelo que
siempre diga «negativo» tiene exactitud 0,90 y exhaustividad 0. Por eso conviene
acompañar la exactitud con exhaustividad o con la exactitud equilibrada
(`balanced_accuracy_score`).

Con más de dos clases, `classification_report` añade `support` (casos reales por
clase) y promedios:

- **macro**: media simple entre clases; todas pesan igual.
- **weighted**: ponderado por número de casos; se parece a la exactitud.
- **micro**: cuenta todos los aciertos y errores juntos; con una etiqueta por
  caso coincide con la exactitud.

Elegir el promedio también es una decisión: `macro` castiga el abandono de la
clase minoritaria, `weighted` lo esconde.

## 4. Umbral, curvas y el compromiso precisión-exhaustividad

`predict` decide con un umbral (normalmente 0,5) y las métricas anteriores se
calculan sobre esa decisión. `predict_proba` da la probabilidad estimada y
permite mover el umbral sin reentrenar.

**El compromiso** (*trade-off*): al bajar el umbral se detectan más positivos
—sube la exhaustividad— pero entran más falsos positivos —baja la precisión—.
Al subirlo, al contrario. No se puede mejorar todo a la vez; se elige según lo
que cueste cada error en el problema concreto.

Las dos curvas resumen ese recorrido:

- **Curva ROC**: tasa de verdaderos positivos frente a tasa de falsos positivos.
  Su área, **AUC**, vale 0,5 en un clasificador aleatorio y 1 en uno perfecto.
  Es cómoda y fácil de comparar, pero **optimista con desbalanceo fuerte**,
  porque la tasa de falsos positivos se diluye entre muchos negativos.
- **Curva precisión-exhaustividad (PR)**: precisión frente a exhaustividad.
  La **precisión promedio** (AP) resume esa curva ponderando la precisión por
  los incrementos de exhaustividad; no equivale necesariamente al área
  calculada con trapecios. Es útil cuando la clase positiva es minoritaria.

AUC y AP no son intercambiables: dos modelos pueden tener la misma AUC y un AP
muy distinto. Si la clase positiva es rara, informa AP; si el problema está
equilibrado y quieres una medida global, AUC es razonable.

### Calibrar probabilidades: ¿qué significa un 80 %?

Si el modelo asigna alrededor de un **80 % de probabilidad de retraso** a un
grupo de vuelos, esperaríamos que aproximadamente **8 de cada 10** se retrasaran.
Si solo se retrasan 5 de cada 10, el modelo sobreestima el riesgo en ese grupo.
La calibración compara probabilidades con frecuencias observadas, no garantiza
el desenlace de un vuelo concreto.

- **Ordenar** responde a «¿qué vuelos tienen más riesgo?». El ROC-AUC mide la
  capacidad de distinguir unos casos de otros a partir de sus puntuaciones.
- **Calibrar** responde a «¿es fiable ese 80 %?». Un modelo puede ordenar bien
  y aun así dar probabilidades demasiado altas.
- **Elegir un umbral** responde a «¿a partir de qué riesgo lanzamos un aviso?».
  Cambiar el umbral no corrige las probabilidades.

**Cómo comprobarlo.** Agrupa las predicciones por rangos y compara, para cada
grupo, la probabilidad media predicha con la fracción de positivos observada.
En un **diagrama de calibración**, una curva cerca de la diagonal indica
concordancia. Revisa cuántos casos hay en cada rango: con pocos ejemplos, la
frecuencia observada puede fluctuar mucho. La **puntuación de Brier** (media del
error cuadrático entre la probabilidad y la etiqueta 0/1) complementa el gráfico;
cuanto menor, mejor, pero no mide solo calibración.

**Cómo ajustarla.** Si hace falta, aprende una corrección en datos que el
modelo base no haya usado para entrenar, o con predicciones fuera de pliegue
dentro del conjunto de entrenamiento. Compara luego el modelo original y el
calibrado en un test que no haya intervenido en el ajuste ni en la selección.

## 5. Regresión: magnitud del error

| Métrica | Unidades | Sensible a valores extremos |
|---|---|---|
| **MAE** | las de `y` | poco |
| **MSE** | las de `y`, al cuadrado | mucho |
| **RMSE** | las de `y` | mucho |
| **R²** | adimensional | depende |
| **MAPE** | % | sí, y falla cerca de `y = 0` |

- **MAE** es el error medio «en euros»: fácil de explicar y robusto.
- **RMSE** castiga los errores grandes; para las mismas predicciones,
  `RMSE ≥ MAE`. Cuanto mayor la diferencia, más desigual es el reparto del error.
- **R²** compara con predecir siempre la media: `1` perfecto, `0` no aporta nada,
  y **puede ser negativo** si el modelo es peor que esa media. No está acotado
  a `[0, 1]`.
- **MAPE** se entiende en porcentaje, pero se dispara cuando el objetivo se
  acerca a cero y no sirve con valores negativos.

El número no cierra la evaluación. En regresión conviene mirar **los residuos**:
si se concentran todos en un mismo tipo de caso (viviendas caras, vuelos
nocturnos), el MAE global lo esconde. En Ames, el MAE se lee en dólares; RMSE
estará dominado por los pisos donde el modelo falla más.

## 6. El protocolo: así se obtiene un número honesto

### 6.1 Separar antes de tocar nada

`train_test_split` al principio, antes de imputar, escalar o codificar. Los
transformadores se ajustan solo con entrenamiento, dentro del `Pipeline`. Si el
test participa en cualquier decisión, la métrica final es optimista y ya no
sirve para decidir si el modelo vale.

### 6.2 Validación cruzada dentro del entrenamiento

El test está reservado, así que para comparar modelos o hiperparámetros se
divide **el entrenamiento** en pliegues:

- `StratifiedKFold`: mantiene la proporción de clases; es lo habitual en
  clasificación.
- `KFold`: regresión sin estructura especial.
- `GroupKFold`: cuando el mismo sujeto, paciente o película aparece en varias
  filas; si no se agrupa, el pliegue de validación comparte identidad con el de
  entrenamiento y el resultado se infla.
- `TimeSeriesSplit`: respeta el orden temporal; nunca se entrena con el futuro.

`cross_val_score` devuelve una puntuación **por pliegue**. Se informa la media
con su desviación, no el mejor pliegue. Una desviación grande indica que el
resultado depende mucho de la partición y que hay pocos datos para concluir.

### 6.3 Seleccionar no es evaluar

Si se usan los mismos pliegues para elegir hiperparámetros y para dar la nota,
la nota es optimista. Para evitarlo, **validación cruzada anidada**: pliegues
externos para estimar, internos para ajustar en cada uno. Es costoso; con
tiempo y datos limitados, la alternativa mínima es separar un conjunto de
validación dentro del entrenamiento y no tocarlo hasta el final.

### 6.4 Comparar siempre con la base

Una exactitud de 0,80 en Titanic significa poco si la referencia ya da 0,615.
La comparación con `DummyClassifier` o `DummyRegressor` es obligatoria, y también
lo es repetirla en el mismo esquema de partición que el modelo.

### 6.5 Mirar el ajuste, no solo el número

- **Curvas de aprendizaje**: error de entrenamiento y de validación frente al
  tamaño de entrenamiento. Si ambas son altas y cercanas, hay **subajuste**;
  si la de entrenamiento es muy baja y la de validación alta, **sobreajuste**.
- **Complejidad**: subir `max_depth` o `n_estimators` casi siempre mejora el
  entrenamiento; la pregunta es qué pasa en validación.
- **Diferencia train-validación**: una brecha grande avisa de que el modelo está
  memorizando; no es un problema de métrica, es de modelo.

### 6.6 El test, una vez

Al final, el modelo elegido se evalúa **una sola vez** sobre el test. Esa cifra
es la que se informa como rendimiento esperado. Si después se cambia algo
mirando el resultado, deja de ser test: se convierte en otra partición de
validación y la honestidad de la estimación se pierde.

## 7. Código mínimo

```python
from sklearn.dummy import DummyClassifier
from sklearn.metrics import (
    accuracy_score, average_precision_score, balanced_accuracy_score,
    classification_report, confusion_matrix, roc_auc_score,
    mean_absolute_error, root_mean_squared_error, r2_score,
)
from sklearn.model_selection import StratifiedKFold, cross_validate

# Clasificación: matriz y métricas sobre el test reservado
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred, zero_division=0))
print("Exactitud:", accuracy_score(y_test, y_pred))
print("Exactitud equilibrada:", balanced_accuracy_score(y_test, y_pred))

# Curvas: probabilidades, no etiquetas
prob = modelo.predict_proba(X_test)[:, 1]
print("AUC ROC:", roc_auc_score(y_test, prob))
print("AP (curva PR):", average_precision_score(y_test, prob))

# Comparar modelos dentro del entrenamiento, con pliegues estratificados
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
resultados = cross_validate(
    modelo, X_train, y_train, cv=cv,
    scoring=["accuracy", "balanced_accuracy", "f1"],
)
print({k: resultados[k] for k in ("test_accuracy", "test_balanced_accuracy", "test_f1")})

# Regresión
print("MAE:", mean_absolute_error(y_test, y_pred))
print("RMSE:", root_mean_squared_error(y_test, y_pred))
print("R2:", r2_score(y_test, y_pred))
```

`root_mean_squared_error` existe desde scikit-learn 1.4. `zero_division=0` evita
avisos cuando una clase no aparece en las predicciones. `predict_proba` requiere
un modelo que estime probabilidades; con un clasificador que no lo haga, se usa
`decision_function` y se recuerda que las puntuaciones no son probabilidades.

## 8. Errores frecuentes

- **Llamar precisión a la exactitud**, o al revés. Cambia el significado, no el número.
- **Retocar el modelo mirando el test.** Cualquier decisión tomada con `y_test`
  invalida la estimación final.
- **Ajustar el preprocesado con todos los datos** antes de separar. Es fuga.
- **Informar el mejor pliegue** en lugar de la media con su dispersión.
- **Usar solo exactitud** con clases desbalanceadas.
- **Usar solo AUC** cuando la clase positiva es rara; ahí manda AP.
- **Comparar MAE o RMSE entre problemas o escalas distintas.**
- **Leer la matriz al revés**: filas reales, columnas predichas.
- **Confundir `best_score_` de `GridSearchCV`** con el resultado en test: es la
  media de validación cruzada del entrenamiento.

## 9. Dónde se usa en el curso

- Clasificación: `01-primer-clasificador-titanic.ipynb`, sección 4.
- Regresión: bloque Ames del cuaderno de modelos básicos (MAE frente a la media).
- Selección de hiperparámetros: sección GridSearch del mismo cuaderno.
- Capstone: P1 (EDA), P2 (comparación con PyCaret) y P3 (modelo final), donde el
  protocolo de la sección 6 es parte de la calificación.
- **Deep learning:** las métricas específicas de Keras y PyTorch están en
  `04-deep-learning/01-teoria/03-metricas-evaluacion/`. Lo que cambia allí es la
  implementación y el entrenamiento; el protocolo de esta guía (reservar, comparar
  con una base, validar, informar una vez) se mantiene.
