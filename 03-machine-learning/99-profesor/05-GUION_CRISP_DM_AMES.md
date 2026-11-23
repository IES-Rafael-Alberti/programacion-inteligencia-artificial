# Guion — CRISP-DM con Ames Housing

> PIA · UD3 · Próxima sesión · **35 min** · Práctica por parejas.

**Punto de partida.** El marco CRISP-DM se vio en `05a`. Este bloque no necesita salidas de Titanic: se puede impartir por separado recordando en una frase objetivo, datos, preparación, modelado, evaluación y entrega.

**Meta.** Estimar un precio, justificar dos tratamientos distintos de ausentes y comparar el error en dólares frente a una referencia. Mínimo: justificar un tratamiento y explicar el MAE.

**Antes de entrar.** Abrir el bloque Ames con `ud3`. Comprobar el CSV local en `03-machine-learning/03-practicas/actividades/house-prices-kaggle/data/train.csv` o preparar una alternativa de acceso legítimo antes de clase. No dar por distribuida la copia local ni depender de descargarla en el aula.

**Abrir:** `03-machine-learning/02-ejemplos/02-bloque2-scikitlearn-modelos-basicos.ipynb`, bloque **Ames Housing**, para proyectar y para las parejas. Si se abre con un kernel nuevo, ejecutar primero la preparación común; saltar Titanic. No abrir GridSearch.

| Min | Tipo | Acción y comprobación |
|---|---|---|
| 0–5 | **Explicación** | Acordar la pregunta: «¿A qué precio se vendería una vivienda con características conocidas?». Una fila es una vivienda vendida; `SalePrice` es un importe, no una clase. |
| 5–16 | **Práctica guiada** | Ejecutar carga e inspección. Por parejas, distinguir «no hay garaje» de «no consta la longitud de frente». En el CSV local hay 81 casos sin tipo de garaje y con área cero, y 259 frentes sin medida. Revisar de dónde aprende sus valores el preprocesado. |
| 16–25 | **Práctica guiada** | Cambiar de teclado y ajustar la referencia y el regresor. Comparar su MAE en la misma prueba; leer el resultado en dólares, no como porcentaje. |
| 25–32 | **Trabajo autónomo** | Con las predicciones ya obtenidas, identificar una vivienda con error grande y redactar una hipótesis que habría que comprobar. No cambiar el modelo mirando la prueba. Parar con una interpretación y una limitación. |
| 32–35 | **Cierre** | Guardar la comparación y la conclusión. Si el error no es aceptable para el uso, indicar a qué fase se volvería. |

**Si se atascan.** Conservar la distinción entre ausentes y la interpretación del MAE. Si falta el CSV y tampoco funciona la alternativa, trabajar con las salidas de una ejecución docente preparada; no anotar práctica como ejecutada.

**Registro.** Práctica de aula, sin nueva entrega. Distinguir ejecución, explicación del MAE y análisis del error.
