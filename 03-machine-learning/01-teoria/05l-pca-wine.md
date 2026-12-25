# Extraer variables: PCA con los datos de Wine

Documento de lectura para el cuaderno
[`18-pca-wine.ipynb`](../02-ejemplos/18-pca-wine.ipynb). A diferencia de la guía
de selección de modelos, este texto no acompaña a una sesión: es una **lectura
completa** para hacer antes o después de ejecutar el cuaderno, con las ideas
desarrolladas que en las celdas de Markdown del cuaderno solo quedan apuntadas.

Todas las cifras del texto son las de la ejecución de referencia del cuaderno 18
(semilla 42 en el anexo predictivo, entorno `ud2`, scikit-learn 1.9.1). Cambiar
cualquier constante del cuaderno cambia todas.

## 1. El problema: 13 variables, ¿cuántas dimensiones hacen falta?

Wine describe 178 vinos con 13 medidas químicas: alcohol, ácido málico,
magnesio, prolina, intensidad de color, tono… El cuaderno
[`10-seleccion-variables-ames.ipynb`](../02-ejemplos/10-seleccion-variables-ames.ipynb)
planteaba un problema parecido y lo resolvía con **selección de variables**:
mirar las columnas que hay y decidir cuáles se conservan (por correlación con el
objetivo, por importancia, por redundancia). La guía de referencia de esa idea
es [`05e-seleccion-de-variables.md`](05e-seleccion-de-variables.md).

PCA (Análisis de Componentes Principales) ataca el mismo problema desde el lado
opuesto, y la diferencia merece fijarse bien:

| | Selección (cuaderno 10) | Extracción con PCA (cuaderno 18) |
|---|---|---|
| Qué hace | elige columnas de las existentes | **crea columnas nuevas**, combinaciones lineales de todas |
| Qué conserva | variables originales, interpretables | componentes que mezclan todo |
| Qué pierde | variables descartadas | interpretabilidad directa de cada columna |
| Ejemplo en Wine | descartar una de `flavanoids` / `total_phenols` | fundir ambas en una dirección de PC1 |

El motivo clásico para extraer en vez de seleccionar es la **redundancia**. En
Wine, `flavanoids` y `total_phenols` tienen una correlación de **0,865**: se
miden cosas muy solapadas y una regla de selección tendría que deshacerse de una
de las dos. PCA no se ve obligado a elegir: construye la dirección que resume lo
que ambas comparten. Cuando hay muchas columnas parcialmente redundantes, la
extracción condensa información que la selección desperdicia.

En cambio, si el objetivo es *explicar* («¿qué variables definen un vino
premium?»), la selección casi siempre gana: un componente principal no es una
variable química, es una mezcla de las 13 y responder «PC1 explica el 36 % de la
varianza» no dice todavía qué variable hay que mirar.

## 2. Unidades y escalado: por qué PCA sin escalar mide la prolina

PCA busca **direcciones de máxima varianza**. Y ahí está la trampa: la varianza
de una variable depende de la unidad en que se mida. La tabla de rangos de la
sección 2 del cuaderno lo muestra:

- `proline` (prolina): de 278 a 1680, desviación típica **314,9**.
- `hue` (tono): de 0,48 a 1,71, desviación típica **0,2286**.

La prolina tiene una desviación típica unas **1375 veces** mayor que la del tono.
Si se aplica PCA a los datos crudos, la dirección que maximiza la varianza
aparecerá casi por decreto alineada con la prolina, no porque sea la variable
químicamente más informativa, sino porque es la que tiene los números más
grandes. Y eso es exactamente lo que sale:

- **Sin escalar**: PC1 concentra un **99,81 %** de la varianza y su carga
  dominante es `proline` con **0,9998** (la tabla de cargas de la sección 4 del
  cuaderno lo muestra; las demás cargas son ruido en comparación).
- **Escalando** con `StandardScaler` (media 0 y desviación 1 en cada variable):
  PC1 baja a un **36,20 %** y PC1 + PC2 a un **55,41 %**. La varianza deja de
  ser un artefacto de unidades y empieza a reflejar información repartida entre
  las 13 variables.

