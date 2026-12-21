# Guion — Auditar una propuesta de IA con tickets (PIA · UD3)

> Sesión formativa de 90 minutos, sin fecha de aula fijada. Sin calificación.
> Rutas relativas a la raíz de PIA.

## 1. Punto de partida confirmado

El grupo ya vio la demo de fuga con vuelos. Se recupera una sola comprobación de
esa demo; no se vuelve a impartir la teoría. El caso nuevo consiste en avisar,
al abrir un ticket, si su resolución tardará **más de 24 horas**.

## 2. Objetivo

Que cada estudiante sepa decidir qué información existe cuando se hace la
predicción, delegar una modificación concreta y aceptar o rechazar el resultado
con evidencia. Mínimo: justificar una columna excluida y defender la decisión
con una comprobación reproducible, aunque el contraste no llegue a ejecutarse.
No se busca mejorar el modelo ni ajustar hiperparámetros.

## 3. Preparación previa

- Llevar la carpeta de la práctica completa: el CSV debe viajar con el cuaderno.
- Usar el entorno `ud3` existente; comprobar el kernel y abrir el cuaderno en su
  propia carpeta antes de clase. No hacen falta GPU ni servicios de datos.
- Tener una ejecución docente de respaldo para un fallo de entorno. La IA del
  alumnado, si no está disponible, se sustituye por revisión humana del mismo
  cambio, no por una bitácora de uso ficticia. Usar solo datos sintéticos.
- El canal de reparto queda por decidir. No hay entrega formal en Moodle.

## 4. Materiales en orden de apertura

| Orden | Ruta desde PIA | Uso |
|---|---|---|
| 1 | `03-machine-learning/02-ejemplos/13-fuga-de-datos-vuelos.ipynb` | Profesor: recuperar solo el contraste ya conocido; usar la salida previa o explicarla en pizarra. |
| 2 | `03-machine-learning/03-practicas/taller-ia-tickets/ACTIVIDAD.md` | Alumnado: diccionario, consignas, bitácora y preguntas de cierre. |
| 3 | `03-machine-learning/03-practicas/taller-ia-tickets/taller-tickets.ipynb` | Alumnado: ejecutar la base y preparar el contraste. Dejar `tickets.csv` en la misma carpeta. |

No abrir Lab1 ni el capstone Películas: son recorridos distintos.

## 5. Cronograma

| Minutos | Tipo | Evidencia |
|---|---|---|
| 00–10 | Demostración | Una columna de vuelos admitida o rechazada según el momento de predicción. |
| 10–25 | Trabajo autónomo individual, sin IA | Contrato de columnas y predicción del efecto del cambio. |
| 25–35 | Práctica guiada en parejas | Referencia sin fuga, corte temporal y etiquetas maduras comprobadas. |
| 35–55 | Trabajo autónomo en parejas, IA asistente | Contraste controlado y bitácora individual. |
| 55–80 | Práctica guiada y puesta en común por parejas | Otra pareja reproduce o señala exactamente qué no pudo verificar. |
| 80–90 | Cierre individual, sin IA | Respuestas escritas sobre el trabajo propio y transferencia a las dos horas. |

## 6. Desarrollo lineal

### 00–10 · DEMOSTRACIÓN — Recordatorio con vuelos

Proyectar la comparación del cuaderno 13 o reconstruirla en pizarra. Situación:
queremos anticipar un retraso antes de conocer lo ocurrido en el vuelo. Mostrar
una medida posterior a la salida, en minutos; antes de mirar el resultado,
preguntar si existía al hacer la predicción. Recuperar la conclusión de la
demo: **una métrica mejor no valida una entrada que no estará disponible**.
No ejecutar el cuaderno completo. Pasar inmediatamente a tickets.

### 10–25 · TRABAJO AUTÓNOMO — Decidir antes de delegar

Abrir el diccionario y la ficha. Cada persona anota el instante de predicción,
la definición exacta de la etiqueta, una entrada permitida, otra rechazada y
cuándo se conoce cada una. Anticipa qué pasaría si se introdujera una columna
posterior al cierre. *«Si al abrirse el ticket falta ese valor, ¿cómo podría
usarlo el modelo en producción?»* No se consulta IA en este bloque.

