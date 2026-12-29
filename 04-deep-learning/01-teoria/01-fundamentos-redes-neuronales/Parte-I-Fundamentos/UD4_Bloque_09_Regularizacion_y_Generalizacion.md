# Bloque 09 — Sobreajuste y regularización: entrenar redes que generalicen

## 9.1. El problema: memorizar no es aprender

Una red con suficiente capacidad puede **memorizar** el conjunto de
entrenamiento: la pérdida de entrenamiento baja, la de validación deja de
mejorar o empeora. El modelo ha aprendido el ruido, no el patrón.

Señales típicas durante el entrenamiento:

- la pérdida de **entrenamiento** sigue bajando época a época;
- la pérdida de **validación** se estanca o sube;
- la brecha entre ambas crece con el tiempo.

![Underfit, justo y overfit](../../03-metricas-evaluacion/Underfit_JustRight_Overfit.png)

El tratamiento completo de sobreajuste/subajuste y del equilibrio
sesgo/varianza está en
[sobreajuste y subajuste](../../03-metricas-evaluacion/Underfit-Overfit_BiasVariance.md)
del bloque de métricas; aquí nos centramos en las **técnicas de regularización
propias del entrenamiento de redes neuronales**.

---

## 9.2. El abanico de estrategias

Antes de tocar la red, hay tres palancas que no son técnicas de regularización
pero son lo primero que hay que mirar:

1. **Más datos** (o datos mejores): la regularización no sustituye a los datos.
2. **Un modelo más pequeño**: si la red tiene más capacidad de la que el
   problema necesita, sobreajusta con más facilidad.
3. **Una partición limpia**: validación representativa, sin fuga (lo visto en
   UD3 se aplica igual aquí).

Y las cuatro técnicas canónicas de regularización del entrenamiento:

| Técnica | Qué toca | Idea en una línea |
|---|---|---|
| L1 / L2 | los pesos | penalizar pesos grandes en la pérdida |
| Dropout | las activaciones | desactivar neuronas al azar durante el entrenamiento |
| Batch Normalization | las activaciones | re-escalar cada capa durante el entrenamiento; estabiliza y acelera |
| Early stopping | el número de épocas | parar cuando la validación deja de mejorar |

---

## 9.3. Penalización de pesos: L1 y L2

Un modelo con **pesos grandes** reacciona con intensidad a cualquier detalle
de la entrada; uno con pesos contenidos responde a los patrones generales. La
regularización añade a la pérdida un término que castiga los pesos grandes:

- **L2 (ridge)**: añade `λ · Σ w²`. Encoge los pesos hacia cero sin anularlos
  normalmente. Es la opción por defecto en redes.
- **L1 (lasso)**: añade `λ · Σ |w|`. Empuja algunos pesos exactamente a cero
  (selección implícita de características).

Con `λ = 0` no hay penalización; con `λ` enorme el modelo apenas aprende.
Como el término forma parte de la pérdida, **su gradiente se propaga igual que
el resto** en backpropagation: no hay que tocar nada del algoritmo.

Es la misma idea que ya conocéis de ridge/lasso en scikit-learn (UD3); en
frameworks se declara al construir la capa o el optimizador:

```python
# Keras: por capa
from tensorflow.keras import regularizers
layers.Dense(64, activation="relu", kernel_regularizer=regularizers.l2(1e-4))

# PyTorch: en el optimizador (weight_decay aplica L2 en cada paso)
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=1e-4)
```

En PyTorch, `weight_decay` sobre SGD reproduce L2; con optimizadores
adaptativos (Adam) se prefiere **AdamW**, que aplica la penalización de forma
desacoplada.

---

## 9.4. Dropout: desactivar neuronas al azar

Durante el **entrenamiento**, en cada pasada forward se desactiva
aleatoriamente una fracción de neuronas (típico `0.2`–`0.5`); las que quedan
trabajan normal. En **inferencia** todas las neuronas están activas y se
compensa la escala automáticamente.

Por qué ayuda:

- evita que dos neuronas se **co-adapten** a cubrirse mutuamente;
- obliga a que cada neurona sea útil con compañeras distintas en cada batch;
- puede verse como entrenar muchas redes parcialmente solapadas (un ensemble)
  y promediarlas.

```python
# Keras
model = keras.Sequential([
    layers.Dense(64, activation="relu"),
    layers.Dropout(0.3),          # solo actúa al entrenar
    layers.Dense(64, activation="relu"),
    layers.Dropout(0.3),
    layers.Dense(1, activation="sigmoid"),
])

# PyTorch
self.net = nn.Sequential(
    nn.Linear(in_features, 64), nn.ReLU(),
    nn.Dropout(0.3),
    nn.Linear(64, 64), nn.ReLU(),
    nn.Linear(64, 1),
)
# y en el bucle: modelo.train() activa dropout; modelo.eval() lo desactiva
```

Aviso práctico: en redes pequeñas, demasiado dropout produce el problema
contrario (**subajuste**). Empezad por valores suaves (0.1–0.3) y dejad que
la brecha entrenamiento/validación os diga si hay que subir.

---

## 9.5. Batch Normalization

Normaliza las **activaciones** de cada capa usando la media y varianza del
mini-batch durante el entrenamiento (media 0, varianza 1) y después las
re-escala y desplaza con dos parámetros **aprendidos** (`γ` y `β`).

Efectos observados:

- entrenamientos **más estables y rápidos**: las capas siguientes reciben
  entradas de escala predecible;
- tolera **learning rates algo mayores** sin diverger;
- un efecto regularizador leve: el ruido de las estadísticas por batch actúa
  como perturbación.

