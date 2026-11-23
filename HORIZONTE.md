# Horizonte — Programación de Inteligencia Artificial

**Actualizado:** 23/11/2026.

Este fichero es la vista rápida: qué está dado, qué toca ya y qué queda lejos. El detalle largo está en [ESTADO_ACTUAL_Y_PENDIENTES.md](ESTADO_ACTUAL_Y_PENDIENTES.md); la nota de la clase anterior y la siguiente, en [NOTAS_PROXIMA_SESION.md](NOTAS_PROXIMA_SESION.md).

## 1. Visto

**UD1 — Fundamentos de Python. Cerrada.** Python, R como complemento, NumPy y EDA. Guiones en [01-fundamentos-python/99-profesor/](01-fundamentos-python/99-profesor/).

**UD2 — Tratamiento de datos. Cerrada.** pandas, Matplotlib, Seaborn y Plotly, EDA guiado, Polars y DuckDB. Guiones en [02-tratamiento-datos/99-profesor/](02-tratamiento-datos/99-profesor/).

**UD3 — Machine Learning. En curso (última sesión, 23/11).** Se vieron CRISP-DM con Titanic (clasificación) y Ames (regresión), y la unión de vuelos con meteorología. Se publicaron el cuaderno 08 y los datos en Moodle y se presentó Lab1 Películas. No consta hasta dónde ejecutó cada pareja.

## 2. Inmediato

**Martes 24/11 (120 min):** 40 min de métricas e ingeniería de características y 80 min de Lab1 Películas.

1. **0–40:** `03-machine-learning/99-profesor/07-GUION_METRICAS_E_INGENIERIA_VUELOS.md` — pocas métricas, fuga de información y una transformación temporal. Abrir `03-machine-learning/01-teoria/05c-medidas-de-error.md` y `03-machine-learning/02-ejemplos/09-ingenieria-caracteristicas-vuelos.ipynb` (§1–5). `05d-ingenieria-de-caracteristicas.md` es apoyo.
2. **40–120:** `03-machine-learning/99-profesor/08-GUION_ARRANQUE_LAB1_PELICULAS.md` — trabajo por parejas con el ZIP de Moodle. Si fallan las claves o la red, no detener a toda la clase ni dar por ejecutadas las consultas.

Los guiones 04–06 del lunes quedan como referencia, no como plan inmediato. Selección de variables (`05e` y cuaderno `10`) queda fuera del martes. Las métricas se retomarán con más amplitud al llegar a Deep Learning. No cambian actividades ni entregas.
- **Antes de clase:** descargar del correo y archivar las presentaciones de la actividad de motores; siguen sin descargar ni corregir.

## 3. Después, dentro de UD3

- Modelado automático con PyCaret: [03-bloque3-pycaret-modelado-automatico.ipynb](03-machine-learning/02-ejemplos/03-bloque3-pycaret-modelado-automatico.ipynb)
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
