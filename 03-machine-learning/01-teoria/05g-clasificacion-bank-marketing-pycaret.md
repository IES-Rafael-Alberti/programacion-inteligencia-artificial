# Bank Marketing: clasificación con PyCaret sin mirar el futuro

## 1. Qué queremos predecir

Imagina que, **antes de llamar**, un banco quiere priorizar los contactos con más probabilidad de contratar un depósito a plazo. El cuaderno usa `bank-additional-full.csv`, una de las versiones del [dataset Bank Marketing de UCI](https://archive.ics.uci.edu/dataset/222/bank+marketing). Cada fila es un registro de la campaña, no necesariamente un cliente distinto. El fichero incluye 41 188 registros, 20 variables de entrada y el resultado `y`: `yes` si hubo contratación y `no` si no la hubo.

| Campo | Qué representa | Decisión en este ejemplo |
|---|---|---|
| `age`, `job` | Edad y ocupación | Son predictoras si están disponibles antes de llamar. |
| `previous`, `poutcome` | Contactos y resultado de campañas anteriores | Solo se pueden usar si ese historial ya está disponible. |
| `duration` | Duración en segundos del último contacto | Se excluye: no se conoce antes de la llamada que se quiere priorizar. |
| `y` | Contratación del depósito | Es la etiqueta, no una predictora: `yes` → 1, `no` → 0. |

El ejemplo trabaja con el **CSV original** (separado por `;`), no con la variante `dirty`. `unknown` es una categoría que indica información desconocida; no significa automáticamente que una fila deba eliminarse.

## 2. Por qué el 88,7 % de acierto puede ser engañoso

Hay **4 640 contrataciones (11,3 %)** y **36 548 no contrataciones (88,7 %)**. En el conjunto completo, la regla «decir siempre no» acertaría el 88,7 %, pero detectaría **cero contrataciones**. Su exhaustividad (*recall*) para la clase positiva y su F1 son cero. El cuaderno vuelve a calcular esa referencia en la reserva, cuya proporción puede variar ligeramente.

- **Exhaustividad (`recall`)**: de quienes sí contrataron, ¿a cuántos señaló el modelo? `VP / (VP + FN)`.
- **Precisión**: de quienes señaló el modelo, ¿cuántos contrataron? `VP / (VP + FP)`. Predecir «sí» para todo el mundo elevaría el *recall*, pero no ayudaría a priorizar contactos.
- **F1**: combina precisión y exhaustividad mediante su media armónica. Lo usamos para ordenar los candidatos, no como sustituto de mirar qué errores comete el modelo ni como medida directa del coste de una campaña.

## 3. Cómo evitamos la fuga de información

1. **Fijar primero el momento de predicción.** Quitamos `duration` antes de separar los datos. Si el CSV dice que una llamada duró ocho minutos, ese dato puede servir para analizar llamadas ya hechas, no para decidir a quién llamar. Para un despliegue habría que comprobar también cuándo se conocen el canal y la fecha previstos, el contador de contactos y los indicadores publicados en cada momento.
2. **Separar una reserva que no intervenga en la selección.** La partición y los pliegues estratificados conservan aproximadamente la proporción de positivos. El preprocesado que aprende de los datos se ajusta dentro del flujo de PyCaret, con las filas de entrenamiento de cada pliegue. No se usa la reserva para ajustar transformaciones, elegir modelo o cambiar su umbral.
3. **No confundir el ejercicio con una validación de campaña futura.** El CSV viene ordenado por fecha, pero el ejemplo hace una partición aleatoria estratificada para practicar la comparación. Para estimar rendimiento futuro convendría reservar un periodo posterior y, si existe un identificador fiable, evitar que los contactos del mismo cliente se repartan entre entrenamiento y prueba.

## 4. Comparar familias de clasificadores y leer la matriz

Abre `03-machine-learning/02-ejemplos/14-pycaret-clasificacion-bank-marketing.ipynb` con el entorno `ud3-pycaret`. El CSV debe estar disponible en `03-machine-learning/05-recursos/datos/bank-additional-full.csv` o junto al cuaderno. La copia local no está versionada; si no la tienes, la ficha de UCI identifica el fichero exacto.

1. **`setup`** configura el objetivo binario, la partición estratificada y tres pliegues de entrenamiento. No cambiamos el balance de clases ni ajustamos el umbral.
2. **`compare_models`** compara regresión logística, vecinos, naive Bayes, árbol, bosque aleatorio y LightGBM, con un clasificador trivial como referencia y los mismos pliegues para todos. Se elige el de mayor **F1 medio en validación cruzada** y se leen también la precisión y el *recall*. No son todavía cifras de prueba. Si interesa detectar más contrataciones, fíjate en el *recall* y en su coste en falsos positivos; no cambies el criterio al ver la reserva.
3. **`predict_model`** predice en la reserva solo con el modelo elegido. Se calcula su F1, su *recall* y la matriz con `0 = no`, `1 = sí`. Filas: realidad. Columnas: predicción.

| | Predice no (0) | Predice sí (1) |
|---|---|---|
| **No contrató (0)** | Verdadero negativo | Falso positivo: contacto marcado que no contrata |
| **Sí contrató (1)** | Falso negativo: contratación que el modelo no detecta | Verdadero positivo |

**Pregunta de cierre:** ¿cuántas contrataciones se nos escapan según la matriz? ¿Qué significa eso incluso si el F1 supera el de la regla «siempre no»? Una predicción de contratación no demuestra que la llamada *cause* la contratación.

Para repasar las fórmulas, consulta [Medidas de error en clasificación y regresión](05c-medidas-de-error.md). Este ejemplo no sustituye las prácticas de Bank Marketing ni crea una entrega.
