# Herramientas reales de Ciencia de Datos y Machine Learning

## Guía para la especialización de IA y Big Data

### Resumen ejecutivo

El stack real no es una herramienta aislada, sino una combinación:

> **Python + SQL + Git + Jupyter/VS Code + datos en cloud o lakehouse + scikit-learn o PyTorch + Docker + una plataforma MLOps/BI.**

La elección cambia según el tamaño de la empresa, el sector, el volumen de datos y la disciplina científica.

## 1. Stack habitual en empresas

| Capa | Herramientas frecuentes | Uso habitual |
|---|---|---|
| Lenguajes | **Python, SQL**; R en casos estadísticos | Análisis, automatización, ML y consulta de datos |
| Entorno | **VS Code, Jupyter/JupyterLab, PyCharm** | Exploración y prototipado |
| Datos | PostgreSQL, SQL Server, Oracle, Snowflake, BigQuery, Databricks | Almacenamiento y analítica |
| Procesamiento | pandas, NumPy, **Spark/PySpark**, Polars | Limpieza, transformación y datos distribuidos |
| ML clásico | **scikit-learn, XGBoost, LightGBM, CatBoost** | Fraude, riesgo, demanda, churn y scoring |
| Deep learning | **PyTorch, TensorFlow/Keras, Hugging Face** | Visión, NLP, recomendadores y modelos generativos |
| MLOps | **MLflow**, SageMaker, Vertex AI, Azure ML, Databricks | Tracking, registro, evaluación y despliegue |
| Infraestructura | **Docker, Kubernetes**, FastAPI, CI/CD | Producción y escalabilidad |
| Comunicación | Power BI, Tableau, Looker, Excel | Dashboards y toma de decisiones |

### Qué ocurre en la práctica

- **Python y SQL** son la combinación transversal dominante.
- El ML clásico sigue siendo central: muchos problemas empresariales son datos tabulares y se resuelven con regresión, árboles o boosting.
- Jupyter se utiliza para explorar y experimentar, pero el código productivo termina en repositorios, pruebas, pipelines y CI/CD.
- Las empresas pequeñas suelen preferir servicios cloud gestionados para reducir el coste operativo.
- Kubernetes y Kubeflow son relevantes en organizaciones grandes, pero no son obligatorios para todos los proyectos.

Un flujo empresarial típico es:

1. Datos en una base relacional, warehouse o lakehouse.
2. Transformación con SQL, dbt, Spark o herramientas nativas de la plataforma.
3. Exploración en Jupyter, Databricks o un IDE.
4. Modelado con scikit-learn/XGBoost o PyTorch/TensorFlow.
5. Seguimiento y registro con MLflow o una plataforma cloud.
6. Despliegue mediante batch, API, streaming o servicio gestionado.
7. Exposición de resultados en Power BI, Tableau o una aplicación interna.

## 2. Stack habitual en investigación

| Área | Herramientas habituales |
|---|---|
| Lenguajes | **Python y R**; Julia, MATLAB, C++ y Fortran según disciplina |
| Estadística | R/tidyverse, ggplot2, Stan, brms, PyMC |
| Datos científicos | NumPy, SciPy, pandas, xarray, Bioconductor |
| ML | scikit-learn, XGBoost, PyTorch, TensorFlow |
| Deep learning | **PyTorch**, Hugging Face, JAX |
| Entornos | Jupyter, JupyterLab, R Markdown, Quarto |
| Dependencias | Conda/Mamba, `venv`, Poetry, `uv`, `renv` |
| HPC/GPU | Linux, Slurm, CUDA, MPI, Apptainer/Singularity |
| Workflows | Snakemake, Nextflow, CWL, WDL |
| Publicación | GitHub/GitLab, Zenodo, OSF, Figshare |
| Seguimiento | MLflow, Weights & Biases, TensorBoard, DVC |

### Diferencias con la empresa

En investigación pesan especialmente:

- reproducibilidad;
- publicación del código y los datos;
- versiones exactas de dependencias;
- semillas aleatorias y configuración;
- uso de clústeres y GPU;
- metadatos, DOI y principios FAIR.

Un notebook por sí solo **no garantiza reproducibilidad**. También hay que conservar el entorno, los datos, los parámetros, las versiones, las semillas y el workflow completo.

## 3. Qué conviene aprender primero

### Base transversal

1. Python.
2. SQL.
3. Git y GitHub/GitLab.
4. Jupyter y VS Code.
5. NumPy, pandas y SciPy.
6. scikit-learn.
7. PyTorch.
8. Docker.
9. Una nube: AWS, Azure o Google Cloud.
10. MLflow o una plataforma MLOps equivalente.

### Herramientas que dependen del contexto

- **R**: muy fuerte en bioestadística, epidemiología, ciencias sociales y estadística.
- **Spark/PySpark**: cuando el volumen de datos exige procesamiento distribuido.
- **Databricks, Snowflake o BigQuery**: según la arquitectura de datos de la organización.
- **TensorFlow/Keras**: todavía importante en producción, ecosistemas Google/TPU y sistemas existentes.
- **Julia**: muy útil en simulación, optimización, ecuaciones diferenciales y HPC, pero menos transversal.
- **JAX**: relevante en investigación numérica y aceleradores, todavía más especializado.
- **Hugging Face**: cada vez más importante para modelos preentrenados y fine-tuning.

LangChain, bases vectoriales, AutoML y herramientas de agentes tienen visibilidad creciente, pero no sustituyen todavía al stack fundamental. Conviene aprenderlas después de dominar datos, evaluación, despliegue y operación.

## 4. Cómo interpretar las cifras de adopción

No existe una encuesta única que mida todo el mercado. Conviene distinguir:

- **Popularidad comunitaria**: encuestas como Stack Overflow.
- **Uso profesional**: informes de Anaconda, JetBrains o comunidades MLOps.
- **Telemetría de una plataforma**: informes de Databricks, AWS, Azure o Google Cloud.
- **Uso académico**: publicaciones, repositorios, políticas editoriales y prácticas de reproducibilidad.

Por ejemplo, que una herramienta aparezca mucho en GitHub o en una encuesta no significa que sea la opción dominante en producción. Las empresas también mantienen sistemas antiguos, herramientas propietarias y arquitecturas híbridas que no siempre son visibles públicamente.

## 5. Fuentes consultadas

- [Stack Overflow Developer Survey 2025](https://survey.stackoverflow.co/2025/technology)
- [Anaconda: State of Data Science 2024](https://www.anaconda.com/blog/state-of-data-science-2024-key-findings)
- [JetBrains: The State of Data Science 2024](https://blog.jetbrains.com/pycharm/2024/12/the-state-of-data-science/)
- [GitHub Octoverse 2024](https://github.blog/news-insights/octoverse/octoverse-2024/)
- [Apache Airflow Survey 2024](https://airflow.apache.org/blog/airflow-survey-2024/)
- [CNCF Cloud Native Survey](https://www.cncf.io/reports/cncf-annual-survey-2024)
- [Reproducibility in Machine Learning Research](https://arxiv.org/html/2406.14325v3)
- [State of Data + AI de Databricks](https://www.databricks.com/discover/state-of-data-ai)

## Idea clave para el alumnado

La empleabilidad no depende de memorizar una lista interminable de herramientas. Depende de comprender el ciclo completo:

> **datos → análisis → modelo → evaluación → despliegue → monitorización → reproducibilidad**

Las herramientas cambian; ese ciclo permanece.
