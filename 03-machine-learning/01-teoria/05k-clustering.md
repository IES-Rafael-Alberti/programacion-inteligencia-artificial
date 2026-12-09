# Agrupar sin etiquetas: doce métodos de clustering

Documento de consulta para el cuaderno
[`17-clustering-comparativa.ipynb`](../02-ejemplos/17-clustering-comparativa.ipynb).
La idea del cuaderno es simple: **un solo experimento** —dos lunas con ruido y
un puñado de contaminación— y **la misma matriz `X` para todos** los métodos de
clustering estables de scikit-learn que se pueden ejecutar en local.

Todas las cifras que aparecen aquí son las de la ejecución de referencia del
cuaderno 17, con semilla 42 y el entorno de UD2 (scikit-learn 1.9.1, 320 puntos
de lunas más 14 de contaminación). Cambiar cualquier constante del cuaderno
cambia todas.

## 1. Qué significa clustering

Es aprendizaje **no supervisado**: al ajustar no hay etiquetas correctas, solo
la geometría de los datos. El método devuelve una etiqueta por punto (o `-1`
para el ruido, en los métodos de densidad) y a veces además la posibilidad de
asignar grupo a **puntos nuevos** (`predict`). Las etiquetas verdaderas de las
lunas solo se usan al final, como cotejo; en un problema real no existirían.

Cuatro formas de entender «grupo» ordenan la comparación:

| Familia | Métodos | ¿Piden k? | Qué hace |
|---|---|---|---|
| Centros | `KMeans`, `MiniBatchKMeans`, `BisectingKMeans` | sí | k centros; cada punto va al centro más cercano |
| Jerárquico | `AgglomerativeClustering`, `Birch` | sí (o umbral) | fusiona (o parte) grupos de forma escalonada |
| Grafos | `SpectralClustering` | sí | agrupa con vecinos y eigenvectores del Laplaciano |
| Densidad | `DBSCAN`, `HDBSCAN`, `OPTICS` | no | crece donde hay densidad; marca ruido (`-1`) |
| Mensajes / ventana móvil | `AffinityPropagation`, `MeanShift` | no | deciden k solos |
| Distribución (adicional) | `GaussianMixture` | sí (componentes) | ajusta k gaussianas con EM; da probabilidades |

`GaussianMixture` no vive en `sklearn.cluster` sino en `sklearn.mixture`: es un
modelo probabilístico, no un algoritmo de búsqueda de grupos, y por eso el
cuaderno lo trata como modelo adicional. A cambio entrega algo que ningún otro
de la lista da: `predict_proba`, la probabilidad de pertenencia de cada punto.

## 2. La muestra: por qué las lunas son una buena prueba

Dos lunas son dos grupos **no convexos**: no se pueden separar bien con una
línea recta ni describir con un centro y un radio. Ese rasgo, que en datos
reales es la norma y no la excepción, separa a las familias:

- Los métodos de centros tienden a **partir cada luna** en trozos
  «globulares», porque buscan exactamente eso: centros y esferas de influencia.
- Los métodos de densidad **siguen la curva**: crecen de vecino en vecino
  mientras la densidad aguante.
- La **contaminación** (14 puntos uniformes que no pertenecen a ninguna luna)
  pone a prueba otra cosa: qué métodos admiten que un punto no tiene grupo.
  Los de centros lo obligan a entrar en algún grupo; los de densidad lo
  etiquetan como ruido (`-1`), que es la descripción honesta.

La contaminación no es un artefacto del cuaderno: en datos reales casi siempre
hay puntos que no pertenecen a ningún grupo, y decidir si se pueden detectar es
parte de la comparación.

## 3. Los métodos que piden k

`KMeans`, `MiniBatchKMeans` y `BisectingKMeans` comparten idea (k centros,
asignar, mover centros, repetir) y difieren en cómo la ejecutan: MiniBatch usa
lotes pequeños para escalar a datos grandes; Bisecting parte en dos el grupo
más disperso hasta llegar a k. `Birch` construye primero un árbol de
microgrupos compactos y luego los agrupa; `AgglomerativeClustering` fusiona
grupos de abajo arriba (el enlace ward elige la fusión que menos aumenta la
varianza total). `SpectralClustering` convierte los datos en un grafo de
vecinos y agrupa en el espacio de sus eigenvectores.