El resultado «sin escalar» no es un fallo de PCA: es PCA haciendo lo que se le
pide. La lección operativa es que con variables en unidades distintas,
**escalar es parte de la propia extracción**, no un paso opcional. Solo tendría
sentido omitir el escalado si todas las variables midieran lo mismo en la misma
unidad (por ejemplo, intensidades de píxel de una imagen).

Conviene además notar qué no cambia: el escalado no altera el *conjunto* de
direcciones posibles (el espacio es el mismo), altera cuáles *ganan* el concurso
de varianza. Por eso las dos ejecuciones dan resúmenes tan distintos del mismo
dataset.

**Centrar no es escalar.** PCA siempre centra los datos (resta la media de cada
variable), pero **no escala**: no divide por la desviación típica ni iguala las
unidades. Por eso hace falta un `StandardScaler` previo cuando las unidades
difieren; centrar solo no basta, porque la prolina seguiría teniendo números
miles de veces mayores que el tono.

## 3. Qué hace PCA exactamente, en palabras

En palabras, sin fórmulas: una **componente principal** es una dirección (una
combinación lineal de las variables) elegida para capturar la mayor varianza
posible; la siguiente captura la mayor varianza posible entre las direcciones
ortogonales a la anterior, y así sucesivamente. La **varianza explicada** de una
componente es la fracción de la varianza total que captura esa componente, y la
**varianza acumulada** de las primeras *k* componentes es la suma de sus
fracciones: como las componentes son ortogonales, esas fracciones no se
solapan y se pueden sumar sin contar nada dos veces. Las **cargas**
(`components_`) son los pesos de las variables originales en cada componente:
dicen con qué variables y cuánto se construye cada dirección. Los
**scores** (o proyecciones, lo que calcula `transform`) son las coordenadas de
cada observación en las componentes: para un vino, su par (PC1, PC2) es lo que
se dibuja en el gráfico de la sección 7. El número máximo de componentes es
mín(n − 1, p); en Wine, min(177, 13) = 13, que es el que devuelve el cuaderno.

Sin la formulación algebraica completa, PCA se puede describir en cuatro
propiedades, todas verificables en el cuaderno:

1. **Cada componente es una combinación lineal de las 13 variables**. PC1 es
   algo del tipo `PC1 = 0,44·alcohol − 0,29·malic_acid + … + 0,42·proline`
   (solo como ilustración: los pesos exactos dependen del escalado). Esos pesos
   son las **cargas** (`components_` de scikit-learn) y son lo que se lee en la
   sección 4 del cuaderno.
2. **Los componentes son ortogonales entre sí**: son perpendiculares, con
   correlación 0 entre ellos, y cada uno captura una dirección de información
   nueva, no solapada con los anteriores. Por eso su varianza explicada se puede
   simplemente sumar: al no solaparse, las fracciones no se cuentan dos veces.
3. **Están ordenados por varianza explicada**: PC1 siempre explica igual o más
   que PC2, y así sucesivamente. El orden no es una elección: es el criterio con
   el que se construyen.
4. **Los signos de las cargas son arbitrarios**: el mismo PCA podría devolver
   PC1 con todas las cargas cambiadas de signo y el dataset reconstruido sería
   idéntico. Al leer cargas, importa el patrón de magnitudes, no el signo de una
   variable concreta.

Dos matizes que evitan malentendidos frecuentes:

- PCA **no relaciona X con la etiqueta**. Es *no supervisado*: mira solo las 13
  columnas y su estructura interna. Que las variedades queden separadas en el
  gráfico PC1/PC2 es una consecuencia feliz, no el objetivo del algoritmo.
- PCA **no selecciona variables originales**. Un componente con carga alta en
  muchas variables no «contiene» a ninguna de ellas: es una dirección propia del
  espacio de 13 dimensiones.

## 4. Leer las gráficas del cuaderno

El cuaderno dibuja dos gráficos, con usos distintos.

