# Material reutilizable de 25-26 — PIA UD5 (cloud y MLOps)

**Fecha:** 21/11/2026. **Alcance:** solo listado y valoración. No se ha modificado ningún fichero de 25-26.

## Cómo leerlo

- **Dependencia:** `[NUBE]` = exige servicios cloud (AWS, Azure, GCP, Hopsworks, APIs de pago); `[AMBOS]` = el concepto es de nube pero la práctica se puede hacer en local; `[LOCAL]` = ya funciona sin nube.
- **Estado:** `PIA/05-cloud-mlops/` de 26-27 es una **copia idéntica** de `PIA/PIA/05-cloud-mlops/` de 25-26 (mismos 33 ficheros, mismos tamaños). Lo único pendiente es decidir qué se queda.
- **Recomendación:** *reutilizar*, *reformar*, *ampliación* (lectura o demo de nube) o *descartar*.

## A. Teoría (`01-teoria/`)

| Material | Qué es | Dependencia | Recomendación |
|---|---|---|---|
| `01-feature-store.md` | Feature stores; Hopsworks como ejemplo | `[AMBOS]` | Reutilizar; añadir el camino local con **Feast** |
| `02-compute-cloud.md` | Cómputo en la nube para IA (GPU, instancias) | `[NUBE]` | Reutilizar como lectura; no hay equivalente local real |
| `03-mlops.md` | MLOps: ciclo, registro de modelos, despliegue | `[AMBOS]` | Reutilizar; camino local con **MLflow** |
| `04-almacenamiento-ia.md` | Almacenamiento para IA (S3, lagos) | `[AMBOS]` | Reutilizar; local con MinIO |
| `05-frameworks-ml.md` | Frameworks de ML en la nube | `[AMBOS]` | Reutilizar |
| `06-apis-llm.md` | APIs de LLM (pago por uso) | `[AMBOS]` | Reutilizar; alternativa local con **Ollama** |
| `07-orquestacion-agents.md` | Orquestación y agentes | `[LOCAL]` | Reutilizar |
| `08-herramientas-datos.md` | Herramientas de datos para IA | `[AMBOS]` | Reutilizar |
| `09-bases-vectoriales-recuperacion.md` | Bases vectoriales y recuperación | `[LOCAL]` | Reutilizar; ya apunta a Chroma/Qdrant |
| `10-evaluacion-observabilidad-llm.md` | Evaluación y observabilidad de LLM | `[LOCAL]` | Reutilizar |
| `11-serving-modelos-abiertos.md` | Servir modelos abiertos | `[LOCAL]` | Reutilizar; es el material más alineado con el plan local |
| `12-recuperacion-avanzada-rag.md` | RAG avanzado | `[LOCAL]` | Reutilizar |
| `13-ejemplos-stacks-ia.md` | Stacks típicos de herramientas | `[LOCAL]` | Reutilizar |
| `14-guion-clase-recuperacion-stacks.md` | **Guion de clase** de recuperación y stacks | `[LOCAL]` | Reutilizar y etiquetar con la convención `[NUBE]`/`[AMBOS]`/`[LOCAL]` |
| `19-chuleta-modelos-ollama.md` | Chuleta de modelos en Ollama | `[LOCAL]` | Reutilizar; revisar nombres de modelo, cambian rápido |
| `sesion-HerramientasIA-cloud.md` | Sesión sobre herramientas cloud para IA | `[AMBOS]` | Reutilizar; revisar qué servicios siguen existiendo |
| `sesion_RAG_index.md` | Sesión sobre alternativas a PageIndex | `[LOCAL]` | Reutilizar |
| `documentos_demo/*.md` | Documentos de apoyo para la demo de RAG | `[LOCAL]` | Reutilizar |
| `chuleta_contenedores.md` | **Ojo: no son contenedores Docker**, es `vector<T>` de la STL de C++ | — | **Descartar o mover de sitio**: está mal ubicado y el nombre engaña |

## B. Ejemplos (`02-ejemplos/`)