Pedir `k=2` a todos no garantiza nada: es justamente el punto del experimento.

## 4. Los métodos que deciden k solos

`AffinityPropagation` reparte el k resultante de un intercambio de mensajes
entre puntos (el parámetro `preference` sube o baja el número de grupos: aquí
`-40` deja tres). `MeanShift` mueve cada punto hacia la media de su ventana
hasta converger; el ancho de ventana lo estima `estimate_bandwidth`.

Los tres de densidad etiquetan ruido: `DBSCAN` con un radio `eps` fijo,
`HDBSCAN` con radios variables según densidad, y `OPTICS`, que calcula el
orden de alcanzabilidad de todos los puntos y permite extraer grupos a
distintos radios sin reajustar. Con `cluster_method="dbscan"` y `eps=0.22`,
OPTICS coincide con DBSCAN en esta muestra: su valor añadido es el grafo de
alcanzabilidad, no el resultado numérico de esta tabla.

## 5. Los que no entran en la comparación: biclustering

`SpectralBiclustering` y `SpectralCoclustering` también viven en
`sklearn.cluster`, pero **no agrupan muestras descritas por variables**: agrupan
**filas y columnas de una matriz a la vez** (usuarios × películas, genes ×
condiciones). Por eso el cuaderno los demuestra aparte, sobre una matriz
pequeña de puntuaciones: devuelven dos listas de etiquetas (filas y columnas),
algo que ningún método de la comparación produce. Incluirlos en la tabla sería
comparar problemas distintos; excluirlos es la decisión correcta, no un olvido.

## 6. La tabla de la ejecución de referencia

Sección 10 del cuaderno. Misma `X` (334 puntos), semilla 42:

| Método | Familia | Grupos | Ruido | Cobertura | Silueta | ARI (lunas) | `predict` |
|---|---|---|---|---|---|---|---|
| KMeans | centros | 2 | 0 | 100 % | 0,482 | 0,248 | sí |
| MiniBatchKMeans | centros | 2 | 0 | 100 % | 0,481 | 0,260 | sí |
| BisectingKMeans | centros | 2 | 0 | 100 % | 0,481 | 0,254 | sí |
| Birch | jerárquico | 2 | 0 | 100 % | 0,395 | 0,148 | sí |
| Agglomerative | jerárquico | 2 | 0 | 100 % | 0,431 | 0,315 | no |
| SpectralClustering | grafos | 2 | 0 | 100 % | 0,333 | 0,987 | no |
| GaussianMixture | distribución | 2 | 0 | 100 % | 0,452 | 0,533 | sí |
| AffinityPropagation | mensajes | 3 | 0 | 100 % | 0,408 | 0,319 | sí |
| MeanShift | desplazamiento hacia máximos de densidad | 2 | 0 | 100 % | 0,476 | 0,373 | sí |
| DBSCAN | densidad | 2 | 5 | 98,5 % | 0,329 | 1,000 | no |
| HDBSCAN | densidad | 2 | 10 | 97,0 % | 0,327 | 0,975 | no |
| OPTICS | densidad | 2 | 5 | 98,5 % | 0,329 | 1,000 | no |

La columna `predict` es una propiedad de la API de cada clase, no de su
calidad: DBSCAN, HDBSCAN, OPTICS, Agglomerative y Spectral no saben asignar
grupo a puntos nuevos. Nota fina: `HDBSCAN` de scikit-learn tampoco tiene
`predict` ni `approximate_predict` (esa función existe en el paquete
independiente `hdbscan` y en cuML, no en `sklearn.cluster`).

## 7. Cómo no leer mal la tabla

Tres avisos que valen más que cualquier cifra:

- **Una silueta más alta no garantiza recuperar las lunas.** Mide compacidad y
  separación a partir de distancias medias y puede favorecer grupos compactos.
  Aquí KMeans obtiene silueta 0,482 y ARI 0,248; DBSCAN obtiene silueta 0,329
  y ARI 1,000 sobre las lunas. Son métricas con preguntas distintas.