**El gráfico de varianza acumulada (sección 6)** responde «¿cuántos componentes
hacen falta?». Se lee así: las barras son la varianza de cada componente
individual y la línea roja su suma acumulada; la línea gris discontinua es el
umbral elegido (95 % en la ejecución de referencia). El número de componentes es
el primer punto donde la línea cruza el umbral: **10 componentes** (acumulan
0,9617). El gráfico también deja ver que a partir de ahí cada componente añade
poco: las barras decrecen rápido y la acumulada se aplana.

**El gráfico PC1/PC2 (sección 7)** responde «¿cómo se organiza el dataset en el
plano de las dos primeras direcciones?». Cada punto es un vino; la variedad
aparece **solo como color**, con su leyenda, nunca como texto sobre el punto:
con 178 puntos, las etiquetas por punto serían ilegibles y el color basta para
ver la estructura. Los ejes llevan en su leyenda el porcentaje de varianza de
cada componente: PC1 (36,2 %) y PC2 (19,2 %), en conjunto el 55,4 %.

La comparación entre ambos gráficos es la conclusión fina del cuaderno: los tres
grupos de variedades se separan bastante bien en PC1/PC2, pero ese plano solo
conserva el 55,41 % de la varianza. **«Se ve separado» y «no se pierde
información» son afirmaciones distintas.** El gráfico PC1/PC2 es una visualización
de 2 dimensiones; conservar el 95 % exige 10 componentes. Que la clasificación
sea fácil no equivale a que el problema sea bidimensional.

Para decir qué mide cada eje de ese plano no basta el scatter: hacen falta las
**cargas escaladas**. La sección 7 bis del cuaderno añade una tabla de loadings
de PC1 y PC2 (con los datos ya escalados) ordenada por |PC1|; allí se lee qué
variables definen cada componente, que es lo que la tabla de cargas del PCA
crudo de la sección 4 no puede decir.

## 5. Cuántos componentes conservar: umbral declarado antes de cortar

El criterio del cuaderno es simple y explícito: conservar el número mínimo de
componentes que acumulen un porcentaje objetivo de varianza
(`UMBRAL_VARIANZA`). Con 95 % salen 10 componentes (0,9617); el ejercicio de la
sección 8 pide aflojar a 90 % y salen 8 (0,9202).

Detalles que conviene tener claros sobre ese número:

- **El umbral es una decisión, no un resultado.** No hay una ley que diga que 95
  % es lo correcto: es una convención habitual. Elegir 90 %, 99 % u otro valor
  es una decisión del analista, y el cuaderno la deja en una variable para que
  se vea que el resto de las cifras se mueve con ella.
- **Ganancia de compresión modesta aquí.** Reducir 13 columnas a 10 ahorra poco:
  en este dataset el valor del PCA es sobre todo *descriptivo* (entender la
  estructura, visualizar), no de compresión. En datasets con cientos de columnas
  correlacionadas la misma regla puede pasar de 300 columnas a 20 componentes:
  ahí sí que la reducción es la recompensa.
- **El criterio de varianza no mira la etiqueta.** Es coherente con que PCA sea
  no supervisado, pero significa que puede conservar direcciones que no ayudan a
  clasificar y descartar direcciones que sí ayudaban. Si el objetivo es
  predictivo, el criterio definitivo es otro (sección 6).
- **Procedimiento mecánico:** con el umbral declarado, se conserva el **menor
  *k* cuya varianza acumulada alcanza el umbral**. Ese es todo el algoritmo de
  corte del cuaderno: no hay otro paso entre el gráfico y el número (10 con el
  95 %, 8 con el 90 %).
- **El gráfico tiene nombre: *scree plot*.** Barras de varianza individual y
  línea acumulada; el **codo** (donde la curva «se aplana» y cada componente
  nueva aporta poco) es el criterio visual alternativo para situar el corte, sin
  fijar un porcentaje de antemano. Aquí el umbral declarado manda sobre el codo.
