# FAQ docente — Codificación, escalado y clases desbalanceadas

Para consultar mientras el alumnado ejecuta los cuadernos. No hace falta
explicar todas las respuestas antes de empezar.

## Codificación

**¿Por qué no pongo JFK = 0, LGA = 1 y EWR = 2?**  
Esos números inventan un orden y una distancia. Un modelo lineal, un algoritmo
de vecinos o un árbol que divida por umbrales puede usar esa estructura
arbitraria. Con pocos niveles sin orden, empieza por one-hot.

**¿Cuándo sí tiene sentido la codificación ordinal?**  
Cuando el orden pertenece al problema: básico, intermedio, avanzado. Define
ese orden explícitamente. Los números conservan el orden, pero no prueban que
el salto entre niveles tenga siempre el mismo efecto.

**¿Puedo usar `LabelEncoder` para un aeropuerto?**  
Está pensado para la etiqueta `y`, no para una columna predictora. Para las
predictoras usa una codificación que refleje el significado de la variable.

**¿Qué pasa con una categoría nueva?**  
Depende del codificador y su configuración. Con one-hot e
`handle_unknown="ignore"` el bloque de esa variable queda a cero. Con
frecuencia, define un valor de respaldo; con codificación por objetivo, suele
usarse una media aprendida en entrenamiento. No reajustes con el test.

**¿Frecuencia y codificación por objetivo son lo mismo?**  
No. Frecuencia dice cuántas veces aparece la categoría; no usa `y`. La
codificación por objetivo resume el resultado observado para la categoría.
Dos categorías igual de frecuentes pueden tener tasas de positivos distintas.

**¿Por qué la codificación por objetivo usa pliegues?**  
Si una categoría aparece una sola vez y su media incluye esa fila, el valor
codificado revela su respuesta. Para las filas de entrenamiento, calcula la
codificación con otras filas; para validación o test usa el mapa aprendido
exclusivamente en el entrenamiento correspondiente.

**¿Y los embeddings?**  
Representan una categoría con un vector cuyos valores se aprenden. Pueden ser
útiles cuando hay muchas categorías y suficientes datos. No son el paso
siguiente obligatorio: se retomarán en redes neuronales.

## Escalado

**¿Estandarizar, min–max y escalar de forma robusta hacen lo mismo?**  
No. La estandarización usa media y desviación típica; min–max usa extremos;
el escalado robusto suele usar mediana y rango intercuartílico. Un valor extremo
afecta de forma distinta a cada método. Robusto no significa eliminarlo.

**¿Min–max garantiza que el test queda entre 0 y 1?**  
No: un dato nuevo puede superar los extremos de entrenamiento. No reajustes
el escalador para esconder esa diferencia.

**¿Qué modelos lo necesitan más?**  
Los modelos basados en distancias y muchos modelos lineales regularizados se
benefician de escalas comparables. Los árboles suelen poder prescindir de ello:
sus cortes dependen del orden de los valores. No escales todo por costumbre.

## Desbalanceo

**¿Hay que equilibrar siempre?**  
No. Mide primero el modelo sin intervenir. Si detecta suficientes positivos al
coste aceptable, tocar pesos o muestras puede empeorar el resultado. Ante la
duda, compara con las mismas particiones y el mismo criterio.

**¿Ponderar, remuestrear y mover el umbral son equivalentes?**  
No. Ponderar cambia cuánto cuentan los errores al ajustar. Remuestrear cambia
los ejemplos que ve el modelo. Mover el umbral cambia qué predicciones se
convierten en avisos sin volver a entrenar. Elige el umbral en validación.

**¿Qué pierdo con submuestreo y qué gano con sobremuestreo?**  
El submuestreo aleatorio quita ejemplos de la clase mayoritaria y puede perder
información. El sobremuestreo aleatorio repite ejemplos de la minoritaria y no
aporta casos nuevos. SMOTE interpola; no garantiza casos plausibles y no debe
aplicarse sin más a códigos de categorías.

**¿Por qué no equilibrar antes de separar?**  
Una copia de una fila podría quedar tanto en entrenamiento como en validación.
Remuestrea solo el entrenamiento de cada pliegue; conserva la distribución
original de validación y test para medir el coste real de los falsos avisos.

**¿Puedo combinar pesos y remuestreo?**  
Depende de cómo se definan los pesos. Si mantienes pesos manuales calculados
sobre la distribución original y luego sobremuestreas, puedes amplificar más
de lo previsto la clase minoritaria. Prueba cada intervención por separado
antes de combinarlas. Comprueba también la calibración si se van a comunicar
probabilidades.
