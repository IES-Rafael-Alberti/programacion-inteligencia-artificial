---
editor_options: 
  markdown: 
    wrap: 72
output: 
  pdf_document:
    toc: true
    toc_depth: 2
    number_sections: true 
    fig_caption: true
    latex_engine: xelatex
---

# Bloque 01 — Del Machine Learning clásico a las Redes Neuronales

## 1.1. Punto de partida: qué sabemos hasta ahora

En las unidades anteriores hemos trabajado con **Machine Learning clásico**, utilizando librerías como:

- pandas, seaborn, matplotlib (análisis y visualización)
- scikit-learn, cuML (modelos y métricas)
- Técnicas de validación y selección de modelos
- Despliegue básico de modelos (Streamlit, FastAPI)

Estos modelos se basan, en general, en la siguiente idea:

> Dado un conjunto de datos bien estructurados y unas características adecuadas, es posible aprender una función que relacione entradas con salidas.

Ejemplos típicos:
- Regresión lineal
- Árboles de decisión
- Random Forest
- KNN
- SVM

En muchos casos, estos modelos **funcionan muy bien** y siguen siendo la mejor opción.

---

## 1.2. Limitaciones del Machine Learning clásico

A medida que los problemas se vuelven más complejos, aparecen limitaciones claras:

![ML Clásico vs Redes Neuronales](images/01_ML_clasico_vs_RNA.png)

- Dependencia fuerte del **feature engineering manual**
- Dificultad para modelar relaciones muy no lineales
- Problemas con datos de alta dimensionalidad
- Escalabilidad limitada en algunos algoritmos
- Dificultad para trabajar con datos no estructurados

Ejemplos de situaciones problemáticas:
- Muchas variables con interacciones complejas
- Datos secuenciales (tiempo, texto)
- Datos como imágenes, audio o vídeo
- Casos donde no sabemos *a priori* qué características son relevantes

Aquí es donde empiezan a aparecer las **redes neuronales artificiales**.

---

## 1.3. Qué son las Redes Neuronales Artificiales

Una **red neuronal artificial** es un modelo matemático que:

- Está formado por **capas de unidades simples** (neuronas artificiales)
- Aplica transformaciones lineales y no lineales
- Aprende ajustando sus parámetros a partir de datos

![Arquitectura de una Red Neuronal Simple](images/03_arquitectura_RNA_simple.png)

Conceptualmente, una red neuronal es:

> Un sistema capaz de aprender una representación interna de los datos, sin necesidad de definir explícitamente todas las características a mano.

Es importante destacar algo clave:

> Las redes neuronales **no son nuevas**.  
> Existen desde hace décadas y preceden al término *Deep Learning*.

---

## 1.4. Redes neuronales ≠ Deep Learning

Aquí conviene aclarar una confusión muy habitual.

![Redes Neuronales vs Deep Learning](images/02_RNA_vs_DeepLearning.png)

### Redes neuronales artificiales
- Incluyen:
  - Perceptrón
  - Perceptrón multicapa (MLP)
  - Redes feedforward clásicas
- Pueden tener pocas capas
- Funcionan con datasets relativamente pequeños
- Se entrenan con gradiente descendente y backpropagation

### Deep Learning
- Es un **subconjunto** de las redes neuronales
- Se caracteriza por:
  - Muchas capas (profundidad)
  - Uso intensivo de tensores
  - Grandes volúmenes de datos
  - Hardware especializado (GPU)
- Incluye arquitecturas específicas:
  - CNN
  - RNN
  - LSTM / GRU
  - Transformers

En esta unidad empezamos por **las bases comunes**, que son las mismas para todas ellas.

---

## 1.5. Qué cambia respecto al ML clásico

Cuando pasamos de ML clásico a redes neuronales, cambian varias cosas importantes:

![Características Manuales vs Aprendidas](images/05_caracteristicas_manual_vs_aprendidas.png)

### 1.5.1. Representación de los datos
- Los datos dejan de verse solo como tablas
- Se trabajan como **vectores, matrices y tensores**
- El modelo aprende transformaciones internas de esos datos

### 1.5.2. Aprendizaje de características
- En ML clásico, las características se diseñan manualmente
- En redes neuronales, el modelo aprende representaciones intermedias

### 1.5.3. Entrenamiento
- El entrenamiento se basa en:
  - Función de pérdida
  - Derivadas
  - Gradiente descendente
- Es un proceso iterativo y continuo

![Proceso de Entrenamiento](images/04_proceso_entrenamiento.png)

### 1.5.4. Interpretabilidad
- Los modelos suelen ser menos explicables
- A cambio, pueden modelar relaciones más complejas

---

## 1.6. Qué papel juegan las matemáticas

Las matemáticas en redes neuronales **no son un fin en sí mismas**.

Se utilizan porque:
- Permiten representar datos complejos de forma uniforme
- Hacen posible optimizar modelos automáticamente
- Permiten entrenar modelos con millones de parámetros