- **Las siluetas no son comparables cuando cambia el conjunto evaluado.** Cada
  silueta se calcula solo sobre los puntos que el método etiquetó: cuanta más
  ruido tira un método, menos puntos difíciles penalizan su cifra. HDBSCAN
  (10 puntos de ruido) y DBSCAN (5) tienen siluetas sobre conjuntos distintos.
- **El ARI coteja los mismos 320 puntos de las lunas para todos**, sin contar
  la contaminación añadida. Conserva como `-1` los puntos de las lunas que un
  método rechaza. Es invariante al nombre de los grupos y, si no hay etiquetas, no hay
  `y_true`: el cotejo sería otro (estabilidad, utilidad de los grupos, contexto
  del problema).

El resumen defendible no es «el mejor método es X», sino: con formas no
convexas y contaminación, la densidad recupera la estructura y los centros la
fragmentan; con grupos globulares reales, el cuento cambiaría.

## 8. Práctica breve: aumentar el ruido y la contaminación

Sección 12 del cuaderno: subir `RUIDO` a 0,15 y `N_OUTLIERS` a 40, reejecutar
todo y anotar la predicción **antes** de mirar. Lo esperable (cualitativo, no
garantizado): el ruido de DBSCAN y HDBSCAN crece, el radio fijo de DBSCAN es el
primero en fusionar grupos si el ruido conecta las dos lunas, y los métodos de
centros apenas cambian su silueta (siguen partiendo lunas, con más puntos
arrastrados). Después se devuelven las constantes originales para dejar la
tabla de referencia. El hábito que se entrena es predecir antes de mirar.

## 9. cuML: equivalentes en GPU anotados, no ejecutados

El entorno de UD2 es de CPU y este material no ejecuta nada en GPU. Lo que
sigue es una anotación verificada el 09/12/2026 en la documentación de cuML
(`docs.nvidia.com/cuml/latest`, consultada vía Context7):

- **Nativos de `cuml.cluster`** con API compatible: `KMeans`, `DBSCAN`,
  `AgglomerativeClustering`, `SpectralClustering` y `hdbscan.HDBSCAN` (más la
  función `spectral_clustering`).
- **Vía `cuml.accel`** (despacho transparente de código scikit-learn),
  `sklearn.cluster.HDBSCAN` puede ejecutarse en GPU con repliegue a CPU si la
  métrica no es `l2`/`euclidean`, si el `min_samples` efectivo queda fuera de
  2–1024, si se pide `store_centers`, o si la entrada es dispersa, precalculada
  o contiene valores no finitos. cuML calcula en `float32` y con un MST
  paralelo: con puntos duplicados en el grafo de alcanzabilidad los resultados
  **no son deterministas** (aquí, con semilla fija, sí lo son).
- **No aparecen** en el índice de `cuml.cluster` consultado: `MiniBatchKMeans`,
  `BisectingKMeans`, `AffinityPropagation`, `MeanShift`, `OPTICS`, `Birch`;
  tampoco se ha verificado un equivalente de `GaussianMixture` ni de los
  biclustering en esas consultas.
- **No hay port 1:1**: parámetros y valores por defecto difieren (p. ej.
  `KMeans` de cuML usa `init="scalable-k-means++"` frente a `k-means++` de
  scikit-learn) y nada de lo anterior está comprobado en GPU en este módulo.
  Antes de usar cuML, consultar la documentación de la versión instalada.

## 10. Mapa del cuaderno 17

| Sección | Qué hay allí |
|---|---|
| 1–2 | semilla única, construcción de `X` (lunas + ruido + contaminación) y dibujo inicial |
| 3 | mapa de familias y quién pide k |
| 4–6 | los doce métodos definidos y ajustados sobre la misma `X` |
| 7 | demostración de los biclustering y por qué quedan fuera |
| 8–9 | comparación visual en el mismo espacio (mismos límites de ejes) |
| 10 | tabla de métricas y columna `predict` |
| 11 | los tres avisos de lectura (silueta, ruido, ARI) |
| 12 | práctica con más ruido y contaminación |
| 13 | equivalentes cuML anotados con sus límites |
| 14 | cierre con índice de secciones |