Nota honesta: la explicación clásica («corrige el *internal covariate
shift*») se discute hoy en la literatura; lo robusto son los efectos
empíricos de estabilidad, no la etiqueta con la que se describió.

```python
# Keras: convención habitual, tras la capa lineal y antes de la activación
layers.Dense(64, use_bias=False),
layers.BatchNormalization(),
layers.Activation("relu"),

# PyTorch
nn.Linear(in_features, 64),
nn.BatchNorm1d(64),
nn.ReLU(),
```

Al igual que dropout, BatchNorm se comporta distinto en entrenamiento
(estadísticas del batch) y en inferencia (medias móviles acumuladas): de ahí
la importancia de `model.train()` / `model.eval()` en PyTorch.

---

## 9.6. Early stopping: no entrenar de más

La idea más barata de todas: vigilar la pérdida de **validación** en cada
época y detener el entrenamiento cuando lleve `patience` épocas sin mejorar.
Lo importante: **conservar los pesos de la mejor época**, no los últimos.

```python
# Keras: callback al fit
early = keras.callbacks.EarlyStopping(
    monitor="val_loss", patience=5, restore_best_weights=True
)
model.fit(x_train, y_train, validation_data=(x_val, y_val),
          epochs=200, callbacks=[early])

# PyTorch: el bucle es vuestro, el patrón se escribe a mano
best_loss, best_state, bad_epochs = float("inf"), None, 0
for epoch in range(200):
    train_one_epoch(model, ...)
    val_loss = evaluate(model, x_val, y_val)
    if val_loss < best_loss:               # mejora: guardar y resetear
        best_loss, best_state, bad_epochs = val_loss, copy.deepcopy(model.state_dict()), 0
    else:                                  # sin mejora: contar y quizá parar
        bad_epochs += 1
        if bad_epochs >= patience:
            break
model.load_state_dict(best_state)
```

En Keras el bucle lo gestiona `fit()` y el callback lo corta por vosotros; en
PyTorch, al escribir el bucle a mano, también escribís la parada. Es otra
consecuencia directa del nivel de control que da cada framework.

---

## 9.7. Qué técnica elegir

Guía orientativa, no receta cerrada:

| Síntoma | Primera respuesta | Si no basta |
|---|---|---|
| La validación empieza a subir pronto | Early stopping | reducir tamaño de la red |
| La brecha es grande pero ambas curvas bajan | L2 suave (1e-4) + early stopping | dropout 0.2–0.3 |
| Entrenamiento inestable, pérdida a saltos | BatchNorm (y revisar learning rate) | bajar learning rate |
| Red grande con pocos datos | Dropout + early stopping | plantearse modelo más pequeño |

Reglas de oro:

1. Empezad por **early stopping** y una **L2 suave**: baratas y casi nunca
   estorban.
2. Añadid dropout solo si la brecha entrenamiento/validación sigue siendo
   clara.
3. Ninguna técnica sustituye a **más datos, mejor partición y un baseline
   sólido** contra el que comparar (bloque 01: ¿cuándo NO usar redes
   neuronales?).

---

## 9.8. Conexión con los laboratorios

- **Laboratorio 1 (TensorFlow Playground):** el sobreajuste se observa a ojo;
  reducid neuronas o aumentad el ruido y ved cómo cambia la frontera.
- **Laboratorio 3 (código real):** al comparar configuraciones de profundidad
  y activaciones, registrad la pérdida de entrenamiento **y** la de
  validación; una comparación sin validación no distingue memorizar de
  aprender.
- **Cuestionario:** dropout, BatchNorm y early stopping son contenido
  evaluable de este bloque.

---

## 9.9. Idea clave

> La regularización no arregla un experimento mal diseñado: acota la brecha
> entre entrenamiento y validación para que **el modelo que validáis sea el
> que sirve**, y hace que entrenar más allende el punto útil no dañe el
> resultado.

---

## 9.10. Preguntas de autoevaluación

### Opción múltiple

1. **La pérdida de entrenamiento sigue bajando pero la de validación lleva seis épocas empeorando. ¿Qué indica y cuál es la respuesta más barata?**
   - A) Subajuste; hay que añadir capas  
   - **B) Sobreajuste; early stopping conservando los pesos de la mejor época**  
   - C) Un bug del optimizador; cambiar de pérdida  
   - D) Que hay que subir el learning rate  

2. **¿Qué hace exactamente `layers.Dropout(0.3)` en Keras durante el entrenamiento?**
   - A) Elimina definitivamente el 30 % de las neuronas de la capa  
   - **B) Desactiva aleatoriamente el 30 % de las activaciones en cada pasada, solo al entrenar**  
   - C) Reduce un 30 % todos los pesos al final de cada época  
   - D) Ajusta el learning rate al 30 % del valor inicial  

3. **¿Qué aporta Batch Normalization a una red durante el entrenamiento?**
   - A) Selecciona las características más relevantes y elimina el resto  
   - **B) Normaliza las activaciones de cada capa con estadísticas del mini-batch, estabilizando y acelerando el entrenamiento**  
   - C) Impide por completo cualquier sobreajuste  
   - D) Sustituye a la función de pérdida por una media por batch  

4. **¿Por qué en PyTorch hay que llamar a `model.eval()` antes de evaluar?**
   - A) Para liberar la memoria de la GPU  
   - **B) Porque capas como Dropout y BatchNorm cambian de comportamiento entre entrenamiento e inferencia**  
   - C) Para reiniciar los pesos a la mejor época  
   - D) Es solo convención; no tiene efecto real  

### Pregunta corta

5. **Vuestro modelo alcanza 0,98 de accuracy en entrenamiento y 0,71 en validación. Nombrad dos acciones concretas, en orden, y justificad la primera.** (3-4 líneas)
