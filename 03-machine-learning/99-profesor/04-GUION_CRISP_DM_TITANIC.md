# Guion — CRISP-DM con Titanic

> PIA · UD3 · Próxima sesión · **45 min** · Práctica por parejas.

**Punto de partida.** El profesor confirma que se vio `05a`. El primer clasificador se presentó; no se da por ejecutado. Aquí se aplican las seis fases, no se vuelve a leer el texto.

**Meta.** Que cada pareja pueda explicar qué se decidió en cada fase y comparar una referencia sencilla con un clasificador. Mínimo: una predicción, una métrica comparada y un error interpretado.

**Antes de entrar.** Abrir el cuaderno con el entorno `ud3` y comprobar que reconoce el CSV local. Si no usan el repositorio, facilitar cuaderno y CSV juntos por el canal acordado; no depende de Seaborn ni de la red.

**Abrir:** `03-machine-learning/02-ejemplos/02-bloque2-scikitlearn-modelos-basicos.ipynb`, introducción, preparación común y **Titanic**, para proyectar y para las parejas. Datos: `03-machine-learning/03-practicas/titanic.csv`. No abrir Ames ni repetir el recorrido en el cuaderno 01 en este bloque.

| Min | Tipo | Acción y comprobación |
|---|---|---|
| 0–8 | **Explicación** | Leer la entrada del cuaderno y formular el problema: «¿Podemos predecir la supervivencia con información disponible antes del desenlace?». Presentar las seis fases y una vuelta atrás posible: falta una variable fiable, así que se revisan los datos o el objetivo. |
| 8–17 | **Práctica guiada** | En Titanic, cargar los datos, identificar `y` y examinar nulos y clases. Una persona ejecuta y la otra justifica una variable que sí entra y otra que no. |
| 17–33 | **Práctica guiada** | Intercambiar papeles. Separar entrenamiento y prueba, ejecutar el preprocesado y entrenar la referencia y el clasificador. Pregunta antes de avanzar: «¿De qué conjunto sale la mediana de edad?». |
| 33–42 | **Trabajo autónomo** | Comparar resultados en la misma prueba. Elegir un tipo de error de la matriz, explicar qué representa y proponer qué revisar si importa más que el otro. Vale consultar el propio cuaderno. Parar con una explicación por pareja. |
| 42–45 | **Cierre** | Guardar el cuaderno con resultados, una limitación y un siguiente paso. La última fase se concreta en una entrega reproducible; no se despliega un servicio. |

**Si se atascan.** Conservar el orden de preparación y la comparación; recortar la puesta en común, no borrar el tiempo de práctica. Si falla el entorno, proyectar una ejecución y pedir que interpreten una salida; anotar que no hubo ejecución propia.

**Registro.** Práctica de aula, sin nueva entrega. Anotar por separado quién llegó a entrenar y quién pudo interpretar un error.
