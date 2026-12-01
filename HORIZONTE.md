# Horizonte — Programación de Inteligencia Artificial

**Actualizado:** 01/12/2026.

Este fichero es la vista rápida: qué está dado, qué toca ya y qué queda lejos. El detalle está en [ESTADO_ACTUAL_Y_PENDIENTES.md](ESTADO_ACTUAL_Y_PENDIENTES.md); el avance real se anota en `../00-dia-a-dia/DIARIO-2026-11.md`. [NOTAS_PROXIMA_SESION.md](NOTAS_PROXIMA_SESION.md) conserva una sesión de octubre.

## 1. Visto

**UD1 — Fundamentos de Python. Cerrada.** Python, R como complemento, NumPy y EDA. Guiones en [01-fundamentos-python/99-profesor/](01-fundamentos-python/99-profesor/).

**UD2 — Tratamiento de datos. Cerrada.** pandas, Matplotlib, Seaborn y Plotly, EDA guiado, Polars y DuckDB. Guiones en [02-tratamiento-datos/99-profesor/](02-tratamiento-datos/99-profesor/).

**UD3 — Machine Learning. En curso.** Se vieron CRISP-DM con Titanic y Ames, y la unión de vuelos con meteorología. El profesor confirma que se ejecutó el 09, se vio el 10 y se hizo la demo de fuga del 13. El 30/11 se terminó la sesión de 3 h: Lab1 presentado, guías de datasets, 05d y 05f, y cuadernos 11/12 vistos; no consta la ejecución por parejas.

## 2. Inmediato

**Próximas sesiones (1–2/12, guiones redactados):**

- **Martes (2 h):** `03-machine-learning/99-profesor/10-GUION_AUTOML_PYCARET_Y_CUML.md`; 03, PyCaret aislado con Ames local (ZIP o `train.csv`); 04, tramo CPU comprobado. GPU condicionada a verificación de RAPIDS.
- **Miércoles (2 h):** `03-machine-learning/99-profesor/11-GUION_OPENMETEO_HOPSWORKS_FASTAPI.md`; 06→05→07, obtención y servicio de datos; ensayo técnico pendiente.

Los cuadernos 09, 10 y 13 quedan para repaso. El guion del lunes queda como referencia de la sesión impartida.

**Repositorio del alumnado (`31ff9d8f`):** disponibles la ruta 05f, la comparativa AutoML, el cuaderno 13 y el enunciado 10–13. La ruta enlaza al 13 en el repositorio y remite a Moodle para el 10. Los guiones y la planificación quedan en el repositorio docente.

**Lab1 Películas:** presentado; el 25/11 aún no había arrancado oficialmente en clase. Parte del alumnado ya trabajaba por su cuenta. Guion 08 disponible si se retoma; falta confirmar el avance de las parejas.

**Ensayo docente de Lab1 (30/11):** primer cruce real completado; queda revisar coincidencias por título antes de dar por bueno el CSV. Evidencia en `ESTADO_ACTUAL_Y_PENDIENTES.md`.

**Recursos disponibles de la continuación del 25/11:**

- **Tarea en Moodle:** «Cuadernos 10–13: ejecución y conclusiones» (504246). Un ZIP con los cuatro cuadernos ejecutados y `conclusiones.md`; sobre 10 y con hoja de calificaciones sin conexión. Falta fijar el plazo.

