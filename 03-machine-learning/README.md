# 03 - Machine Learning

## Propósito

Unidad dedicada al aprendizaje automático clásico con scikit-learn y CuML. Cubre el pipeline completo de ML: preparación de datos, selección de modelos, entrenamiento, evaluación, feature stores, y creación de datasets. Trabaja los RA/CE de modelado predictivo, clasificación y regresión.

## Estructura

### Teoría (`01-teoria/`)
Guías de ML con scikit-learn y CuML (capítulos 00-04), preparación de datos, creación de datasets, despliegue con Streamlit/FastAPI, Pixi y feature stores con Hopsworks.

- `05b-primeros-clasificadores.md` — referencia base y regresión logística, con interpretación y límites.

### Ejemplos (`02-ejemplos/`)
- `01-bloque1-pandas-eda-visualizacion.ipynb` — Repaso Pandas, EDA y visualización
- `02-bloque2-scikitlearn-modelos-basicos.ipynb` — CRISP-DM con Titanic (clasificación, CSV incluido) y Ames (regresión, `train.csv` de Kaggle por separado). Ejecuta la celda de preparación y el bloque que vayas a trabajar con el entorno `ud3`.
- `03-bloque3-pycaret-modelado-automatico.ipynb` — Repaso PyCaret
- `04-cuml-vs-sklearn-demo.ipynb` — Comparativa CuML vs Scikit-Learn
- `05-hopsworks-feature-store.ipynb` — Feature Store con Hopsworks
- `06-openmeteo-clima.ipynb` — Demo OpenMeteo
- `07-fastapi-servidor-clima.ipynb` — Servidor FastAPI
- `08-construir-dataset-vuelos-meteo.ipynb` — Práctica de unión y validación de datos. Usa los dos CSV incluidos en [`datos-vuelos-meteo/`](02-ejemplos/datos-vuelos-meteo/README.md) y no requiere conectarse a Internet.
- `fastapi/` — Ejemplo FastAPI con Docker
- `streamlit/` — Ejemplo Streamlit
- `scripts/` — Scripts auxiliares

### Prácticas (`03-practicas/`)
- `01-primer-clasificador-titanic.ipynb` y `01-primer-clasificador-LEEME.md` — primera clasificación CPU, con CSV local, separación y pipeline.
- `actividades/` — EDA-clasificación (Titanic, Ames Housing, California)
- `laboratorios/Lab1/` — Creación de dataset de películas (TheMovieDB)
- `laboratorios/Lab2/` — Creación de dataset meteorológico (OpenMeteo, AEMET)
- `laboratorios/Lab3/` — Creación de dataset propio (Big Data)
- [Proyecto integrador de películas](03-practicas/midterm-capstone/Peliculas/00-CapstonePeliculas.md) — Predicción de valoraciones con MovieLens 32M
- `tarea07/` — Actividad Bank Marketing (ampliada)
- `tarea08/` — Actividad Bank Marketing (estándar)

### Evaluación (`04-evaluacion/`)
- Cuestionario GIFT de Bank Marketing
- Rúbrica de datasets (Lab1)
- Rúbrica del proyecto de películas: incluida en el enunciado de la plantilla del centro

### Recursos (`05-recursos/`)
- `datos/` — Datasets (bank marketing, titanic, housing)
- Modelos entrenados (.joblib, .pkl)

### Archivo (`90-archivo/`)
Material original en formato Office/HTML/PDF que se ha migrado a markdown.

### Profesor (`99-profesor/`)
Soluciones y material docente separado del flujo público.
