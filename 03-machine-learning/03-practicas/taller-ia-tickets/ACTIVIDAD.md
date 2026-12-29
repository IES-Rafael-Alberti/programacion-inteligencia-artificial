# Taller: ¿se resolverá el ticket en más de 24 horas?

Los datos son sintéticos. Queremos hacer una predicción **al abrir** cada ticket.
La fila representa un ticket; el resultado es 1 si tarda más de 24 horas y 0
en caso contrario. Abre `taller-tickets.ipynb` con `tickets.csv` en la misma
carpeta y ejecuta las celdas en orden.

## Antes de empezar: el instante de predicción

La pregunta no es solo «¿qué columna ayuda a acertar?», sino **¿esa información
existía cuando queremos decidir?** En este taller el instante es la apertura
del ticket. Un modelo que se usa al abrir solo puede recibir datos disponibles
en ese momento.

La columna objetivo `resuelto_mas_24h` se conoce después de resolver el ticket:
es lo que queremos aprender a predecir, no una entrada del modelo. `escalado_2h`
aparece dos horas después de la apertura; `valoracion_cierre`, al cerrar.
Pueden servir para investigar qué pasó, pero no para una predicción hecha al
abrir. Si se incluyen, el experimento puede dar una puntuación mejor y aun así
no representar un sistema utilizable en ese instante. A esto lo llamamos fuga
de información.

También hay que respetar el tiempo al separar los datos. El modelo aprende con
tickets anteriores cuyo resultado ya habría madurado en la fecha de corte; los
más recientes se excluyen si todavía no sabemos su resultado. La prueba usa
tickets posteriores al corte: se reserva para evaluar al final y no se usa
para elegir columnas, ajustar el modelo ni tomar decisiones.

**Idea clave:** primero se fija el instante de predicción; después se admiten
solo columnas disponibles entonces y se separa entrenamiento/prueba respetando
ese orden temporal. Una métrica mejor no corrige una entrada que llega tarde.

## Diccionario y disponibilidad

| Campo | Qué representa | Disponible |
|---|---|---|
| `ticket_id` | Identificador; no usar como predictor | Apertura |
| `apertura` | Fecha y hora de apertura; se usa para la partición | Apertura |
| `categoria` | Tipo de incidencia | Apertura |
| `prioridad` | Prioridad asignada inicialmente | Apertura |
| `canal` | Canal de entrada | Apertura |
| `escalado_2h` | Si se escaló antes de cumplirse dos horas | A las dos horas |
| `valoracion_cierre` | Valoración recogida al cerrar el ticket | Después del cierre |
| `resuelto_mas_24h` | Resultado que queremos predecir, no predictor | Tras resolverlo |

En esta simulación todos los tickets tardan **entre 3 y 72 horas** en
resolverse. Al corte del 25 de enero a las 00:00 conocemos el resultado de los
abiertos hasta el 22 de enero a las 00:00, incluido. Se excluyen del
entrenamiento los abiertos después y antes del corte: no sabemos aún si todos
sus resultados habrían madurado. La prueba contiene los abiertos desde el corte,
y se evalúa retrospectivamente cuando ya se conocen sus resultados. No se
ajusta nada con ella.

## Recorrido guiado y ficha individual

No necesitas programar: **no añadas ni cambies código**. Las dos variantes ya
están preparadas. Trabajad por parejas al ejecutar, pero cada persona guarda
sus propias respuestas en una ficha local de texto o papel.

1. **Antes de ejecutar, individual y sin IA:** anota el instante de predicción,
   una columna disponible y una que llega tarde. ¿Qué crees que ocurrirá con el
   F1 al añadir `valoracion_cierre`? ¿Sería válida al abrir? Justifica tu respuesta.
2. **Abrir y preparar, en pareja:** coloca `tickets.csv` junto al cuaderno y
   abre `taller-tickets.ipynb`. Ejecuta en orden la primera celda de código:
   anota el corte y los recuentos de entrenamiento, excluidos y prueba. Comprueba
   con el texto anterior por qué se excluyen esos tickets.
3. **Entrenar, en pareja:** ejecuta la siguiente celda. Anota las columnas de
   cada variante: la segunda, **incorrecta a propósito**, añade únicamente
   `valoracion_cierre`. Ambas usan las mismas filas de entrenamiento, corte,
   tipo y configuración de estimador; aún no se ha evaluado la prueba.
4. **Comparar una sola vez:** tras escribir tu predicción, ejecuta la última
   celda de código. Anota ambos F1 y su diferencia. Ambas predicciones usan las
   mismas filas de prueba y la misma métrica. No cambies el experimento ni
   ajustes el modelo a partir del resultado de prueba.
5. **Auditar y concluir, individual:** contrasta con otra pareja las columnas,
   corte, recuentos y resultados visibles; anotad qué pudisteis comprobar y qué
   no. Explica con tus resultados si se cumplió tu predicción y por qué una
   mejora de F1 no hace válido el modelo con fuga al abrir. Indica dónde
   comprobaste cuándo se conoce `valoracion_cierre`.
6. **Transferencia conceptual, sin implementar:** si se predijera a las dos
   horas, ¿qué campo nuevo sería válido y cuál seguiría siendo posterior? ¿Para
   qué población se haría la predicción —tickets aún abiertos a las dos horas—
   y qué habría que cambiar para entrenar y evaluar esa población?

## Auditoría opcional de IA y evidencia local

Si disponéis de IA, podéis pedirle una explicación de si la valoración de cierre
está disponible al abrir. No le proporcionéis datos personales ni le pidáis que
modifique el cuaderno. Contrastad su respuesta con el diccionario y aceptadla o
rechazadla razonadamente. Si no usáis IA, indicadlo; la conclusión individual
se escribe sin IA. En la ficha anotad también qué comprobasteis y dónde, qué
aceptasteis o rechazasteis y por qué. No guardéis el historial completo del chat.

Conservad localmente la ficha individual y la evidencia visible (por ejemplo,
los recuentos y F1 anotados o una captura); el cuaderno ejecutado puede servir
de apoyo. No hay entrega en Moodle ni nota, salvo decisión docente posterior.
Si no se pudo ejecutar o verificar algo, indicadlo sin inventar resultados.
