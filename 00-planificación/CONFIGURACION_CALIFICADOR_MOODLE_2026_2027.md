# Configuracion del calificador Moodle - PIA 2026/2027

Esta es la estructura operativa del calificador de PIA. No es un CSV importable:
Moodle importa calificaciones desde CSV, pero las categorias, ponderaciones e
instrumentos se crean en un curso plantilla y se reutilizan mediante copia de
seguridad sin usuarios o importacion de curso.

## Criterio de calculo

- Usar agregacion **Media ponderada de calificaciones** en cada categoria.
- Calificar las evidencias **sobre 10 puntos** (criterio docente 23/11; corregido
  el 25/12 el planteamiento inicial de 100). Si una actividad aparece por
  defecto sobre 100, detectarlo y corregirlo solo con autorizacion.
- Las ponderaciones son internas a cada categoria y suman 100 %.
- Mantener oculto el total general del curso o identificarlo como **informativo**:
  la nota oficial se calcula en Seneca por RA/CE segun
  `PONDERACION_RA_SENECA_2026_2027.md`.
- Usar el valor de `ID` como identificador del item para enlazarlo con la matriz.
- Una tarea o cuestionario crea su item automaticamente. No crear un item manual
  duplicado.
- Las propuestas, checkpoints, ejercicios guiados y ampliaciones opcionales se
  publican sin nota, o con su item oculto y excluido del total.
- UD11 es un anexo opcional y queda fuera de la evaluacion ordinaria.

## Arbol de categorias

