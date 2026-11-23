# Guion 07 — Métricas e ingeniería de características con vuelos

> PIA · UD3 · martes 24/11/2026 · plan previsto, minutos 0–40 de 120. [LOCAL]
>
> Rutas relativas a la raíz de PIA.

## Punto de partida y objetivo

El 23/11 se vieron clasificación con Titanic, regresión con Ames y unión vuelos–meteorología. No consta la ejecución por parejas. Aquí se retoma directamente el dataset de vuelos, **sin repetir la unión del cuaderno 08**.

**Al salir:** explicar por qué acertar casi el 85 % puede ser inútil para detectar retrasos, y crear o interpretar una característica que se pueda calcular antes de la salida. No buscamos demostrar que la transformación mejore el modelo.

## Preparar y abrir, en este orden

| Ruta | Quién y cuándo |
|---|---|
| `03-machine-learning/01-teoria/05c-medidas-de-error.md` | Docente: §2–3 (matriz, exactitud, exhaustividad, F1 y exactitud equilibrada). §5 solo si sale la comparación con el MAE de Ames. |
| `03-machine-learning/02-ejemplos/09-ingenieria-caracteristicas-vuelos.ipynb` | Docente y parejas, si tienen copia: §1–5. Los CSV `vuelos_nyc_enero2013.csv` y `meteo_nyc_enero2013.csv` están en `03-machine-learning/02-ejemplos/datos-vuelos-meteo/`; para una copia plana se pueden poner junto al cuaderno. |
| `03-machine-learning/01-teoria/05d-ingenieria-de-caracteristicas.md` | Consulta docente: §2 (hora cíclica) y §7 (fuga). No leer la guía entera. |

Antes de clase, abrir el 09 con el kernel Python que tenga pandas, NumPy y scikit-learn. **Verificado en `ud2`:** §1–5 funcionan tanto desde el repositorio como con los dos CSV junto al cuaderno; no hace falta red. Los CSV ya están en Moodle según el diario; no dar por distribuido el 09. Si no hay copia para las parejas, proyectar el 09 y hacer la comprobación temporal en un cuaderno propio o sobre la salida proyectada.

## Recorrido lineal (40 min)

| Minutos | Tipo | Resultado |
|---|---|---|
| 0–8 | **EXPLICACIÓN** | La exactitud sola no mide si encontramos retrasos. |
| 8–18 | **DEMOSTRACIÓN** | Se localiza una fuga y se observan las nuevas columnas. |
| 18–34 | **PRÁCTICA GUIADA** | Cada pareja comprueba dos horas y justifica una columna admisible y una descartada. |
| 34–38 | **PUESTA EN COMÚN** | Una métrica justificada y una columna descartada. |
| 38–40 | **CIERRE** | Evidencia guardada y paso al Lab1. |

### 0–8 · EXPLICACIÓN — ¿Qué significa acertar?

**Abrir:** 05c, §2–3. Queremos avisar si un vuelo saldrá **más de 15 min tarde**. En pizarra, usar 100 vuelos ficticios: 85 sin ese retraso y 15 con él. Una regla dice siempre «no». Pedir que rellenen su matriz: **85 VN, 15 FN, 0 VP, 0 FP**. Sale **85 % de exactitud, 0 % de exhaustividad de retrasos y 50 % de exactitud equilibrada**. Nombrar F1 como resumen de precisión y exhaustividad de la clase positiva, sin calcularlo hoy. Pregunta de control: «¿Qué medida miras si lo que te preocupa es perder avisos?». Si preguntan por Ames: allí el MAE se expresa en dólares, no en porcentaje de aciertos.

### 8–18 · DEMOSTRACIÓN — Qué sabe el modelo antes de la salida

**Abrir:** 09, §1–5. Los dos CSV aportan vuelos programados y observaciones por aeropuerto y hora; la unión ya se explicó. Mostrar brevemente el resultado de §1–2: **16 798 vuelos** tras los filtros y **15,3 % de retrasos**. Antes de ejecutar §3–5, preguntar: «Si queremos avisar antes de salir, ¿podemos usar `dep_time` real o `arr_delay`? ¿Están las 23 h y las 0 h realmente lejos?».

Ejecutar hasta §5. Mostrar el *split*, el descarte de columnas posteriores y la creación de `hora_sin`/`hora_cos` a partir de la hora prevista truncada (`time_hour`, UTC). La salida muestra las columnas derivadas en entrenamiento y prueba. **Conclusión:** la pareja seno–coseno conserva la proximidad al cruzar medianoche del reloj usado; eso no prueba una mejora predictiva. El caso usa meteorología observada y partición aleatoria: **es retrospectivo**; no afirmar que sea un sistema de avisos validado ni que el tiempo observado esté disponible para cualquier hora de aviso.

### 18–34 · PRÁCTICA GUIADA — Comprobar, no solo mirar

**Abrir:** 09, §5. En parejas, una persona ejecuta y otra verifica; intercambiar al interpretar. Ejecutar hasta §5 si hay copia. En una celda temporal, usar la fórmula de §5 con `[23, 0, 12]`: comparar la distancia entre los pares `(seno, coseno)` de 23/0 y de 0/12. Si no hay cuaderno, comparar esos puntos en un círculo proyectado. **23/0 están más cerca** (≈0,261 frente a 2). Escribir dos líneas: una característica utilizable antes de la salida y una que descartamos, con el porqué. Si se atascan, dar el par de las 0 h `(0, 1)` y el de las 12 h `(0, −1)`; que sitúen las 23 h.

### 34–38 · PUESTA EN COMÚN

Dos parejas, desde su sitio: una dice qué métrica les alerta de retrasos perdidos y otra qué columna excluiría por fuga.

### 38–40 · CIERRE

Guardar las dos líneas y, si se ejecutó, la pequeña comprobación; **no es una nueva entrega**. Registrar si el grupo ejecutó §5, si solo interpretó la salida o dónde se atascó. Al minuto 40 empezar el guion de películas, aunque queden dudas pendientes.

## Si falta tiempo o falla el entorno

- Conservar la matriz de 100 vuelos y la pregunta «¿se conoce al predecir?». Si falta el kernel, hacer la práctica con el círculo y tres nombres de columna; no contarla como ejecución del cuaderno.
- **No abrir hoy:** `03-machine-learning/01-teoria/05e-seleccion-de-variables.md` y `03-machine-learning/02-ejemplos/10-seleccion-variables-ames.ipynb`. Ingeniería significa crear o transformar variables; selección significa decidir cuáles conservar. Dejar la selección, §6–10 del 09 y la evaluación más amplia para otro momento.
- **Para UD4:** recuperar el contraste entre características manuales y aprendidas, y retomar métricas con `04-deep-learning/01-teoria/03-metricas-evaluacion/002-MetricasPytorchKeras.md` y `04-deep-learning/01-teoria/03-metricas-evaluacion/003-MetricasRegresion.md`. Hoy no recorrer curvas, promedios, ajuste de umbrales ni el protocolo completo.
