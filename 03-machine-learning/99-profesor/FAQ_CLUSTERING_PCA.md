# FAQ docente — Clustering y PCA

Para consultar mientras el alumnado ejecuta los cuadernos 17 (comparativa de
clustering) y 18 (PCA con Wine). No hace falta explicar todas las respuestas
antes de empezar. Las cifras citadas son las de los propios cuadernos y de las
lecturas `05k` y `05l`.

## Clustering

**¿Silueta o ARI? ¿Cuándo cada una?**
La silueta es interna: solo mira distancias, no necesita etiquetas verdaderas.
El ARI es externo: compara la partición predicha con la verdadera contando
pares de puntos. En clase usamos ARI porque las lunas y Digits traen etiqueta
de auditoría; en un problema real sin etiqueta, silueta.

**¿Por qué KMeans saca mejor silueta que DBSCAN en las lunas, si DBSCAN es el
que las recupera?**
La silueta premia grupos compactos y «globulares»: baja `a` (distancia a los
compañeros) y sube `b` (distancia al vecino). KMeans trocea cada luna en
trozos compactos y gana el número; DBSCAN recorre la curva entera, su `a`
sube a lo largo de la luna y sale penalizado. La métrica premia la forma que
el método produce, no la verdad del problema.

**¿Por qué hay que escalar antes de agrupar?**
Porque el agrupamiento va de distancias: la variable con mayor rango domina
todas las demás y los grupos salen dibujados por ella sola. Lo mismo vale
para PCA. Primero `StandardScaler`, después el método.

**¿Qué hago con los puntos de ruido (etiqueta −1)?**
Es información, no un error. No se baja `eps` solo para que desaparezca el
ruido: se reportan cobertura y ruido por separado, como hace el cuaderno 17
con las lunas y la tarea Digits con `eps` de 12 a 16.

**¿Cómo elijo `k` en K-means?**
Con la silueta media probando varios valores (la celda del cuaderno 17 hace
`k` de 2 a 8 sobre blobs) y con sentido del dominio: grupos que se puedan
nombrar. Un `k` con buena silueta y grupos sin nombre no sirve.

**¿El ARI puede ser negativo?**
Sí: significa peor que el azar. 0 equivale a asignar al azar y 1 a coincidir
en todos los pares. Los nombres de los grupos no importan: solo qué puntos
van juntos.

## PCA

**¿PCA escala o solo centra?**
Centra pero no escala. Sin `StandardScaler`, PC1 se lo lleva la variable con
mayor varianza absoluta: en Wine sin escalar, PC1 explica el 99,8 % dominada
por la prolina; escalado, dos componentes explican el 55,4 % y el 95 %
exige 10.

**¿Cuántas componentes hay que quedarse?**
No hay número mágico: se mira el *scree* (el codo) y la varianza acumulada
(90–95 % es lo habitual). Dos componentes si se quiere dibujar; las que
marque el criterio si se quiere comprimir.

**¿Qué es PC1? ¿Cómo se lee?**
La dirección de máxima varianza. Se lee en las cargas (*loadings*): qué
variables pesan, con qué signo. Si alcohol y fenoles pesan juntos y positivo
frente a la acidez, PC1 es, más o menos, «calidad de uva frente a acidez».
Esa lectura con palabras es la que se pide en clase.

**¿PCA antes o después del split?**
Dentro del pipeline: se ajusta solo con entrenamiento y se transforma
validación y test. Un PCA ajustado con todos los datos filtra información
del test en el modelo: es la fuga del cuaderno 13 aplicada a otra pieza.

**¿Qué significa la reconstrucción con `k` componentes?**
Que puedes recomponer los datos desde solo `k` componentes y medir el error
de lo perdido. Cuanto menor `k`, más se deforma la vuelta. Sirve para «ver»
cuánta información conservas (la celda nueva del cuaderno 18 usa `k` de
2, 8, 10 y 13).

**¿PCA sirve para que el clasificador acierte más?**
No necesariamente: PCA comprime varianza, no separabilidad de clases. A
veces ayuda y a veces estorba, porque la dirección de máxima varianza no
tiene por qué ser la que separa las clases. Es descriptivo; si lo que se
busca es separar clases con etiquetas, es otra conversación.

## Clustering y modelado juntos

**¿Puedo usar el clúster como variable para predecir?**
Sí, y es una ampliación que funciona (Lab2). Pero el clustering se ajusta
solo con los datos de entrenamiento y al resto solo se le asigna grupo,
como cualquier transformación del pipeline. Ajustar el clúster con todos
los datos y luego validar es contaminar la validación.

**¿El clustering «predice» para puntos nuevos?**
K-means sí: asigna cada punto nuevo a su centro más cercano. DBSCAN y
HDBSCAN de scikit-learn no tienen `predict` en `sklearn.cluster`
(`approximate_predict` es del paquete independiente `hdbscan` y de cuML).
Con datos nuevos, lo normal en DBSCAN es reajustar o tratarlo como
clasificación sobre las etiquetas aprendidas.
