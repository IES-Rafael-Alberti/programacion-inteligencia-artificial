# Guion — Selección de modelos con Wine

> PIA · UD3 · miércoles 9/12/2026 · 16:30–18:30 · 120 min · previsto, no impartido.
> Rutas desde la raíz de PIA. [LOCAL]

## Punto de partida y objetivo

En Moodle hay 17 envíos de 20 participantes de Titanic fase 2; no se ha comprobado el contenido. Se retoma la idea de separar y ajustar el pipeline solo con entrenamiento, sin repetir el cuaderno 15 ni reabrir su entrega.

Al terminar, distinguir **candidatos**, **pliegues** y **reserva**; comparar dos búsquedas usando los mismos pliegues y F1 macro; cambiar el presupuesto de búsqueda y explicar su efecto. Mínimo: leer ambas tablas de validación y explicar por qué la reserva no interviene. No entran clustering, PCA ni AutoML.

## Preparación y aperturas

1. **Para explicar y leer:** `03-machine-learning/01-teoria/05j-seleccion-modelos-wine.md`.
2. **Para trabajar:** `03-machine-learning/04-evaluacion/08-tarea-seleccion-modelos-wine.md` y `03-machine-learning/02-ejemplos/16-seleccion-modelos-wine.ipynb`. Kernel del entorno `ud2`; Wine no necesita CSV ni red.
3. **Solo docente:** `03-machine-learning/04-evaluacion/07-seleccion-modelos-wine.gift`. Cuestionario independiente, para después de la tarea. Si la actividad no se ha habilitado en Moodle, no anunciar un envío ni un intento: hacer la tarea en local y guardar el trabajo.

## Recorrido

| Minutos | Tipo | Acción y evidencia |
|---|---|---|
| 0–15 | **EXPLICACIÓN** | Con la guía: enlace breve con Titanic, esquema entrenamiento → pliegues → reserva y ejemplo de seis candidatos por cinco pliegues. Pregunta de control: «¿por qué 30 ajustes no son 30 modelos distintos?». |
| 15–30 | **LECTURA AUTÓNOMA** | Leer la guía y distinguir rejilla completa de muestreo; anotar una duda y qué mide F1 macro. |
| 30–40 | **PRÁCTICA GUIADA** | Abrir el enunciado y el 16; ejecutar carga, partición y pipeline. Comprobar 142/36 y que el cuaderno no necesita CSV. |
| 40–70 | **TRABAJO AUTÓNOMO** | Ejecutar §§1–9 para obtener las búsquedas de referencia. Registrar candidatos, F1 macro medio y dispersión. Dejar §10 sin ejecutar todavía. |
| 70–75 | **TRANSICIÓN** | Guardar las tablas y descanso breve. |
| 75–110 | **TRABAJO AUTÓNOMO** | §11: `N_ITER` de 6 a 3; guardar evidencia de la variante sin abrir la reserva. Restaurar el presupuesto 6, cerrar la decisión de referencia y ejecutar §10 una sola vez. Completar la interpretación. |
| 110–120 | **CIERRE DE LA TAREA** | Guardar el cuaderno ejecutado y las conclusiones; aclarar dos dudas comunes y registrar el punto alcanzado. El cuestionario queda para después, cuando esté habilitado. |

Pueden contrastar tablas en parejas, alternando teclado y comprobación después del descanso; cada persona redacta sus conclusiones. El profesor circula y atiende preguntas. Si alguien se atasca, preguntar primero: «¿estás leyendo `cv_results_` o la reserva?».

## Si falta tiempo o falla el entorno

- Conservar la comparación base, la modificación y la distinción entre validación y reserva. Si no da tiempo a escribir todas las conclusiones, guardar las salidas y anotar qué falta. No usar la reserva para desempatar.
- Si falla el kernel de un puesto, trabajar con otra pareja o interpretar una tabla verificada del profesor. No contar esa interpretación como ejecución propia. No instalar en mitad de la sesión.
- Al salir, anotar por separado quién ejecutó las dos búsquedas, quién probó el cambio y dónde se frenó el grupo. La siguiente preparación es clustering; PCA va después.