- **Kaiser, una heurística alternativa:** sobre datos estandarizados, quedarse
  con las componentes cuyo autovalor (`explained_variance_`) supera 1 (en Wine
  daría 3). Es solo eso, una heurística: no garantiza alcanzar un porcentaje de
  varianza ni conservar lo que importa para una tarea posterior, así que no
  sustituye al umbral declarado ni a la validación cruzada si hay predicción.
- **Descartar componentes es perder reconstrucción:** con menos componentes ya
  no se puede reconstruir la matriz original, y el error de reconstrucción crece
  con la varianza descartada; el cuaderno lo mide en su nota de reconstrucción.

## 6. PCA descriptivo frente a PCA predictivo: la frontera del cuaderno

El cuaderno 18 separa dos usos con reglas distintas, y la separación es la misma
antifuga que los cuadernos 15 y 16 ya trabajaron.

**Uso descriptivo (secciones 2 a 7).** El PCA se ajusta sobre los 178 vinos.
Es válido porque el objetivo es describir y visualizar: no se va a predecir
nada, no hay partición train/test y el «modelo» no sale del cuaderno. Ajustar el
escalador y el PCA sobre todos los datos aquí no filtra nada: no hay nada que
proteger.

**Uso predictivo (anexo de la sección 9).** En cuanto el PCA alimenta un
clasificador, cambia todo:

- El `StandardScaler` y el `PCA` van **dentro del `Pipeline`**. El cuaderno 16
  demostró por qué con el escalador: si se escala antes de dividir o de validar,
  el pliegue de validación deja de ser «no visto» porque sus medias y
  desviaciones ya entraron en el ajuste. Con PCA es exactamente igual, y además
  el ajuste de PCA **aprende de la varianza de los datos**: ajustarlo con
  pliegues de validación incluidos sería fuga por partida doble.
- El número de componentes se decide **con validación cruzada**, no mirando el
  gráfico de varianza ni el scatter más bonito. El anexo lo demuestra con
  cifras, sobre el mismo split (142/36, estratificado, semilla 42) y los mismos
  5 pliegues que el cuaderno 16, evaluando solo `train`:

  | Pipeline (dentro del `Pipeline`) | F1 macro en CV |
  |---|---|
  | escalador + SVC, sin PCA | 0,9865 ± 0,0167 |
  | escalador + PCA(2) + SVC | 0,9726 ± 0,0252 |
  | escalador + PCA(10) + SVC | 0,9865 ± 0,0167 |

  La lectura: con 10 componentes (el umbral del 95 %) no se pierde nada medible
  —la media coincide exactamente con el pipeline completo—, mientras que las 2
  componentes del gráfico de la sección 7, aunque visualmente separaban los grupos
  bien, pierden señal y la media baja a 0,9726. El criterio de varianza y el
  criterio de clasificación no son el mismo criterio, y en este dataset dan la
  misma respuesta con 10 componentes y respuestas distintas con 2.
- **El anexo no evalúa test.** La comparación se cierra en validación cruzada.
  Es la misma disciplina del cuaderno 16 (test una sola vez, y no para elegir);
  aquí ni siquiera se abre, porque la decisión de este cuaderno es sobre el
  número de componentes, y para eso valen los pliegues del train.

## 7. Límites y cuándo NO usar PCA

Un texto de lectura también debe decir cuándo la herramienta no conviene:

- **Si necesitas explicar decisiones con variables concretas** (regulación,
  auditoría, comunicación con el cliente), PCA estorba: «PC1 con 36 % de la
  varianza» no es una respuesta interpretable. La selección de variables del
  cuaderno 10 es la herramienta correcta ahí.
- **Si las relaciones relevantes son no lineales**, una combinación lineal de
  las variables no las captura. PCA maximiza varianza lineal; direcciones
  curvas se le escapan (hay variantes — kernel PCA, UMAP, t-SNE — pero quedan
  fuera del alcance del cuaderno).
- **Si el dataset es pequeño y limpio**, como Wine con 13 variables, la
  reducción rara vez es necesaria: el anexo muestra que con 10 componentes todo
  queda igual que sin PCA. PCA brilla cuando hay muchas columnas y redundancia,
  no en 13 columnas.
