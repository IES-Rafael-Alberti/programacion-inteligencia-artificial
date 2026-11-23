# Guion — Construir un dataset con vuelos y meteorología

> PIA · UD3 · Próxima sesión · **85 min** · Práctica por parejas, independiente de Titanic y Ames.

**Punto de partida.** El grupo tiene práctica previa de EDA y combinación de datos. Esta vez no recibe la tabla final: construye y comprueba una propia. Las películas quedan para el laboratorio del alumnado.

**Meta.** Obtener una tabla con una fila por vuelo, procedencia documentada y una unión comprobable. Mínimo: justificar la clave y detectar qué filas quedan sin correspondencia. No se entrena un modelo.

**Antes de entrar.** Abrir con `ud3` y localizar los dos CSV. Si se trabaja sin el repositorio, preparar el cuaderno y su carpeta de datos juntos. El recorrido no necesita acceso a una API en clase.

**Abrir:** `03-machine-learning/02-ejemplos/08-construir-dataset-vuelos-meteo.ipynb`, para proyectar y para las parejas. Entradas y procedencia en `03-machine-learning/02-ejemplos/datos-vuelos-meteo/`. Consulta docente si hace falta: [guía 06](../01-teoria/06-guia-creacion-datasets-propios.md), secciones 1–8.

| Min | Tipo | Acción y comprobación |
|---|---|---|
| 0–8 | **Explicación** | «Queremos analizar los retrasos de salida junto con las condiciones meteorológicas del aeropuerto». Definir una fila, población y variable de interés. ¿Necesitamos una tabla nueva o ya hay una que sirva? |
| 8–23 | **Práctica guiada** | Abrir ambas fuentes; una persona inspecciona vuelos y la otra meteo. Identificar procedencia, periodo, unidades y qué significa una fila en cada tabla. |
| 23–44 | **Práctica guiada** | Acordar clave de aeropuerto y hora; comprobar unicidad en meteo. Antes de unir, predecir qué ocurriría si se uniera solo por hora. Ejecutar la unión y verificar filas conservadas y correspondencias. |
| 44–64 | **Trabajo autónomo** | Cambiar el teclado. Investigar un grupo de filas sin correspondencia o con un valor ausente y justificar si se conserva, se marca o se descarta. Se pueden consultar las fuentes; parar con una decisión respaldada por un recuento. |
| 64–79 | **Práctica guiada** | Exportar la versión integrada; terminar el diccionario/procedencia. Otra pareja comprueba una columna: significado, unidad y fuente. Distinguir describir retrasos de predecirlos antes del vuelo. |
| 79–85 | **Cierre** | Guardar el cuaderno y el archivo exportado. Escribir qué pudo reproducirse y una limitación. Recordar que la unión no demuestra que el tiempo cause retrasos. |

**Si se atascan.** Conservar las comprobaciones de cardinalidad y correspondencia. Recortar el acabado del diccionario, no la justificación. Si el entorno falla, usar un extracto proyectado para razonar la clave y registrar que no hubo exportación propia.

**Registro.** Práctica de aula, sin nueva entrega. Registrar si se alcanzó la unión validada y la exportación, no solo la apertura del cuaderno.
