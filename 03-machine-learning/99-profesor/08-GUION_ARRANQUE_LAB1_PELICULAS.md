# Guion 08 — Arranque de Lab1: dataset de películas

> PIA · UD3 · martes 24/11/2026 · plan previsto, minutos 40–120 de 120. [NUBE] para las consultas; alternativa [LOCAL].
>
> Rutas relativas a la raíz de PIA.

## Punto de partida y objetivo

Lab1 (TMDB + OMDb) se presentó el 23/11 con un ZIP autónomo que no exige Pixi. No consta ejecución por parejas. Hoy se quiere **probar el flujo con una sola página si es posible** y explicar por qué dos respuestas con el mismo título pueden referirse a películas distintas. Sin red ni claves, las pruebas locales y el análisis del código permiten avanzar, pero no equivalen a haber consultado las API. No se exige acabar el dataset.

## Preparar y abrir

| Orden | Ruta o recurso | Quién y para qué |
|---|---|---|
| 1 | Moodle → UD03 → «Lab1 – Dataset de Películas» (498926) → ZIP | Parejas: usar la copia distribuida. Copia docente: `03-machine-learning/03-practicas/laboratorios/Lab1/Lab1_mi_dataset_peliculas.zip`. |
| 2 | `CreacionDataset.md` y `mi_dataset_peliculas/README.md` **del ZIP** | Ruta rápida y comando para cada sistema operativo. |
| 3 | `mi_dataset_peliculas/.env.example` y `mi_dataset_peliculas/tests/test_lab1_dataset.py` | Proyección y parejas: configuración sin secretos y pruebas sin red. |
| 4 | `mi_dataset_peliculas/src/mi_dataset_peliculas/merge.py` y, si existe, `mi_dataset_peliculas/data/dataset_peliculas.csv` | Parejas: revisar una coincidencia o explicar la ambigüedad por título. |

**Preparación:** tener una copia extraída y un Python con `pandas`, `requests` y `python-dotenv`. Usar el entorno que ya funciona; si falta algo, seguir la guía del ZIP sin detener a todo el grupo. La copia local tiene 11 585 B y su SHA-256 coincide con el registrado para la publicación verificada (`c63f192f…27f7ad`). Las tres pruebas pasan sin claves ni consultas reales. No abrir ni proyectar un `.env` real. Dejar para otro día el capstone y la ficha de entrega.

## Recorrido lineal (80 min)

| Minutos | Tipo | Resultado |
|---|---|---|
| 40–45 | **TRANSICIÓN** | Parejas formadas, ZIP abierto o extraído. |
| 45–51 | **EXPLICACIÓN** | Localizan qué aporta cada fuente y dónde se configura. |
| 51–58 | **DEMOSTRACIÓN** | Ven una prueba pasar sin red y explican qué demuestra. |
| 58–75 | **PRÁCTICA GUIADA** | Entorno operativo o bloqueo identificado; primeras pruebas. |
| 75–109 | **TRABAJO AUTÓNOMO** | Muestra de una página o revisión sin red; una coincidencia razonada. |
| 109–115 | **PUESTA EN COMÚN** | Dos parejas contrastan resultados y criterios. |
| 115–120 | **CIERRE** | Evidencia local guardada y punto de reanudación anotado. |

### 40–45 · TRANSICIÓN

Guardar vuelos. Abrir el ZIP de Moodle. Una persona maneja el teclado y la otra verifica; intercambian roles al pasar a autónomo.

### 45–51 · EXPLICACIÓN

Abrir la **Ruta rápida** del ZIP. Una fila pretende representar una película: TMDB aporta el título y la fecha de estreno; OMDb, entre otros campos, la duración y el director. Pregunta: «¿Que coincida el título basta para saber que hablan de la misma película?». Hoy se comprueba el flujo y se anota una limitación; no se cambia la entrega.

### 51–58 · DEMOSTRACIÓN

Desde `mi_dataset_peliculas/`, mostrar solo `.env.example`. En una copia con el entorno ya activo, preguntar si una prueba que sustituye las respuestas de las API puede pasar sin claves. Ejecutar `python tests/test_lab1_dataset.py`: deben pasar tres pruebas. **Conclusión:** se verifica el comportamiento previsto con respuestas simuladas, no que funcionen la red, las cuentas o los emparejamientos reales.

### 58–75 · PRÁCTICA GUIADA

> Extraed y abrid `mi_dataset_peliculas/`. Usad vuestro entorno y probad `python tests/test_lab1_dataset.py`. Solo si ya tenéis claves, configurad vuestro `.env` en local. No mostréis, copiéis a un chat ni versionéis los valores.

Al pasar los tests, dejar apuntado `OK` y cambiar roles. Si faltan dependencias, comprobar primero qué Python está activo. Si el bloqueo no se resuelve en unos minutos, pasar al análisis local; no consumir el tramo de películas en una instalación.

### 75–109 · TRABAJO AUTÓNOMO

- **Con claves y red:** desde `mi_dataset_peliculas/`, ejecutar **una página**: `PYTHONPATH=src python -m mi_dataset_peliculas.build_dataset --pages 1` (Linux/macOS; en Windows, usar la variante del ZIP con `--pages 1`). No lanzar el fichero suelto. Si se genera `data/dataset_peliculas.csv`, anotar filas, comprobar campos y elegir una película. Contrastar con ambas fuentes que corresponde a la misma obra, usando por ejemplo el año. No deducirlo solo del CSV: `release_date` viene de TMDB y el año de OMDb no se conserva allí. Si no hay homónimas en la muestra, no inventar una: indicar qué se comprobó y proponer un criterio para casos dudosos.
- **Sin claves o red:** ejecutar las pruebas si funciona el entorno. En `merge.py`, localizar `merge_tmdb_omdb` y la consulta por título. Imaginar dos películas homónimas de años distintos: ¿qué campo de una fuente podría quedar unido a la película equivocada de la otra? Proponer comprobar año o un identificador común y decidir qué hacer si no se puede confirmar.
- **Parar** cuando haya una nota con el resultado real (pruebas, muestra o bloqueo), un ejemplo y un criterio de comprobación. Si sobra tiempo, comparar dos filas o revisar el caso sin resultados; no hace falta ampliar páginas.

### 109–115 · PUESTA EN COMÚN

Dos parejas, desde su sitio: una cuenta qué pudo ejecutar; otra propone una regla para no aceptar homónimas. Cerrar con la diferencia entre **respuesta válida** y **película correctamente identificada**.

### 115–120 · CIERRE

Guardar proyecto, nota y CSV si existe; no entregar nada nuevo. Registrar por separado quién pasó pruebas, quién obtuvo muestra y quién trabajó sin conexión o solo leyó el código. Si el kernel, la red o las claves fallan, conservar el análisis del emparejamiento y no marcar como ejecutado lo que solo se observó.
