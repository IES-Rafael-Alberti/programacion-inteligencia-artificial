# Guion — Laboratorio guiado de fuga con tickets (PIA · UD3)

> Sesión formativa de 90 minutos, sin fecha de aula fijada. Sin calificación.
> Rutas relativas a la raíz de PIA.

## 1. Punto de partida confirmado

El grupo ya vio la demo de fuga con vuelos. Se recupera una sola comprobación de
esa demo; no se vuelve a impartir la teoría. El caso nuevo consiste en avisar,
al abrir un ticket, si su resolución tardará **más de 24 horas**.

## 2. Objetivo

Que cada estudiante sepa decidir qué información existe cuando se hace la
predicción, comparar dos variantes ya preparadas y justificar con evidencia por qué una
columna debe excluirse. Mínimo: registrar ambos resultados y una conclusión
individual; si falla la ejecución, distinguir lo observado en el respaldo docente.
No se busca mejorar el modelo ni ajustar hiperparámetros.

## 3. Preparación previa

- Llevar la carpeta de la práctica completa: el CSV debe viajar con el cuaderno.
- Usar el entorno `ud3` existente; comprobar el kernel y abrir el cuaderno en su
  propia carpeta antes de clase. No hacen falta GPU ni servicios de datos.
- Tener una ejecución docente de respaldo para un fallo de entorno. La IA es opcional: se puede auditar una explicación, sin generar ni modificar
  código; si no está disponible, se declara no uso y se contrasta entre parejas. Usar solo datos sintéticos.
- El canal de reparto y la carpeta de conservación quedan por decidir. No hay
  entrega formal en Moodle: la evidencia se conserva localmente durante la
  sesión según `ACTIVIDAD.md`, salvo que el profesor indique otro destino.

## 4. Materiales en orden de apertura

| Orden | Ruta desde PIA | Uso |
|---|---|---|
| 1 | `03-machine-learning/02-ejemplos/13-fuga-de-datos-vuelos.ipynb` | Profesor: recuperar solo el contraste ya conocido; usar la salida previa o explicarla en pizarra. |
| 2 | `03-machine-learning/03-practicas/taller-ia-tickets/ACTIVIDAD.md` | Alumnado: diccionario, consignas, bitácora y preguntas de cierre. |
| 3 | `03-machine-learning/03-practicas/taller-ia-tickets/taller-tickets.ipynb` | Alumnado: ejecutar las dos variantes ya preparadas sin programar. Dejar `tickets.csv` en la misma carpeta. |

No abrir Lab1 ni el capstone Películas: son recorridos distintos.

## 5. Cronograma

| Minutos | Tipo | Evidencia |
|---|---|---|
| 00–10 | Explicación breve + demostración | Instante de predicción, disponibilidad de columnas y corte temporal; contraste conocido de vuelos. |
| 10–25 | Trabajo autónomo individual, sin IA | Contrato de columnas y predicción del efecto del cambio. |
| 25–35 | Práctica guiada en parejas | Corte temporal, etiquetas maduras y entrenamiento de ambas variantes. |
| 35–55 | Práctica guiada en parejas | Comparación final controlada y resultados anotados. |
| 55–80 | Práctica guiada y puesta en común por parejas | Auditoría cruzada y, opcionalmente, de una explicación de IA. |
| 80–90 | Cierre individual, sin IA | Respuestas escritas sobre el trabajo propio y transferencia a las dos horas. |

## 6. Desarrollo lineal

### 00–10 · EXPLICACIÓN BREVE + DEMOSTRACIÓN — Instante de predicción

Antes de abrir el caso, explicar en tres ideas:

1. **Fijar el instante:** aquí se decide al abrir el ticket. La pregunta es qué
   información existe en ese momento, no qué columnas correlacionan más con el
   resultado.
2. **Separar entradas de resultado:** `resuelto_mas_24h` es la etiqueta que se
   quiere predecir; `escalado_2h` y `valoracion_cierre` llegan después. Usarlas
   al abrir produce fuga de información: la métrica puede subir, pero el modelo
   no podría recibir esos valores cuando se le necesita.
3. **Respetar el tiempo:** entrenar solo con etiquetas que ya habrían madurado
   en el corte, excluir las que aún no se conocen y reservar los tickets
   posteriores para una evaluación final, sin ajustarse a ellos.

No presentar una clase nueva de métricas ni repetir teoría completa. Abrir
`ACTIVIDAD.md` en «Antes de empezar: el instante de predicción» y recorrer la
tabla de disponibilidad.

#### Demostración con vuelos