| Material | Qué es | Dependencia | Recomendación |
|---|---|---|---|
| `15-demo-rag-sencillo.md` + `16-...ipynb.md` | Demo de RAG con API de LLM | `[NUBE]` | Ampliación; necesita clave de API |
| `17-demo-rag-ollama.md` | La misma demo en local con Ollama | `[LOCAL]` | **Reutilizar tal cual**: es la versión de aula |
| `18-demo-pageindex-rag.md` + `.ipynb.md` | RAG sin *chunking* clásico con PageIndex | `[AMBOS]` | Reformar si PageIndex exige cuenta; la demo local con Ollama es el camino |
| `ejemplo-comparativa.md` | Ejemplo de comparativa de herramientas cloud | `[NUBE]` | Reutilizar como modelo de entrega |

## C. Prácticas y evaluación

| Material | Qué es | Dependencia | Recomendación |
|---|---|---|---|
| `03-practicas/tarea-comparativa-herramientas.md` | Tarea en grupo: comparar herramientas cloud por categorías | `[AMBOS]` | **Reutilizar**: se puede hacer con investigación, sin cuentas; añadir «alternativa local» por categoría |
| `03-practicas/rubrica-tarea.md` | Rúbrica de la comparativa | — | Reutilizar |
| `04-evaluacion/checklist-entrega.md` | Checklist de entrega | — | Reutilizar |
| `04-evaluacion/README.md` | Criterios de evaluación de la unidad | — | Reutilizar |
| `README.md` | Presentación de la unidad | — | Reutilizar |

## D. Material de profesor

| Material | Qué es | Recomendación |
|---|---|---|
| `99-profesor/modelos-gpt-5.4.md` | Comparativa de modelos GPT | Revisar antes de usar: envejece en semanas |

## E. Restos de la estructura antigua (`PIA/UD5/` de 25-26)

En la carpeta antigua quedan piezas que no están en `05-cloud-mlops` y que sí merecen mirarse:

| Material | Qué es | Recomendación |
|---|---|---|
| `cuestionario_1_infraestructura_datos.gift`, `cuestionario_2_ia_generativa_rag.gift` | Dos cuestionarios Moodle de la unidad (26 KB y 28 KB) | **Reutilizar**: recuperar y revisar, no están en la estructura nueva |
| `Hopsworks-quickstart.ipynb`, `1_fraud_online_feature_pipeline.ipynb`, `2_..._training...`, `3_..._inference...` | Notebooks de Hopsworks sobre un caso de fraude | Ampliación `[NUBE]`: Hopsworks exige cuenta; buen ejemplo real de feature store |
| `predict_example.py`, `quickstart_fraud_model/` | Código de apoyo del ejemplo anterior | Ampliación |
| `herramientasCLoudPIA.zip` (11,5 MB) | Paquete con material cloud de la unidad | Revisar contenido antes de decidir; no está inventariado |
| `sesion-HerramientasIA-cloud.md`, `sesion_RAG_index.md` | Versión antigua de las sesiones ya presentes en `01-teoria` | Comparar y quedarse con una |
| `*.html` de cada capítulo | Derivados publicados de los `.md` | Descartar: se regeneran |

## Resumen por prioridad

1. **Reutilizar casi entero el bloque teórico** (`01-teoria/` del 01 al 14, y 19): es material conceptual, en gran parte ya local, y solo necesita etiquetado. Es el mayor ahorro de trabajo de esta unidad.
2. **Reformar tres cosas:** `18-demo-pageindex-rag` (dependencia externa), `tarea-comparativa-herramientas` (añadir camino local por categoría) y `sesion-HerramientasIA-cloud` (servicios que han cambiado).
3. **Ampliación `[NUBE]`:** `15/16-demo-rag-sencillo`, `02-compute-cloud` y los notebooks de Hopsworks.
4. **Recuperar de la carpeta antigua:** los dos cuestionarios `.gift`, que dan juego para Moodle y hoy están fuera de la estructura.
5. **Descartar:** `chuleta_contenedores.md` (es C++), los `.html` derivados y la sesión duplicada.

## Antes de reutilizar: comprobaciones

- `chuleta_contenedores.md` no habla de contenedores: verificar si hay una chuleta real de Docker en otra unidad antes de dar el tema por cubierto.
- Los nombres de modelos de Ollama (`19-chuleta-modelos-ollama.md`) y la comparativa de GPT cambian cada pocas semanas: revisar al principio de la unidad, no al escribir el material.
- Hopsworks y PageIndex han cambiado sus planes gratuitos en los últimos cursos; confirmar antes de prometer una práctica.
