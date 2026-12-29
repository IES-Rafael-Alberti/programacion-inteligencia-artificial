# Índice — Parte I: fundamentos de redes neuronales

Ruta de lectura de la Parte I. Los **bloques 01 a 09** forman la secuencia
canónica; el resto de documentos de esta carpeta es apoyo y lectura opcional
según lo que necesite cada quien.

## Ruta canónica

| Bloque | Contenidos | Documento |
|---|---|---|
| 01 | Del ML clásico a las redes neuronales: límites del ML clásico y qué cambia con una RNA | [`UD4_Bloque_01_Introduccion_Redes_Neuronales.md`](UD4_Bloque_01_Introduccion_Redes_Neuronales.md) |
| 02 | Qué es una red neuronal artificial: neurona, pesos y sesgo, activaciones, capas, feedforward | [`UD4_Bloque_02_Redes_Neuronales_Artificiales.md`](UD4_Bloque_02_Redes_Neuronales_Artificiales.md) |
| 03 | Representación matemática de los datos: escalares → tensores, `shape`, batches | [`UD4_Bloque_03_Representacion_Matematica_Datos.md`](UD4_Bloque_03_Representacion_Matematica_Datos.md) |
| 04 | Operaciones con tensores y redes como funciones: transformaciones, composición, profundidad | [`UD4_Bloque_04_Operaciones_Tensores_Redes_Como_Funciones.md`](UD4_Bloque_04_Operaciones_Tensores_Redes_Como_Funciones.md) |
| 05 | Activación y función de pérdida: sigmoid/ReLU/softmax, pérdidas según el tipo de problema | [`UD4_Bloque_05_Activacion_y_Funcion_de_Perdida.md`](UD4_Bloque_05_Activacion_y_Funcion_de_Perdida.md) |
| 06 | Derivadas y gradientes: la intuición detrás del aprendizaje | [`UD4_Bloque_06_Derivadas_y_Gradientes.md`](UD4_Bloque_06_Derivadas_y_Gradientes.md) |
| 07 | Gradiente descendente: algoritmo y ejemplo numérico completo | [`UD4_Bloque_07_Gradiente_Descendente.md`](UD4_Bloque_07_Gradiente_Descendente.md) |
| 08 | Backpropagation: regla de la cadena, forward y backward | [`UD4_Bloque_08_Backpropagation.md`](UD4_Bloque_08_Backpropagation.md) |
| 09 | Sobreajuste y regularización: dropout, BatchNorm, early stopping, L1/L2 | [`UD4_Bloque_09_Regularizacion_y_Generalizacion.md`](UD4_Bloque_09_Regularizacion_y_Generalizacion.md) |

## Apoyo y lectura opcional

| Documento | Qué aporta |
|---|---|
| [Bloque 01 — alternativa](UD4_Bloque_01_Introduccion_Redes_Neuronales_Alternativa.md) | Versión comparativa del bloque 01; su §1.9 «¿Cuándo NO usar redes neuronales?» es **lectura recomendada**. |
| [Bloque 05 — alternativa](UD4_Bloque_05_Activacion_y_Funcion_de_Perdida_Alternativa.md) | Tabla de elección activación + pérdida y conexión directa con el código. |
| [Backpropagation — complemento I](UD4_Bloque_08_Backpropagation-Complem-I.md) | Recorrido visual con grafo computacional y conexión con código PyTorch. |
| [Backpropagation — complemento II](UD4_Bloque_08_Backpropagation-Complem-II.md) | Reformulación (8bis) con metáfora de cocina y formulación matemática; incluye «qué NO es backpropagation». |
| [La receta de backpropagation](UD4_LaRecetaDeBackpropagation.md) | Metáfora de cocina para la regla de la cadena y el reparto del error. |
| [Preguntas y respuestas — gradiente y backprop](PreguntasRespuestas-BckProp-GradDesc.md) | Repaso en formato pregunta/respuesta. |
| [Glosario](GLOSARIO_UD4.md) | Definiciones breves con referencia al bloque correspondiente. |
| [Resumen integrado de DL aplicado](01-UD4-DeepLearningAplicado.md) | Síntesis de los bloques 01-06 en un único recorrido corto. |

## Después de la Parte I

1. [Redes recurrentes y LSTM — introducción](../Parte-II-RedesEspecializadas/RedesRecurrentes_y_LSTM_intro.md):
   solo el encuadre conceptual, como puente hacia UD6 (NLP) y UD10 (series).
2. Frameworks — orden docente **Keras primero, PyTorch después, JAX como
   apéndice**:
   [intro Keras](../../02-frameworks-deep-learning/frameworks-docs/introduccion/UD4_Intro_Keras.md) →
   [intro PyTorch](../../02-frameworks-deep-learning/frameworks-docs/introduccion/UD4_Intro_PyTorch.md) →
   [DataLoader](../../02-frameworks-deep-learning/frameworks-docs/introduccion/UD4_Intro_PyTorch_DataLoader.md) →
   [optimizadores](../../02-frameworks-deep-learning/frameworks-docs/optimizadores/OPTIMIZADORES_Teorico.md) →
   [comparativa](../../02-frameworks-deep-learning/002-Comparativa_Frameworks.md).
3. Métricas y generalización:
   [métricas en PyTorch y Keras](../../03-metricas-evaluacion/002-MetricasPytorchKeras.md) y
   [sobreajuste y subajuste](../../03-metricas-evaluacion/Underfit-Overfit_BiasVariance.md),
   con sus [notebooks](../../03-metricas-evaluacion/notebooks/).

El bloque 09 conecta directamente con el Laboratorio 1 (sobreajuste en
TensorFlow Playground) y con el Laboratorio 3 (comparación de configuraciones).