- **PCA es sensible a outliers** y hereda el sesgo del escalador elegido: con
  variables muy asimétricas, un `RobustScaler` u otra transformación previa
  puede cambiar el resultado tanto como el escalado la cambió aquí.
- **Las cargas no son importancias de variables.** Que `proline` domine PC1 sin
  escalar no significa que la prolina sea la variable más importante para
  distinguir vinos: significa que tiene los números más grandes. Concluir
  importancias desde PCA sin controlar unidades es exactamente el error que el
  cuaderno 18 está diseñado para desactivar.

## 8. Mapa del cuaderno y cifras de referencia

| Sección del cuaderno 18 | Qué hay allí | Sección de esta guía |
|---|---|---|
| 1 | variables fijas: `SEED`, `UMBRAL_VARIANZA`, `N_COMPONENTES_GRAFICO` | 5 |
| 2 | `load_wine`, tabla de rangos y desviaciones | 2 |
| 3 | selección frente a extracción; correlación flavanoids/total_phenols 0,865 | 1 |
| 4 | PCA sin escalar: PC1 99,81 %, carga `proline` 0,9998 | 2 |
| 5 | PCA escalado: PC1 36,20 %, PC1+PC2 55,41 % | 2 y 3 |
| 6 | gráfico de varianza acumulada; 10 componentes para el 95 % | 4 y 5 |
| 7 | scatter PC1/PC2 coloreado por variedad (55,4 %) | 4 |
| 8 | ejercicio: `UMBRAL_VARIANZA` de 0,95 a 0,90 (8 componentes, 0,9202) | 5 |
| 9 | anexo predictivo opcional: pipelines con CV sobre train, sin test | 6 |
| 10 | cierre con la tabla de cifras | todas |

Ejercicio (sección 8): cambiar `UMBRAL_VARIANZA` de 0,95 a 0,90 en la celda de
variables y reejecutar esa celda y la del gráfico de varianza. El corte pasa de
10 componentes (0,9617) a 8 (0,9202). Después, devolver 0,95 y reejecutar las
mismas celdas. No toca el anexo predictivo ni los gráficos de la sección 7.

La idea que resume el cuaderno, y que conviene llevarse: **comparar unidades
antes de extraer, declarar el umbral antes de cortar, y decidir el número de
componentes con validación cruzada si el PCA entra en un modelo predictivo.**

## Apéndice. El cálculo de PCA en fórmulas (opcional)

Lectura opcional: no hace falta abrir este apéndice para seguir el cuaderno ni
esta guía. Solo recoge, sin demostraciones, el cálculo que está detrás de lo
dicho en palabras en la sección 3.

Sea *X* la matriz de datos y μ el vector de medias de cada variable. PCA centra
siempre:

- **Datos centrados:** *Xc = X − μ*.
- **Matriz de covarianzas:** *S = (1/(n−1))·XcᵀXc* (con *n* observaciones).
- **Autovalores y autovectores:** *S·vᵢ = λᵢ·vᵢ*, ordenados de mayor a menor
  *λᵢ*; los autovectores *vᵢ* son las direcciones de las componentes (las cargas
  de `components_`) y los autovalores λᵢ son las varianzas absolutas
  (`explained_variance_`).
- **Scores:** *Z = Xc·V*, con *V* la matriz de autovectores como columnas: cada
  fila de *Z* son las coordenadas (proyecciones) de una observación.
- **Varianza explicada de PC*i*:** *λᵢ/Σλ*, que es justo
  `explained_variance_ratio_`; la acumulada de las primeras *k* es la suma de
  esas fracciones, posible sin solapamiento porque los autovectores son
  ortogonales.

En la práctica, sklearn calcula todo esto con una SVD sobre los datos centrados
en vez de descomponer *S*: son vías numéricas equivalentes (los vectores
singulares derechos coinciden con los autovectores) y la de SVD es la más
estable; por eso el solver `auto`, con 178 muestras y 13 variables, la usa y el
resultado es determinista.