- **11 — [Codificación y escalado](03-machine-learning/02-ejemplos/11-codificacion-y-escalado.ipynb):** one-hot, ordinal, frecuencia, codificación por objetivo y comparación de escaladores con un valor extremo. Embeddings como adelanto de UD4.
- **12 — [Clases desbalanceadas](03-machine-learning/02-ejemplos/12-clases-desbalanceadas.ipynb):** comparar el modelo sin ponderar con pesos de clase, submuestreo y sobremuestreo solo en entrenamiento.
- **Vuelos:** el cuaderno 09 ya se ejecutó; tiene un glosario y un antes/después con tres horas para repasar.
- **Uso en clase:** trabajo autónomo con explicación integrada en los cuadernos, sin exposición previa larga. Para responder dudas, usar el [FAQ docente](03-machine-learning/99-profesor/FAQ_CODIFICACION_ESCALADO_DESBALANCEO.md).
- **Demostración ya realizada — [13: Fuga con vuelos reales](03-machine-learning/02-ejemplos/13-fuga-de-datos-vuelos.ipynb):** disponible en Moodle → UD03 → Ejemplos → `02-ejemplos`; usa el CSV de vuelos ya publicado. La ejecución individual forma parte de la tarea 10–13.
- **Guiones:** no hay un guion específico para la continuación. Conservar el 07 como referencia del plan anterior; recurrir al 08 si procede retomar Lab1, después de confirmar dónde quedaron las parejas.

**Plan original del martes 24/11 (120 min; no equivale a avance impartido):** 40 min de métricas e ingeniería de características y 80 min de Lab1 Películas.

1. **0–40:** `03-machine-learning/99-profesor/07-GUION_METRICAS_E_INGENIERIA_VUELOS.md` — pocas métricas, fuga de información y una transformación temporal. Abrir `03-machine-learning/01-teoria/05c-medidas-de-error.md` y `03-machine-learning/02-ejemplos/09-ingenieria-caracteristicas-vuelos.ipynb` (§1–5). `05d-ingenieria-de-caracteristicas.md` es apoyo.
2. **40–120:** `03-machine-learning/99-profesor/08-GUION_ARRANQUE_LAB1_PELICULAS.md` — trabajo por parejas con el ZIP de Moodle. Si fallan las claves o la red, no detener a toda la clase ni dar por ejecutadas las consultas.

Los guiones 04–06 del lunes 23/11 quedan como referencia; no confundirlos con los cuadernos 03–07 pendientes. Selección de variables (05e y cuaderno 10) queda como consulta. Las métricas se retomarán con más amplitud al llegar a Deep Learning. No cambian actividades ni entregas.
- **Antes de clase:** descargar del correo y archivar las presentaciones de la actividad de motores; siguen sin descargar ni corregir.

## 3. Después, dentro de UD3

- **Comparativa AutoML (otra sesión, sin fecha):** PyCaret, FLAML, scikit-learn + Optuna y AutoGluon con el mismo caso de regresión. [Ejemplo y criterios de elección](03-machine-learning/02-ejemplos/automl-comparativa/README.md); guion docente `03-machine-learning/99-profesor/12-GUION_COMPARAR_APIS_AUTOML.md`. Referencia, PyCaret y FLAML probados sin red; Optuna y AutoGluon pendientes de entorno y ejecución. No sustituye la sesión del martes.
- Modelado automático con PyCaret: [03-bloque3-pycaret-modelado-automatico.ipynb](03-machine-learning/02-ejemplos/03-bloque3-pycaret-modelado-automatico.ipynb)
- **Continuación de PyCaret (sin fecha):** clasificación con Bank Marketing, [guía 05g](03-machine-learning/01-teoria/05g-clasificacion-bank-marketing-pycaret.md) y `03-machine-learning/02-ejemplos/14-pycaret-clasificacion-bank-marketing.ipynb`. Ejemplo no evaluable; no sustituye las prácticas existentes ni se añade a la sesión de Ames.
- **Preparación docente a partir del 2/12:** convertir en cuadernos los esbozos de `03-machine-learning/99-profesor/15-ESBOZOS_HUECOS_SCIKIT_LEARN.md`, empezando por pipelines y preprocesado; después, selección de modelos, clustering y PCA. Scikit-learn para ver el mecanismo; PyCaret como contraste. Sin fecha de impartición; decidir si hacen falta apuntes separados al concretar cada cuaderno.
- GPU frente a CPU con cuML: [04-cuml-vs-sklearn-demo.ipynb](03-machine-learning/02-ejemplos/04-cuml-vs-sklearn-demo.ipynb)
- Preparación de datos y marco CRISP-DM: [05-preparacion-datos-ml.md](03-machine-learning/01-teoria/05-preparacion-datos-ml.md), [05a-marco-crisp-dm.md](03-machine-learning/01-teoria/05a-marco-crisp-dm.md)
- Después del ejemplo de vuelos y meteorología: aplicar la [guía 06](03-machine-learning/01-teoria/06-guia-creacion-datasets-propios.md) al laboratorio propio; [qué hacer con el dataset de películas](03-machine-learning/01-teoria/08-guia-dataset-peliculas-que-hacer.md).
- Prácticas y capstone intermedio: [03-practicas/](03-machine-learning/03-practicas/), con Meteorología y Películas en [midterm-capstone/](03-machine-learning/03-practicas/midterm-capstone/)
- Despliegue de lo entrenado: [09-despliegue-streamlit-fastapi.md](03-machine-learning/01-teoria/09-despliegue-streamlit-fastapi.md)

