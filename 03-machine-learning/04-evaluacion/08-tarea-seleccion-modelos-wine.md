# Tarea — Selección de modelos en Wine (borrador docente)

> **[LOCAL] Borrador sin publicar.** No subir a Moodle ni distribuir como enunciado
> oficial sin autorización expresa. El cuestionario de repaso es independiente
> (`07-seleccion-modelos-wine.gift`) y no forma parte de esta entrega.
>
> Base: cuaderno [`16-seleccion-modelos-wine.ipynb`](../02-ejemplos/16-seleccion-modelos-wine.ipynb)
> y lectura previa en [`05j-seleccion-modelos-wine.md`](../01-teoria/05j-seleccion-modelos-wine.md).
> La primera media hora de la sesión es explicación (15 min) y lectura autónoma
> (15 min); esta tarea ocupa el resto.

## Qué se pide

Trabajo en parejas sobre el cuaderno 16, en tres partes y en este orden. Una
persona ejecuta y otra contrasta cada salida con lo pedido; cambiar de rol
entre la parte A y la parte B.

### Parte A — Ejecución base con evidencia

Ejecutar las secciones 1 a 9 del cuaderno (variables, separación, pipeline,
base, dominios y las dos búsquedas). Dejar la sección 10 sin ejecutar
todavía y registrar en la nota del cuaderno:

- los tamaños del split que imprime la sección 2 (train/test y clases);
- el F1 macro medio y la desviación de la base con `cross_validate` (sección 4);
- la mejor configuración y su F1 macro de cada búsqueda, y cuántas
  configuraciones se evaluaron en cada una (secciones 6 y 7);
- las dos tablas ordenadas de la sección 8, guardadas con salidas visibles.

### Parte B — Variante: presupuesto de 6 a 3

Ejecutar el ejercicio de la sección 11: cambiar `N_ITER = 3` en la sección 1 y
reejecutar esa celda, la de la búsqueda aleatoria (sección 7) y la de la tabla
(sección 8). **No ejecutar todavía la celda de test de la sección 10.** Registrar:

- cuántas configuraciones aparecen ahora muestreadas y cuántos ajustes
  supone la búsqueda;
- la mejor configuración de la variante y su F1 macro, frente a la referencia
  de la parte A;
- una frase que compare cobertura: qué cambió al reducir el presupuesto.

Antes de volver a `N_ITER = 6`, copiar la tabla de la variante en una celda
Markdown o en la nota, porque al reejecutar se sustituye la salida. Restaurar
el presupuesto y reejecutar las mismas celdas.

### Parte C — Reserva final, una sola vez

Después de cerrar la decisión entre los candidatos de las dos búsquedas de referencia (con la
media de validación, sin mirar test), ejecutar la sección 10 una única vez y
registrar el F1 macro en test. Añadir dos o tres frases de interpretación que
respondan al menos a estas dos preguntas:

1. ¿Por qué la cifra de test no coincide con la media de validación cruzada?
2. ¿Qué se rompería si se reejecutara el test con varias configuraciones y se
   eligiera la mejor?

## Tabla de comparación obligatoria

Además de las tablas del cuaderno, la nota debe incluir una tabla propia que
resuma las dos búsquedas de la parte A y la variante de la parte B:

| Búsqueda | Dominio | Candidatos evaluados | Ajustes | Mejor configuración | F1 macro medio ± desviación |
|---|---|---|---|---|---|
| Grid (base) | | | | | |
| Random (base) | | | | | |
| Random (variante, `n_iter=3`) | | | | | |

La fila de la variante debe distinguir claramente que su comparación válida es
con la referencia de validación, no con test.

## Entrega propuesta (borrador)

- El cuaderno 16 ejecutado, guardado y con las salidas visibles de las partes A
  y C, más la nota con la evidencia de B, la tabla de comparación y la interpretación.
- Alternativa de entrega ligera si el entorno falla: la nota con la tabla y las
  cifras copiadas, identificando qué celdas no se pudieron ejecutar y con qué
  evidencia alternativa se cuenta (por ejemplo, una tabla verificada del
  profesorado). No contar esa lectura como ejecución propia.
- Formato y canal por decidir antes de publicar (Moodle o revisión en aula).

## Rúbrica propuesta (sobre 10)

| Criterio | Puntos |
|---|---:|
| Parte A: ejecución base completa con las evidencias pedidas y salidas visibles | 3 |
| Tabla de comparación correcta y coherente con las salidas | 2 |
| Parte B: variante ejecutada, evidencia registrada y lectura de cobertura correcta | 2 |
| Parte C: reserva usada una sola vez, después de cerrar la decisión, e interpretación correcta | 2 |
| Cuaderno devuelto a `N_ITER = 6`, ordenado y sin reejecutar la reserva | 1 |

Indicaciones de corrección (docente): penalizar el uso de la reserva para
desempatar (parte C) como fallo grave del criterio 4; aceptar equivalencias de
redacción en la interpretación si la idea es la del cuaderno; una sola
ejecución no demuestra que una estrategia gane universalmente.

## Retrasos, IA y evaluación por RA/CE

- **Retrasos:** 5 % de la calificación obtenida por cada periodo de 24 h
  iniciado, máximo 35 %, según las
  [normas comunes de entrega y uso de IA](../../docs/normas-entregas-y-uso-de-ia.md).
- **IA:** si se usó IA de forma relevante, declarar dónde y para qué, y aportar
  evidencia de cómo se comprobó, según esas mismas normas. Debe poder
  defenderse la parte ejecutada.
- **RA/CE:** la evidencia de esta tarea permite registrar, según la
  matriz de seguimiento (UD3 como unidad de evidencia primaria, refuerzo en
  RA2 c/d/e), los criterios **RA2 c** (modelo elegido y justificado para el
  problema), **RA2 d** (notebook ejecutable) y **RA2 e** (métricas, análisis de
  resultados y limitaciones). Aplicar pesos de
  `PONDERACION_RA_SENECA_2026_2027.md` en Séneca; el total de la tarea es solo
  de apoyo y no se traslada automáticamente a los CE.