Proyectar la comparación del cuaderno 13 o reconstruirla en pizarra. Situación:
queremos anticipar un retraso antes de conocer lo ocurrido en el vuelo. Mostrar
una medida posterior a la salida, en minutos; antes de mirar el resultado,
preguntar si existía al hacer la predicción. Recuperar la conclusión de la
demo: **una métrica mejor no valida una entrada que no estará disponible**.
No ejecutar el cuaderno completo. Pasar inmediatamente a tickets.

### 10–25 · TRABAJO AUTÓNOMO — Decidir antes de ejecutar

Abrir el diccionario y la ficha. Cada persona anota el instante de predicción,
la definición exacta de la etiqueta, una entrada permitida, otra rechazada y
cuándo se conoce cada una. Anticipa qué pasaría si se introdujera una columna
posterior al cierre. *«Si al abrirse el ticket falta ese valor, ¿cómo podría
usarlo el modelo en producción?»* No se consulta IA en este bloque.

### 25–35 · PRÁCTICA GUIADA — Partición y entrenamiento

En parejas, abrir `taller-tickets.ipynb` con `tickets.csv` en la misma carpeta.
Ejecutar la primera celda de código y anotar corte y recuentos. Una persona maneja
el cuaderno; la otra comprueba con el diccionario y la explicación de maduración
por qué se excluyen filas. Ejecutar la segunda celda: entrena ambas variantes
con la misma máscara, antes de evaluar la prueba. Comprobar las listas de
columnas impresas. No escribir ni modificar código. Intercambiar roles.

### 35–55 · PRÁCTICA GUIADA — Comparación final

Comprobar que cada persona ha anotado su predicción antes de ver los resultados.
Ejecutar la última celda de código una sola vez: anotar ambos F1 y su diferencia.
Las variantes comparten filas, corte, configuración del estimador y métrica;
la única entrada añadida es `valoracion_cierre`, **INCORRECTA A PROPÓSITO**
para una predicción al abrir. No ajustar ni elegir columnas usando la prueba.
Punto de comprobación: ambas cifras y la columna añadida constan en la ficha.

### 55–80 · PRÁCTICA GUIADA Y PUESTA EN COMÚN — Auditar

Durante 20 minutos, otra pareja contrasta las columnas, el corte, los recuentos
y las salidas; indica en la ficha qué comprobó y qué no pudo comprobar. Si se
usa IA, pedir solo una explicación sobre la disponibilidad de la valoración,
contrastar con el diccionario y aceptarla o rechazarla con motivos; no pedir ni
aplicar cambios de código. Si no se usa, anotarlo. Dedicar cinco minutos a que
dos parejas expliquen desde su sitio una comprobación y su conclusión. Una
métrica mayor no convierte en válida una entrada que aún no existe.

### 80–90 · CIERRE — Transferencia individual

Responder sin IA a las preguntas escritas de la ficha sobre el trabajo propio.
Preguntar: «¿Por qué no elegirías el modelo con fuga para clasificar tickets
al abrirlos, incluso si su F1 es mayor?». Pedir que localicen dónde comprobaron
cuándo se conoce la valoración y contrasten sus propios resultados. La puntuación
más alta procede de una variable que no está disponible al predecir.
Para la variante de las dos horas (transferencia conceptual, no implementada):
¿qué campo de seguimiento ya podría conocerse, cuál seguiría siendo posterior
y qué tickets se evaluarían si el aviso solo se emite para los que siguen
abiertos? Pedir una justificación con el momento de disponibilidad, no solo el
nombre de la columna.

## 7. Contingencia

Si falta tiempo, recortar la puesta en común pero conservar al menos una
verificación por otra pareja y las respuestas individuales. Si falla el kernel,
usar la copia ejecutada del profesor para localizar evidencias y marcar el
contraste como **no ejecutado por el alumnado**. Si falla la IA, la auditoría se realiza entre parejas y se declara no uso.

**Referencia solo docente:** en `ud3`, desde carpeta plana, se obtuvieron 505
filas de entrenamiento, 71 excluidas por maduración y 192 de prueba; F1 de
**0,504** sin fuga y **0,848** con `valoracion_cierre`. Son resultados de un ensayo anterior, no una ejecución de esta versión del cuaderno. El contraste ilustra la fuga en datos sintéticos; no
valida un modelo para tickets reales.

## 8. Cierre y registro

Guardar localmente la ficha individual y la evidencia de recuentos y resultados;
el cuaderno ejecutado puede servir de apoyo. No hay nota ni entrega
formal en Moodle; el canal/carpeta definitiva se decide antes de repartir el
material. Tras la clase, registrar solo
lo que se confirme: si se ejecutaron base y contraste, si hubo revisión cruzada
y si se llegó a las preguntas individuales; no confundir demostración docente
con ejecución del alumnado.
