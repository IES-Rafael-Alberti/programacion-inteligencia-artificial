# Horizonte — Programación de Inteligencia Artificial

**Actualizado:** 22/12/2026.

Este fichero es la vista rápida: qué está dado, qué toca ya y qué queda lejos. El detalle está en [ESTADO_ACTUAL_Y_PENDIENTES.md](ESTADO_ACTUAL_Y_PENDIENTES.md); el avance real se anota en `../00-dia-a-dia/DIARIO-2026-12.md`. [NOTAS_PROXIMA_SESION.md](NOTAS_PROXIMA_SESION.md) conserva una sesión de octubre.

## 1. Visto

**UD1 — Fundamentos de Python. Cerrada.** Python, R como complemento, NumPy y EDA. Guiones en [01-fundamentos-python/99-profesor/](01-fundamentos-python/99-profesor/).

**UD2 — Tratamiento de datos. Cerrada.** pandas, Matplotlib, Seaborn y Plotly, EDA guiado, Polars y DuckDB. Guiones en [02-tratamiento-datos/99-profesor/](02-tratamiento-datos/99-profesor/).

**UD3 — Machine Learning. En curso.** Se vieron CRISP-DM con Titanic y Ames, y la unión de vuelos con meteorología. El profesor confirma que se ejecutó el 09, se vio el 10 y se hizo la demo de fuga del 13. El 30/11 se terminó la sesión de 3 h: Lab1 presentado, guías de datasets, 05d y 05f, y cuadernos 11/12 vistos; no consta la ejecución por parejas.

## 2. Inmediato

- **Último avance confirmado por el profesor (16/12):** vista la teoría de PCA y clustering; se dejaron al alumnado las modificaciones previstas en los cuadernos 17 y 18. No consta quién las completó. Siguiente paso: revisar las modificaciones y resolver dudas, sin repetir la teoría.

- **Miércoles 9/12, impartido:** selección de modelos con Wine. El profesor confirma que parte del alumnado aún debe terminar la tarea; no consta qué apartados quedaron pendientes. [Guion de referencia](03-machine-learning/99-profesor/17-GUION_SELECCION_MODELOS_WINE.md).

**Martes 1/12 (2 h), impartido:** se vieron PyCaret con Ames (03) y cuML frente a scikit-learn (04). La GPU no estuvo disponible durante buena parte de la sesión; al final hubo ejecución parcial, sin detalle de celdas.

- **Siguiente paso:** revisar las modificaciones encargadas de los cuadernos 17 y 18 y el avance en Digits (siete entregas comunicadas; cuestionario 09 abierto según el profesor). El capstone Películas tiene borrador de enunciado con rúbrica (descriptores de los cinco criterios aprobados el 22/12) y plantilla autónoma verificada en Linux, ambos en el repositorio docente; siguen pendientes la revisión docente completa, la regla operativa de nota, el ensayo en Windows, la creación del repositorio plantilla en GitHub y la autorización antes de abrirlo. La franja de PIA del lunes 14/12 quedó ocupada por un hackathon de David (actividad externa, no de PIA). El cuestionario 05 de pipelines sigue independiente y sin publicar. PyCaret 03/14 y guía 05g están en GitHub del alumnado y Moodle.
- **Precauciones para una sesión con GPU (pendiente, sin fecha):** ensayar antes en Windows del aula con permisos del alumnado si procede; ruta Linux aparte y clustering en CPU como respaldo; comprobar GPU/controlador antes de reinstalar. Cerrar primero la preparación de hiperparámetros con cuML opcional, limitado a lo validado en GPU real; después preparar anomalías y aprendizaje semisupervisado.
- **Miércoles 02/12 (2 h), previsto y no impartido:** reutilizar en el cuaderno 15 el CSV Titanic recuperado en SBD para preprocesado, pipeline y modelo. AWS es la vía principal; si falla, continuar con la copia de respaldo verificada. El plan 06→05→07 queda aplazado.
- **Moodle:** publicadas, visibles y verificadas las tareas Titanic SBD UD02 `511271` y PIA UD03 `511270`: entrega 02/12 de 15:30 a 17:30 peninsular, sobre 10, hoja sin conexión, rúbricas y `entrega.md`; la de PIA adjunta el cuaderno 15. El cuestionario 05 es independiente y no se publicó en esta operación.
- **SBD:** quedan pendientes la simulación HDFS y Parquet; Boto3 es opcional. RustFS 1.0.7 sustituye a MinIO como candidato local: en manwe se validaron Docker y API S3 (bucket, PUT/GET Titanic, SHA-256 igual y anónimo 403), con salud de consola OK. No se probó la interfaz ni el puesto de aula y no está desplegado.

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

> **UD3 cerrada el 29/12/2026 (decisión del profesor).** Queda como referencia; los repasos posibles están en la cabecera de `ESTADO_ACTUAL_Y_PENDIENTES.md`. Siguiente unidad: **UD4 — Deep Learning**.

