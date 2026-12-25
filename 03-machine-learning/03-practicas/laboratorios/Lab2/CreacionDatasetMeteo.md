# 🧪 Proyecto de Creación de Dataset Meteorológico

## 🌍 Introducción

Esta tarea consiste en construir un pequeño sistema de predicción de temperatura utilizando datos reales de meteorología. A partir de fuentes abiertas como **Open-Meteo**, **AEMET** u otras similares, extraerás datos atmosféricos como temperatura, humedad, viento, etc., los analizarás y entrenarás un modelo que permita predecir la temperatura a partir de algunas de estas variables.

Se trata de un proceso completo: desde la descarga y limpieza de los datos hasta su visualización, modelado y (si es posible) el despliegue del sistema como API. Esto simula un flujo real en proyectos de ciencia de datos o analítica predictiva.

> **Para qué sirve esta actividad:** es una actividad **opcional de recuperación o mejora**, no un laboratorio más del recorrido ordinario (la creación de datasets ya se practicó con Lab1 y el cuaderno de vuelos y meteorología). Quien la entregue **completa, con la ampliación de clustering**, acredita los criterios de evaluación de RA2 que le falten, con la evidencia correspondiente en la rúbrica de datasets y en la propia ampliación; **no añade puntos extra sobre otras tareas**. Si se usa para recuperar, se hace **individualmente**.

---

## 🧠 ¿Qué aprenderás?

- Cómo automatizar la obtención de datos meteorológicos reales
- Cómo preparar esos datos para su análisis y modelado
- Qué significa **predecir** una variable numérica (regresión)
- Qué es un **modelo de aprendizaje automático** y cómo se entrena
- Cómo **guardar y reutilizar** un modelo entrenado
- Qué es una **API de predicción** y por qué es útil

---

## 🧪 Qué se espera que hagas

1. **Obtención de datos**: usando APIs como Open-Meteo, WeatherAPI, AEMET CSV, etc.
2. **Visualización exploratoria**: gráficas para observar la evolución de temperatura, correlaciones, etc.
3. **Preparación**: crear variables útiles como hora, día, eliminar errores, completar datos si es necesario.
4. **Modelado**: elegir y entrenar un modelo con al menos dos variables predictoras.
5. **Comparación**: repetir usando más variables, comparar resultados.
6. **Guardar modelo**: usa `joblib` para guardarlo como `modelo_entrenado.pkl`.
7. **Desplegar** (si puedes): expón una API `/predict` con FastAPI que reciba `humedad`, `viento`, etc. y devuelva la temperatura esperada.

---

## 🧩 Ampliación opcional: tipificar los días con clustering

Una vez construido el modelo, puedes ir un paso más allá: en lugar de predecir, **describir**. La referencia es la lectura `05k` de clustering y el cuaderno comparativo `17`.

1. **Escala primero** las variables meteorológicas (temperatura, humedad, viento…). Sin escalado, la variable con mayor rango domina las distancias y los grupos salen dibujados por ella sola.
2. **Agrupa los días con K-means** y elige `k` con la **silueta media**, probando varios valores (como se hace en el cuaderno 17).
3. **Interpreta los grupos**: calcula la media de cada variable dentro de cada clúster y ponle a cada grupo un nombre con sentido («días de bochorno», «frentes húmedos»…). Un agrupamiento que no se puede describir no sirve de nada.
4. **Opcional**: usa el clúster como una característica más del modelo de temperatura y compara con el modelo anterior. Si lo haces, ajusta el clustering **solo con los datos de entrenamiento** y asigna el grupo al resto, como con cualquier transformación del pipeline (si ajustas con todos los datos, la validación queda contaminada).

En la plantilla de entrega, la ampliación se documenta en su apartado: el `k` elegido y por qué, la descripción de los grupos y, si la probaste, si el clúster mejoró o no la predicción.

---

## 🛠️ Entorno

No necesitas el repositorio del módulo ni un entorno preparado por el profesor. Crea tu propio entorno (venv, conda o uv), instala lo que uses —`pandas`, `requests`, `scikit-learn`, `joblib` y, si montas la API, `fastapi` con `uvicorn`— y declara las dependencias en el proyecto para que otra persona pueda ejecutarlo.

---

## 📚 Recursos útiles

- Open-Meteo API: https://open-meteo.com/
- AEMET datos abiertos: https://datosclima.aemet.es/
- Pandas, seaborn, matplotlib para análisis y visualización
- Scikit-learn, cuML, XGBoost o LightGBM para modelos
- FastAPI y Uvicorn para servir el modelo

---

## ✍️ Recomendaciones

- Empieza con pocas variables (ej. humedad + viento) y entrena un modelo simple
- Evalúa con MSE, MAE o R2 para saber si el modelo funciona
- Si tienes GPU, prueba cuML
- Usa Git si quieres llevar registro del avance

---

¿Preparado para predecir el tiempo? ☁️🌡️