```text
PIA 2026/2027 (total informativo, oculto)
|- UD1 - Fundamentos Python
|  `- UD1 - Cuestionarios Moodle
|- UD2 - Tratamiento de datos
|  `- UD2 - Cuestionarios Moodle
|- UD3 - Machine Learning
|  `- UD3 - Cuestionarios Moodle
|- UD4 - Deep Learning
|  `- UD4 - Cuestionarios Moodle
|- UD5 - Cloud y MLOps
|  `- UD5 - Cuestionarios Moodle
|- UD6 - LLM y agentes
|  `- UD6 - Cuestionarios Moodle
|- UD7 - Convergencia de herramientas
|  `- UD7 - Cuestionarios Moodle
|- UD8 - Vision y XAI
|  `- UD8 - Cuestionarios Moodle
|- UD9 - GPU avanzado
|  `- UD9 - Cuestionarios Moodle
|- UD10 - Series temporales
|  `- UD10 - Cuestionarios Moodle
`- UD12 - Proyecto integrado
```

## Items evaluables

| Categoria | Actividad Moodle / item | Tipo | Peso | ID | RA/CE principal |
|---|---|---|---:|---|---|
| UD1 | Practica Python y NumPy | Tarea | 60 % | `ud1-practica-python` | RA1.a, RA1.d/e |
| UD1 | Comparativa de lenguajes y formatos | Tarea | 20 % | `ud1-comparativa-lenguajes` | RA1.b-f |
| UD1 / Cuestionarios | Cuestionario fundamentos Python | Cuestionario | 100 % de cuestionarios | `ud1-quiz-fundamentos` | RA1.a/d |
| UD1 | Total cuestionarios | Categoria | 20 % | `ud1-cuestionarios` | RA1.a/d |
| UD2 | Caso de tratamiento y visualizacion de datos | Tarea | 70 % | `ud2-practica-datos` | RA1.d/e/f, RA2.b-e |
| UD2 / Cuestionarios | Cuestionario tratamiento de datos | Cuestionario | 100 % de cuestionarios | `ud2-quiz-datos` | RA1.d/e, RA2.b |
| UD2 | Total cuestionarios | Categoria | 30 % | `ud2-cuestionarios` | RA1.d/e, RA2.b |
| UD3 | Laboratorio o capstone de ML seleccionado | Tarea | 75 % | `ud3-capstone-ml` | RA2.a-e |
| UD3 / Cuestionarios | Cuestionario Bank Marketing | Cuestionario | 100 % de cuestionarios | `ud3-quiz-bank-marketing` | RA2.b-e |
| UD3 | Total cuestionarios | Categoria | 25 % | `ud3-cuestionarios` | RA2.b-e |
| UD4 | Laboratorios de Deep Learning — tres tareas: TF Playground, backprop desde cero y Playground→código | Tarea | 75 % en conjunto (25/30/45 internos) | `ud4-lab1-playground`, `ud4-lab2-backprop`, `ud4-lab3-codigo-real` | RA2.b-e |
| UD4 / Cuestionarios | Cuestionario Deep Learning | Cuestionario | 100 % de cuestionarios | `ud4-quiz-deep-learning` | RA2.b/c |
| UD4 | Total cuestionarios | Categoria | 25 % | `ud4-cuestionarios` | RA2.b/c |
| UD5 | Tarea comparativa cloud y MLOps | Tarea | 70 % | `ud5-comparativa-cloud` | RA2.a/b, RA3.a-c |
| UD5 / Cuestionarios | Cuestionarios infraestructura y RAG | Dos cuestionarios | 50 % cada uno | `ud5-quiz-*` | RA2.a/b, RA3.b/c |
| UD5 | Total cuestionarios | Categoria | 30 % | `ud5-cuestionarios` | RA2.a/b, RA3.b/c |
| UD6 | Proyecto integrado LLM, RAG y serving | Tarea | 75 % | `ud6-proyecto-llm` | RA2.a-e, RA3.d |
| UD6 / Cuestionarios | Cuestionarios interfaces y orquestacion | Dos cuestionarios | 50 % cada uno | `ud6-quiz-*` | RA2.a/b, RA3.d |
| UD6 | Total cuestionarios | Categoria | 25 % | `ud6-cuestionarios` | RA2.a/b |
| UD7 | Practicas de stack convergente | Tarea o tareas | 40 % | `ud7-practicas-stack` | RA3.a-e, RA4.c |
| UD7 | Proyecto de stack convergente | Tarea | 40 % | `ud7-proyecto-stack` | RA3.a-e, RA4.a/c/d |
| UD7 / Cuestionarios | Cuestionario de integracion | Cuestionario | 100 % de cuestionarios | `ud7-quiz-integracion` | RA3.a-d, RA4.a/c/d |
| UD7 | Total cuestionarios | Categoria | 20 % | `ud7-cuestionarios` | RA3.a-d, RA4.a/c/d |
| UD8 | Proyecto de vision y XAI | Tarea | 75 % | `ud8-proyecto-vision-xai` | RA2.b-e |
| UD8 / Cuestionarios | Cuestionario vision y XAI | Cuestionario | 100 % de cuestionarios | `ud8-quiz-vision-xai` | RA2.b/c |
| UD8 | Total cuestionarios | Categoria | 25 % | `ud8-cuestionarios` | RA2.b/c |
| UD9 | Proyecto o benchmark GPU | Tarea | 75 % | `ud9-proyecto-gpu` | RA1.d/e, RA2.b-e |
| UD9 / Cuestionarios | Cuestionario GPU | Cuestionario | 100 % de cuestionarios | `ud9-quiz-gpu` | RA1.d/e, RA2.b |
| UD9 | Total cuestionarios | Categoria | 25 % | `ud9-cuestionarios` | RA1.d/e, RA2.b |
| UD10 | Proyecto de series temporales | Tarea | 75 % | `ud10-proyecto-series` | RA2.c-e, RA3.e, RA4.d |
| UD10 / Cuestionarios | Cuestionario series temporales | Cuestionario | 100 % de cuestionarios | `ud10-quiz-series` | RA2.b/c/e |
| UD10 | Total cuestionarios | Categoria | 25 % | `ud10-cuestionarios` | RA2.b/c/e |
| UD12 | Proyecto final integrado | Tarea | 80 % | `ud12-proyecto-final` | RA2.c-e, RA3.a-e, RA4.a-d |
| UD12 | Defensa individual | Tarea sin entrega o item manual | 20 % | `ud12-defensa` | RA2.e, RA3.e, RA4.a-d |

El profesorado puede concretar el bloque elegido de UD8 o el laboratorio de UD3,
pero debe conservar el ID y la cobertura prevista. Las actividades opcionales no
reciben peso adicional ni penalizan a quien no las realice.

## Orden de montaje en Moodle

1. Crear el curso plantilla `PIA 2026/2027 - plantilla`, sin alumnado.
2. Crear las once categorias del arbol con media ponderada.
3. Crear las tareas y cuestionarios de UD1 y UD2; mover los items creados a sus
   categorias y aplicar IDs y pesos.
4. Repetir el proceso con UD3 a UD10 segun se publiquen los instrumentos.
5. Crear UD12 y el item manual de defensa cuando se presente el proyecto final.
6. Comprobar con una cuenta de prueba que cada categoria suma 100 % y conservar
   una copia de seguridad sin usuarios.

La matriz de acreditacion se mantiene fuera de los totales Moodle en
`MATRIZ_SEGUIMIENTO_RA_CE_2026_2027.md`. Moodle organiza instrumentos; Seneca
calcula la calificacion oficial por RA/CE.

## Montaje real aplicado (25/12/2026, curso 930)

Aplicado y verificado paso a paso con `configurar_calificador_930.py`
(adaptacion de la herramienta de DWES; evidencia del arbol antes/despues en
`99-profesor/moodle-operaciones/capturas/`). Divergencias asumidas respecto de
la tabla de planificacion, todas por decision docente del 25/12:

- Solo se crean **UD1, UD2 y UD3** (con sus subcategorias de practicas,
  cuestionarios y tareas); UD4-UD10 y UD12 se anadiran al impartirse.
- Pesos relativos UD1/UD2/UD3 = **100/150/150** (espejo de la proporcion
  RA1:RA2 de Seneca: 25/37,5/37,5 %). Total del curso informativo.
- UD1: practicas 60 % (cuatro bloques de ejercicios a 15 %), comparativa 20 %,
  cuestionarios 20 % con **cuatro** cuestionarios al 5 % —el cuestionario
  «numpy base + avanzado» pasa a UD1 («como todo NumPy»)—. Diagnostico a peso 0.
- UD2: solo bloque de tareas al **100 %** (tareas 01-10 + Titanic I y II, doce
  items iguales); no hay subcategoria de cuestionarios porque no existe
  ninguno propio de UD2. Los cuatro «Hazlo tu» de seguimiento, a peso 0 en la raiz.
- UD3: tareas 75 % (seis tareas actuales al 10 % relativo; **el capstone de
  peliculas entrara con peso 40** dentro del bloque al crearse su tarea de
  Moodle —no se precrea el item para no duplicar el automatico—); cuestionarios
  25 % con cinco activos al 20 % (UD3-03, oculto, a peso 0 hasta abrirse).
- Peso 0 en la raiz: diagnostico, cuatro «Hazlo tu», UD3-03 oculto, Lab2 y
  Lab3 (recuperacion, 25/12) y «Seleccion de caracteristicas vs PCA» (ampliacion).
- El cuestionario 05 (pipelines), aun sin publicar, no tiene item; se anadira
  a `ud3-cuestionarios` cuando se publique.
- **UD4 (decisión 29/12/2026):** se montarán **tres tareas separadas** al
  estilo de UD3 (ítems `ud4-lab1-playground`, `ud4-lab2-backprop`,
  `ud4-lab3-codigo-real`, pesos relativos 25/30/45) en lugar del item único
  `ud4-laboratorios-dl` previsto en la tabla de planificación, y el
  cuestionario unico de UD4 en `ud4-cuestionarios`. Se crean al publicarse
  los instrumentos de UD4; el peso relativo de la categoria UD4 en el total
  del curso se decide en ese momento.
- Pendiente: idnumbers de los items de calificacion (solo las categorias los
  llevan); asignarlos al tocar cada actividad.
