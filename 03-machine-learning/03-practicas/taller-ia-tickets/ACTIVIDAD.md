# Taller: ¿se resolverá el ticket en más de 24 horas?

Los datos son sintéticos. Queremos hacer una predicción **al abrir** cada ticket.
La fila representa un ticket; el resultado es 1 si tarda más de 24 horas y 0
en caso contrario. Abre `taller-tickets.ipynb` con `tickets.csv` en la misma
carpeta y ejecuta las celdas en orden.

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

## Trabajo

1. **Individual, sin IA:** antes de ejecutar el modelo, decide qué columnas
   pueden usarse al abrir, cuáles no y qué esperas que ocurra al añadir
   `valoracion_cierre`. Justifica la decisión.
2. **Por parejas:** ejecutad el modelo de referencia. Registrad las columnas,
   número de filas, corte, índices de entrenamiento y prueba y F1. Podéis usar
   IA para proponer comprobaciones o código; verificad sus propuestas.
3. **Contraste y auditoría cruzada:** repetid el experimento añadiendo solo
   `valoracion_cierre` a las variables numéricas. Conservad exactamente las
   mismas filas e índices, corte, estimador, configuración y métrica; no
   reentrenéis con la prueba. Mostrad ambos resultados y explicad si la
   comparación respalda vuestra predicción y si ese segundo modelo sería
   válido al abrir el ticket. Otra pareja debe poder repetir la comprobación.
4. **Cierre escrito individual, sin IA:** usando vuestros resultados concretos,
   explicad qué cambió y por qué. Si el F1 sube de 0,504 a 0,848, ¿por qué
   no elegiríais ese modelo para clasificar tickets al abrirlos? Señalad dónde
   comprobasteis cuándo se conoce la valoración de cierre y qué diferencia
   observasteis entre vuestros dos experimentos.

   Si en lugar de la apertura se predijera a las dos horas, ¿qué campo nuevo
   sería válido y cuál seguiría siendo posterior? Indicad para qué población se
   haría la predicción: los tickets aún abiertos a las dos horas, no
   necesariamente todos los abiertos. ¿Qué cambiaríais para entrenar y evaluar
   esa nueva población?

## Bitácora individual

No entregues el historial completo del chat. Si no usaste IA, indícalo y
explica tus propias decisiones y comprobaciones en las mismas casillas.

- **Qué decidí antes de usar IA:** …
- **Qué delegué en IA (o «no usé IA»):** …
- **Qué comprobé y dónde está la evidencia:** …
- **Qué acepté o rechacé y por qué:** …
