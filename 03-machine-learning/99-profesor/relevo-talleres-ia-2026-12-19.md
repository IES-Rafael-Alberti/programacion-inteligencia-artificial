# Preparación de los talleres de IA — sábado 19 de diciembre

**Relevo para trabajar desde casa.** Está acordado un piloto formativo de 90 minutos en PIA y su adaptación a SBD y DWES. El día 19 es para preparar, no para impartir. No hay materiales del taller publicados ni fechas de aula fijadas.

## Por dónde empezar

1. **PIA primero.** Abrir la [demo de fuga en vuelos](../02-ejemplos/13-fuga-de-datos-vuelos.ipynb), ya vista en clase, y usarla solo como arranque. Preparar un CSV sintético y un cuaderno mínimo para el caso nuevo: predecir al abrirse un ticket si tardará más de 24 horas en resolverse. Dar un diccionario que indique cuándo se conoce cada campo. Ensayar el cuaderno desde cero, con una partición cronológica y un modelo de referencia sencillo.
2. **Hacer una ficha común de una página.** Cuatro casillas: *qué decidí antes de usar IA → qué delegué → qué comprobé y dónde está la evidencia → qué acepté o rechacé y por qué*. No pedir el historial entero del chat.
3. **Delimitar SBD y DWES.** Elegir una comprobación decisiva de las prácticas existentes y preparar una variante individual que cambie una sola condición. No hace falta montar los tres talleres completos para cerrar la preparación del piloto.

## Qué comprueba cada taller

| Módulo | Caso y evidencia que hay que preparar | Cierre individual sin IA |
|---|---|---|
| **PIA** | Tickets: contrastar el resultado con y sin una variable que solo se conoce después de abrirlo. Registrar las columnas, el corte temporal y el resultado. | Si la predicción se hace a las dos horas, explicar qué campo nuevo sería válido y cuál seguiría siendo posterior. |
| **SBD** | Carga incremental: insertar una venta y corregir otra. Guardar filas y valores antes del delta, después y tras repetirlo; la repetición no debe cambiar el resultado. Punto de partida: `SBD/ud02-almacenamiento-ingesta/03-practicas/Tareas/005/00-Integracion_y_calidad/UD2_Practica_Integracion_y_Calidad.md`, «Prueba incremental del hito 1». | Cambiar el ID o el valor corregido y predecir el estado final antes de ejecutar. |
| **DWES** | Alta en el catálogo PHP: fijar el contrato antes de pedir código. Alta válida: `303` al detalle y una sola fila nueva; alta inválida: `422` y ninguna escritura. Punto de partida: `DWES/ud04-php/02-ejemplos/coches-peticion/PRUEBAS.md`, casos del alta. | Cambiar el límite de longitud de un campo y predecir respuesta HTTP y efecto en los datos para un caso de frontera. |

**Ritmo del piloto PIA:** 10 min demo · 15 min decisión individual sin IA · 30 min trabajo asistido en parejas · 25 min auditoría cruzada · 10 min transferencia individual sin IA. La IA puede proponer comprobaciones y escribir código; el alumnado decide de antemano qué resultado espera y verifica si se cumple.

**Objetivo de la preparación:** salir con el piloto PIA ejecutable y ensayado, la ficha común y el caso de cada adaptación delimitado. Dejar aparte fechas, publicación en Moodle y calificación.

**Lecturas docentes:** [Eric J. Ma](https://ericmjl.github.io/blog/2026/2/1/how-to-do-agentic-data-science/) y el [Playbook](https://www.oreilly.com/radar/the-agentic-data-science-playbook/) para delegar y verificar; [Bastani et al.](https://doi.org/10.1073/pnas.2422633122) para distinguir rendimiento asistido de aprendizaje (estudio en matemáticas); [*Learning from Irreproducibility*](https://doi.org/10.1145/3736731.3746153) para el contraste con y sin fuga.
