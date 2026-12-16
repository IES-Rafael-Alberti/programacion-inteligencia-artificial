# Capstone de películas: del dataset a la decisión de modelado

El objetivo es justificar, con evidencia reproducible, qué modelo elegirías para predecir si una película alcanza una nota IMDb de 7 o más. Se mantiene el recorrido en tres prácticas y la defensa individual de 5–10 minutos. Consulta los [entregables](entregable_capstone_peliculas.md) y la [rúbrica y RA/CE](rubrica_capstone_peliculas.md).

## 1. Elige y fija el dataset

- **Dataset docente:** usa el snapshot validado `movies.csv` y su manifiesto cuando el profesorado los facilite. El CSV no está en Git; no hace falta volver a descargar datos de las API.
- **Dataset propio de Lab1:** puedes usarlo si documentas el origen, el emparejamiento y los descartes, y dejas una copia fija con su SHA-256. Antes de empezar, comprueba el objetivo binario `rating_high` (1 si IMDb ≥ 7, 0 si IMDb < 7; descarta los casos sin nota), un mínimo de 100 filas sin duplicados y al menos un 20 % de casos por clase, como en el [contrato docente](Practica_Peliculas_OK/DATASET_CONTRACT.md). Los datos usados por las plantillas deben ajustarse a su esquema o tener una adaptación documentada. Si tu copia no supera las comprobaciones, usa la docente.

Para ambos recorridos, excluye como predictores la nota IMDb de origen, votos, identificadores y cualquier dato que no estaría disponible en el momento de la predicción. Usa **el mismo snapshot y la misma partición estratificada** en P1, P2 y P3. Separa el test antes de ajustar transformaciones o explorar patrones que vayan a orientar el modelo. En entrenamiento, fija semilla, pliegues estratificados (cinco si el reparto lo permite) y F1 macro como métrica principal. Escalado, imputación, codificación, selección y PCA deben ajustarse dentro del pipeline de cada pliegue cuando se comparen modelos.

## 2. Tres prácticas encadenadas

| Práctica | Experimento y decisión |
|---|---|
| **P1. Datos y clustering** | Documenta la procedencia, la calidad de datos y la partición. Explora solo el conjunto de entrenamiento. Haz una agrupación sin incluir `rating_high` entre las entradas; documenta qué variables y preprocesado usaste, muestra los tamaños o perfiles de los grupos e interpreta qué describen y qué no. No es obligatorio usar los grupos como predictores. |
| **P2. Representaciones y lista corta** | Fija un clasificador y compara **todas las características**, **selección de características** y **PCA**, con los mismos pliegues y F1 macro. Usa un número comparable de características o componentes y justifícalo. Registra media y dispersión y explica el coste de perder interpretabilidad. Después, usa PyCaret sobre entrenamiento para explorar modelos y justificar una lista corta de **dos candidatos**. Registra el protocolo de PyCaret; si sus pliegues o transformaciones difieren, sus cifras son orientativas y no se mezclan con la comparación final. |
| **P3. Revisión de la elección** | Reimplementa los dos candidatos **sin PyCaret**. Antes de ajustar, fija una rejilla o dominio y un presupuesto comparable de configuraciones para ambos. Usa `GridSearchCV`, `RandomizedSearchCV` u otro método justificado, con los mismos pliegues y métrica. Compara los finalistas por validación, documenta si se mantiene la elección inicial y cierra la decisión. Reajusta el elegido con todo el entrenamiento y evalúa **solo ese modelo** en test; explica errores y limitaciones. |

Las [plantillas existentes](Practica_Peliculas_OK/notebooks/alumno/) sirven de arranque, no resuelven todos los experimentos. Amplíalas según el enunciado y adapta en las tres la celda de carga si usas dataset propio. El mejor resultado observado no demuestra que un modelo sea universalmente superior.

**No se exige:** GPU, despliegue, publicar el dataset, construir una API, usar todos los buscadores ni probar más de dos finalistas. La comparativa CPU/GPU sigue siendo opcional.

**Fecha y canal:** pendientes de confirmación por el profesorado. No se abre una entrega ni se fija una política nueva con esta revisión.
