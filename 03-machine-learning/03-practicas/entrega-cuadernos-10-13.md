# Tarea UD3 — Ejecutar cuatro cuadernos y explicar los resultados

**Entrega un único ZIP** con los cuadernos **10, 11, 12 y 13** ejecutados y un
archivo `conclusiones.md`. No basta con ejecutar las celdas: explica qué
observaste y señala la salida que respalda cada conclusión.

## Antes de empezar

Descarga los cuadernos de **Moodle → UD03 → Ejemplos → `02-ejemplos`**. Abre
cada uno en Jupyter o VS Code con un kernel que tenga pandas, NumPy y
scikit-learn. Ejecuta las celdas en orden y guarda las salidas.

| Cuaderno | Datos necesarios |
|---|---|
| `10-seleccion-variables-ames.ipynb` | Descarga **`train.csv`** de [House Prices en Kaggle](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/data), tras aceptar las reglas, y colócalo junto al cuaderno. No lo incluyas en la entrega. |
| `11-codificacion-y-escalado.ipynb` | Ningún CSV: genera sus propios datos. |
| `12-clases-desbalanceadas.ipynb` | Ningún CSV: genera sus propios datos. |
| `13-fuga-de-datos-vuelos.ipynb` | Descarga **`vuelos_nyc_enero2013.csv`** de `datos-vuelos-meteo/` en Moodle y colócalo junto al cuaderno. No necesita el CSV meteorológico. |

## Qué escribir en `conclusiones.md`

Usa cuatro apartados numerados, uno por cuaderno. En cada uno, escribe unas
pocas líneas con una observación, una evidencia concreta y su interpretación.

| Cuaderno | Preguntas que debes responder |
|---|---|
| **10 · Selección de variables** | Compara el MAE medio de validación de un método de selección con el de usar todas las columnas. Indica ambos valores en dólares y di si la selección mejoró el resultado. Explica con tus palabras qué puntúa el filtro `f_regression` y por qué una asociación negativa fuerte puede quedar entre las primeras. |
| **11 · Codificación y escalado** | Elige una variable categórica del ejemplo y justifica cómo la codificarías. Luego compara dos escaladores con el precio atípico: señala una diferencia visible en la tabla y explica por qué aparece. |
| **12 · Clases desbalanceadas** | Compara el modelo sin ponderar con una intervención. Cita la **precisión** y la **exhaustividad** de ambos. Si te preocupa no detectar impagos, ¿qué elegirías y qué coste tendría en falsos avisos? Explica por qué no se remuestrea la validación. |
| **13 · Fuga de datos** | Anota el F1 de A y B. Identifica qué información extra usa B, cuándo se conoce y cuál de los dos podrías usar para avisar antes de la salida. Explica por qué separar los vuelos por fechas no evita esta fuga. |

## Comprobación antes de entregar

- [ ] El ZIP contiene los cuatro `.ipynb` con **tus salidas guardadas** y
  `conclusiones.md`. No adjuntes CSV, entornos virtuales ni credenciales.
- [ ] Cada conclusión se apoya en un valor, una tabla o una salida de tu
  ejecución. No pegues todas las salidas en el informe.
- [ ] Si un cuaderno se bloquea, comunica la incidencia, anota la celda, el
  mensaje y qué intentaste. Entrega lo que sí ejecutaste y no inventes cifras.
- [ ] Si usaste IA de forma relevante, declara para qué la usaste y cómo
  comprobaste sus propuestas, según las
  [normas comunes de entrega y uso de IA](../../docs/normas-entregas-y-uso-de-ia.md).