- **Capstone vigente (28/12):** enunciado reescrito, entrega y materiales en el [repositorio plantilla interno](https://github.com/IES-Rafael-Alberti/plantilla-capstone-peliculas) (`fcab6a5`); el repositorio de alumnado remite allí desde `ecae698e`. La entrada del relevo del 22/12 más abajo es histórica: la evaluación está cerrada y el material anterior se apartó. Pendiente crear la tarea en Moodle y anunciar las parejas. Presentación en clase el 11/01/2027; entrega hasta el 27/01 a las 23:59.

- **Clustering y PCA (vistos; confirmado el 16/12, fecha de aula no indicada):** guiones independientes `03-machine-learning/99-profesor/18-GUION_CLUSTERING.md` y `03-machine-learning/99-profesor/19-GUION_PCA.md`. Comparativa 17 y lectura 05k, práctica Digits, cuaderno 18 y lectura 05l en GitHub del alumnado (`5e6c8bf2`). En Moodle UD3 están la carpeta de guías y cuadernos (`517827`) y la tarea Digits (`517828`), ocultas; el cuestionario 09 (`517829`) está abierto según confirmación del profesor. Modificaciones de los cuadernos 17 y 18 encargadas; revisar su finalización y el avance en Digits.
- **Proyecto integrador: análisis de valoraciones de películas (relevo 22/12):** tarea CRISP-DM sin despliegue con MovieLens 32M completo. Acordadas las ocho etapas, puntos obligatorios y pistas opcionales y cortes comunes; decisión del 22/12: perfiles congelados obligatorios como base común (los agregados con todo entrenamiento no equivalen a una simulación fila a fila) y perfiles progresivos como recorrido adicional voluntario solo tras completar el congelado, documentado expresamente y sin puntos anunciados, con su evaluación concreta pendiente. Se sugiere RMSE y se permite justificar otra métrica. Reparto confirmado: hasta 8 puntos de regresión obligatoria, 1 por clasificación opcional y 1 por clustering opcional; el repositorio es la entrega principal. Hay [borrador de enunciado y rúbrica](03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/ProyectoIntegrador_AnalisisValoracionesPeliculas.md) para revisión, con evidencias orientativas de RA2.c/d/e; los descriptores de los cinco criterios quedaron aprobados el 22/12 y siguen pendientes la regla operativa de nota, las ponderaciones de CE, la revisión completa y la autorización de publicación. El profesor precisó el nombre de archivo exacto (ASCII, `ProyectoIntegrador_AnalisisValoracionesPeliculas.md`) y aprobó (22/12) que el README incluya enlace al enunciado y al índice `docs/analisis.md` —sin enlace activo mientras el alumnado no lo cree—, además de los contenidos de `docs/preparacion.md`, `docs/modelado.md` y `docs/evaluacion.md` (elección y justificación en evaluación, test único respetado); no se crean archivos de entregas del alumnado. La partición se verificó en Linux con datos completos; no consta ensayo de la plantilla en Windows ni se ha abierto en Moodle.

- **Formato a partir del 1/12:** cuadernos autocontenidos para lectura y ejecución autónomas; el profesor presenta la tarea brevemente y atiende preguntas. Aplicar este formato a los próximos materiales, sin dar por convertidos ni impartidos los ya planificados.

- **Revisión prioritaria antes de reutilizar AutoML:** la recuperación del 03/04 fue provisional y no devolvió la legibilidad del material anterior; revisar el formato con la versión histórica y validar la copia del alumnado. Primero integrar los casos de uso (05i), después llevar la comparativa a un cuaderno con resultados visibles. Incidencia y criterios de cierre en `ESTADO_ACTUAL_Y_PENDIENTES.md`.

- **Comparativa AutoML (otra sesión, sin fecha):** PyCaret, FLAML, scikit-learn + Optuna y AutoGluon con el mismo caso de regresión. [Ejemplo y criterios de elección](03-machine-learning/02-ejemplos/automl-comparativa/README.md); guion docente `03-machine-learning/99-profesor/12-GUION_COMPARAR_APIS_AUTOML.md`. Referencia, PyCaret y FLAML probados sin red; Optuna y AutoGluon pendientes de entorno y ejecución. No sustituye la sesión del martes.
- Modelado automático con PyCaret: [03-bloque3-pycaret-modelado-automatico.ipynb](03-machine-learning/02-ejemplos/03-bloque3-pycaret-modelado-automatico.ipynb)
- **Continuación de PyCaret (sin fecha):** clasificación con Bank Marketing, [guía 05g](03-machine-learning/01-teoria/05g-clasificacion-bank-marketing-pycaret.md) y `03-machine-learning/02-ejemplos/14-pycaret-clasificacion-bank-marketing.ipynb`. Ejemplo no evaluable; no sustituye las prácticas existentes ni se añade a la sesión de Ames.
- **Prioridad inmediata:** terminar en clase el recorrido de scikit-learn antes de otras herramientas. Los [esbozos](03-machine-learning/99-profesor/15-ESBOZOS_HUECOS_SCIKIT_LEARN.md) ya tienen cuadernos 15–18. CuML solo como extensión opcional si la comparación aporta y la GPU se verifica. AutoML y el recorrido 06→05→07 quedan para después.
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