## 4. Más tarde

| Unidad | Contenido |
|---|---|
| [UD4](04-deep-learning/README.md) | Deep Learning |
| [UD5](05-cloud-mlops/README.md) | Cloud y MLOps |
| [UD6](06-llm-agentes/README.md) | LLM y agentes |
| [UD7](07-convergencia-herramientas/README.md) | Convergencia de herramientas IA |
| [UD8](08-vision-xai/README.md) | Visión por computadora y XAI |
| [UD9](09-gpu-avanzado/README.md) | GPU avanzado |
| [UD10](10-series-temporales/README.md) | Series temporales |
| [UD12](12-proyecto-integrado/README.md) | Proyecto integrado |

## 5. Reformas pendientes del material de 25-26

Inventario completo con valoración fichero a fichero: [REUTILIZACION_MATERIAL_25-26_UD5.md](00-planificación/REUTILIZACION_MATERIAL_25-26_UD5.md)

`05-cloud-mlops/` de 26-27 es copia idéntica de la de 25-26. Cuando toque UD5, el punto de partida es este:

- **Bloque teórico reutilizable casi entero**, ya con camino local (Ollama, Chroma/Qdrant, MLflow, FastAPI): [05-cloud-mlops/01-teoria/](05-cloud-mlops/01-teoria/). Solo necesita etiquetado cuando se convierta en guion.
- **Tres cosas a reformar:** [18-demo-pageindex-rag.md](05-cloud-mlops/02-ejemplos/18-demo-pageindex-rag.md) (dependencia externa), [tarea-comparativa-herramientas.md](05-cloud-mlops/03-practicas/tarea-comparativa-herramientas.md) (añadir la alternativa local de cada categoría) y [sesion-HerramientasIA-cloud.md](05-cloud-mlops/01-teoria/sesion-HerramientasIA-cloud.md) (servicios que han cambiado).
- **Dos cosas sueltas que conviene resolver:** `05-cloud-mlops/01-teoria/chuleta_contenedores.md` no habla de Docker, es `vector<T>` de C++ y está mal ubicada; y en la carpeta antigua `UD5/` de 25-26 quedan dos cuestionarios `.gift` (`cuestionario_1_infraestructura_datos`, `cuestionario_2_ia_generativa_rag`) que no están en la estructura nueva.
- **Ampliación solo-nube:** [15-demo-rag-sencillo.md](05-cloud-mlops/02-ejemplos/15-demo-rag-sencillo.md), [02-compute-cloud.md](05-cloud-mlops/01-teoria/02-compute-cloud.md) y los cuadernos de Hopsworks de la carpeta antigua.

## 6. Regla de trabajo

Lo ya impartido no se reescribe. La convención `[NUBE]` / `[AMBOS]` / `[LOCAL]` se aplica solo a guiones nuevos, y está explicada en [GUIA_NUBE-LOCAL-Y-CURSOS-AWS-ACADEMY.md](00-planificación/GUIA_NUBE-LOCAL-Y-CURSOS-AWS-ACADEMY.md).