### 25–35 · PRÁCTICA GUIADA — Establecer la referencia

En parejas, ejecutar la ruta base del cuaderno. Una persona maneja el cuaderno;
la otra localiza el corte y comprueba que las etiquetas de entrenamiento ya
eran observables en ese momento. Anotar los tamaños, la métrica de referencia
y dónde se ve que no se ha ajustado el modelo con el conjunto de prueba.
Intercambiar roles para el siguiente bloque. Si hay duda con una fecha, seguir
un ticket concreto desde su apertura hasta su cierre.

### 35–55 · TRABAJO AUTÓNOMO — Delegar un solo cambio

> Pedid a la IA una modificación mínima para añadir una única columna posterior
> al cierre a una **copia** del experimento. No puede cambiar las filas, los
> conjuntos, el estimador ni la métrica. Antes de ejecutar, revisad el cambio.

Rotular la variante **INCORRECTA A PROPÓSITO**. Guardar qué se delegó, qué
cambió, qué se comprobó y qué se aceptó o rechazó. Cada persona declara uso
o no uso de IA y completa su propia ficha; no se pide el chat. Parar cuando se
puedan mostrar dos resultados comparables o un impedimento reproducible.
Si el asistente propone reescribir el cuaderno, rechazarlo y pedir solo el cambio.

### 55–80 · PRÁCTICA GUIADA — Auditoría cruzada y puesta en común

Intercambiar la evidencia con otra pareja. En 20 minutos, verificar que son las
mismas filas en ambos experimentos, que las etiquetas de entrenamiento se
conocían en el corte, que la variante cambia solo una columna y que el valor
añadido aún no existía al abrir. Reejecutar si es posible; si no, señalar qué
no se pudo verificar. Reservar los últimos cinco minutos para que dos parejas
expliquen desde su sitio una comprobación y un cambio que aceptarían o
rechazarían. **Lo que se rechaza para producción es la columna, aunque el
resultado experimental se conserve como evidencia de la fuga.**

### 80–90 · CIERRE — Transferencia individual

Responder sin IA a las preguntas escritas de la ficha sobre el trabajo propio.
Preguntar: «Si el F1 sube de 0,504 a 0,848, ¿por qué no elegirías ese modelo
para clasificar tickets al abrirlos?». Pedir que localicen dónde comprobaron
cuándo se conoce la valoración y contrasten sus propios resultados. La puntuación
más alta procede de una variable que no está disponible al predecir.
Para la variante de las dos horas: ¿qué campo de seguimiento ya podría
conocerse, cuál seguiría siendo posterior y qué tickets se evaluarían si el
aviso solo se emite para los que siguen abiertos? Pedir una justificación con
el momento de disponibilidad, no solo el nombre de la columna.

## 7. Contingencia

Si falta tiempo, recortar la puesta en común pero conservar al menos una
verificación por otra pareja y las respuestas individuales. Si falla el kernel,
usar la copia ejecutada del profesor para localizar evidencias y marcar el
contraste como **no ejecutado por el alumnado**. Si falla la IA, otra pareja
propone el cambio, se conserva la verificación y se declara no uso.

**Referencia solo docente:** en `ud3`, desde carpeta plana, se obtuvieron 505
filas de entrenamiento, 71 excluidas por maduración y 192 de prueba; F1 de
**0,504** sin fuga y **0,848** con `valoracion_cierre`. La pregunta de cierre
incluye estas cifras: pedir al alumnado que no lea ese apartado hasta haber
formulado su predicción. El contraste ilustra la fuga en datos sintéticos; no
valida un modelo para tickets reales.

## 8. Cierre y registro

Guardar el cuaderno con la base y el contraste separados y la ficha individual
con su evidencia. No hay nota ni entrega formal. Tras la clase, registrar solo
lo que se confirme: si se ejecutaron base y contraste, si hubo revisión cruzada
y si se llegó a las preguntas individuales; no confundir demostración docente
con ejecución del alumnado.