En esta unidad:
- No se busca memorizar fórmulas
- Se busca **entender el significado** de:
  - vectores
  - matrices
  - tensores
  - gradientes
  - derivadas
  - backpropagation

La intuición es más importante que el formalismo.

---

## 1.7. Qué veremos en esta unidad (UD4)

En esta unidad vamos a:

- Entender qué es una red neuronal y cómo funciona
- Comprender la base matemática necesaria para entrenarlas
- Construir redes neuronales sencillas
- Compararlas con modelos de ML clásico
- Entender cuándo aportan valor y cuándo no
- Detectar el sobreajuste y combatirlo con regularización

Y **no** vamos a:
- Entrar en demostraciones matemáticas formales
- Profundizar todavía en arquitecturas avanzadas
- Sustituir el ML clásico por redes neuronales sin criterio

---

## 1.8. Relación con las siguientes unidades

Este bloque sienta las bases para:

- Deep Learning con Keras y PyTorch (bloque 09 y la parte de frameworks de esta misma unidad)
- Redes convolucionales y visión: `08-vision-xai/`
- Redes recurrentes y modelos secuenciales: Parte II de la teoría, con continuación en `06-llm-agentes/` y `10-series-temporales/`
- Transformers y modelos de lenguaje: `06-llm-agentes/`
- Uso de GPU y aceleradores: `09-gpu-avanzado/`

---

## 1.9. Idea clave para el alumno

> Las redes neuronales no sustituyen al Machine Learning clásico.  
> Lo amplían.

Saber **cuándo usar cada enfoque** es una de las competencias más importantes en Inteligencia Artificial.

---

## 1.10. ¿Cuándo NO usar redes neuronales?

Saber cuándo **no** usar una red neuronal es tan profesional como saber
entrenarla. El ML clásico sigue siendo la mejor opción cuando:

| Situación | Por qué | Alternativa razonable |
|---|---|---|
| Pocos datos (cientos o pocos miles de filas) | Una RNA necesita muchos ejemplos para aprender representaciones; con pocos, tiende a memorizar | Regresión, árboles, KNN, SVM |
| Datos tabulares con relaciones simples | En tabular, modelos como Random Forest o gradient boosting bien ajustados son difíciles de superar con redes densas | scikit-learn, XGBoost |
| Hay que explicar las decisiones | Los pesos de una RNA no se explican solos ante un negocio o un cliente | Regresión lineal, árboles de decisión |
| El tiempo o los recursos son limitados | Entrenar y afinar una RNA cuesta más que ajustar un modelo clásico | Modelos ligeros, AutoML |
| Un modelo simple ya resuelve el problema | Si un baseline llega a la métrica necesaria, la RNA añade coste sin valor añadido | Empezar siempre por el baseline |

> Regla práctica: **empieza por el modelo más simple que pueda funcionar** —
> lo que ya sabéis de UD3 — y pasa a redes neuronales cuando el problema lo
> pida: datos abundantes, relaciones complejas o representaciones que la
> ingeniería manual de características no alcanza.

---

## 1.11. Desde la teoría a la práctica

Una vez tengas clara la motivación detrás de las redes neuronales, estará bien que veas cómo se usan en la práctica.

👉 **Primera implementación práctica**: [Red Neuronal Binaria con Keras (Fashion MNIST)](../../../02-ejemplos/frameworks/notebooks/redes-neuronales/keras/UD4_01_Red_Neuronal_Keras_Binaria_FashionMNIST.ipynb)

---

## 1.12. Preguntas de autoevaluación

### Opción múltiple

1. **¿Cuál es la principal limitación del Machine Learning clásico que motiva el uso de redes neuronales?**
   - A) Es demasiado rápido  
   - **B) Requiere ingeniería manual de características**  
   - C) No usa derivadas  
   - D) Solo funciona con datos numéricos

2. **¿Qué característica NO es típica del Deep Learning?**
   - A) Múltiples capas ocultas  
   - B) Grandes volúmenes de datos  
   - **C) Ingeniería manual exhaustiva de características**  
   - D) Uso de GPUs

3. **¿Cuál es la diferencia fundamental entre el aprendizaje automático clásico y una red neuronal en términos de extracción de características?**
   - A) El ML clásico usa más datos  
   - **B) La RNA las aprende automáticamente; el ML clásico las requiere definidas manualmente**  
   - C) La RNA es más lenta  
   - D) El ML clásico es más moderno

4. **¿Cuál de estas situaciones favorece claramente el ML clásico frente a una red neuronal?**
   - A) Millones de imágenes sin etiquetar  
   - **B) Un dataset tabular pequeño que además hay que explicar al cliente**  
   - C) Texto con dependencias a largo plazo  
   - D) Señales cuya representación útil no se conoce de antemano

### Pregunta corta

5. **¿Por qué es importante que una red neuronal tenga capas ocultas?** (2-3 líneas)