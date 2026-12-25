# Seleccionar modelos: dos búsquedas y una reserva

Documento de consulta para el cuaderno
[`16-seleccion-modelos-wine.ipynb`](../02-ejemplos/16-seleccion-modelos-wine.ipynb).
Está pensado para la **primera media hora** de la sesión de selección de modelos:

- **15 minutos de explicación** con las secciones 1 a 4, cuaderno abierto en las
  celdas que se citan.
- **15 minutos de lectura autónoma** de las secciones 5 a 7, sin ejecutar todavía
  nada: solo leer y localizar en el cuaderno.

El resto de la sesión es trabajo de tarea (enunciado en
`../04-evaluacion/08-tarea-seleccion-modelos-wine.md`). El cuestionario es
independiente y no forma parte de esta entrega.

Todas las cifras que aparecen aquí son las de la ejecución de referencia del
cuaderno 16, con semilla 42 y el entorno de UD2 (scikit-learn 1.9.1). Cambiar
cualquier constante del cuaderno cambia todas.

## 1. Qué significa seleccionar un modelo

En los cuadernos anteriores se ajustaba un modelo ya decidido. Aquí el problema
es anterior: **¿con qué configuración nos quedamos antes de mirar el examen
final?** Tres piezas de vocabulario que conviene fijar de entrada:

| Pieza          | En el cuaderno 16                                         | Qué es                                                                       |
| -------------- | --------------------------------------------------------- | ---------------------------------------------------------------------------- |
| **Candidatos** | las 6 de la rejilla, las 6 muestreadas del dominio grande | configuraciones de hiperparámetros que se prueban                            |
| **Pliegues**   | `StratifiedKFold(n_splits=5)` sobre el train              | trozos del conjunto de entrenamiento para validar internamente               |
| **Reserva**    | 20 % del `train_test_split`, 36 vinos                     | conjunto que no participa en ninguna decisión y se usa una sola vez al final |

La pregunta guía del cuaderno es literal: *¿cómo elegimos configuraciones de
hiperparámetros sin elegir también sobre el examen final?* Toda la sesión gira
alrededor de esa frase.

## 2. El pipeline antifuga: el escalado va dentro

Wine tiene 13 variables con escalas muy dispares (la prolina se mueve en
centenares, el tono por debajo de 2) y el SVC con kernel RBF es sensible a
distancias, así que hay que escalar. El punto fino es **dónde**:

- Si se escala todo antes de dividir o de validar, cada pliegue de validación
  deja de ser datos «no vistos»: sus medias y desviaciones ya entraron en el
  ajuste del escalador. Eso es **fuga de datos**.
- Si el `StandardScaler` va **dentro del `Pipeline`** (sección 3 del cuaderno,
  celda de `pipeline_vino`), scikit-learn reajusta el escalador en cada pliegue
  de entrenamiento y lo aplica al pliegue de validación sin haberlo visto.

Es la misma idea del preprocesado de Titanic: el pipeline no es decoración,
es la garantía de que la validación mide lo que dice medir.

## 3. Mismos pliegues y F1 macro: las reglas de la comparación

Para que la comparación entre las dos búsquedas signifique algo, en el cuaderno
se fijan tres condiciones **antes** de mirar resultados:

1. **Mismos pliegues.** Una única `StratifiedKFold(n_splits=5, shuffle=True,
   random_state=42)` (sección 4) se pasa igual a `cross_validate`, a
   `GridSearchCV` y a `RandomizedSearchCV`. Si cada búsqueda usara pliegues
   distintos, parte de la diferencia entre resultados sería azar del reparto y
   no el método de búsqueda.
2. **Misma métrica: F1 macro.** La media del F1 de las tres variedades (59, 71
   y 48 vinos: clases desequilibradas). No es el F1 binario de Bank Marketing
   del cuaderno 14: aquí hay tres clases y no queremos que ninguna variedad
   quede atrás.
3. **Mismo presupuesto: 6 candidatos × 5 pliegues = 30 ajustes** por búsqueda,
   sin contar el reajuste final sobre todo el train.

Punto de partida de la comparación: el pipeline por defecto (`C=1`,
`gamma="scale"`) medido con `cross_validate` da **F1 macro 0,9865 ± 0,0167**.
`cross_validate` no elige nada: mide. Esa media y esa desviación son la
referencia frente a la que se leen las dos búsquedas. Con una media tan alta,
la desviación importa: cada pliegue valida sobre unos 28 vinos y dos o tres
fallos mueven bastante el F1 de ese pliegue.

## 4. Grid 6 frente a Random 6: mismo presupuesto, dominios distintos

Tabla de la sección 5 del cuaderno, resumida:

|               | `GridSearchCV`                               | `RandomizedSearchCV`                                           |
| ------------- | -------------------------------------------- | -------------------------------------------------------------- |
| Dominio       | `C` ∈ {1, 10} × `gamma` ∈ {0,001; 0,01; 0,1} | `C` ∈ {0,1; 1; 10; 100} × `gamma` ∈ {0,0001; 0,001; 0,01; 0,1} |
| Tamaño        | 2 × 3 = **6** configuraciones                | 4 × 4 = **16** configuraciones                                 |
| Qué se evalúa | todas                                        | 6 muestreadas **sin reposición** (`n_iter=6`)                  |
| Relación      | —                                            | el dominio grande **incluye** las 6 de la rejilla              |
| Ajustes       | 6 × 5 = **30**                               | 6 × 5 = **30**                                                 |

Resultados de la ejecución de referencia (tablas de la sección 8):

- **Rejilla:** mejor `C=10, gamma=0.1` con F1 macro **0,9927 ± 0,0147**; la peor,
  `C=1, gamma=0.001`, se queda en 0,6652. Exhaustiva dentro de su caja, y no
  puede descubrir nada fuera de ella.
- **Aleatoria:** mejor `C=100, gamma=0.01` con **0,9939 ± 0,0121**. Esa
  configuración estaba **fuera** de la caja de la rejilla: solo el dominio
  grande podía tocarla. Pero el azar también desaprovecha tiradas: dos de sus
  seis configuraciones cayeron en `C=0.1` con `gamma` diminuta y se quedaron en
  F1 ≈ 0,19 (subajuste claro). Solo 2 de las 6 muestreadas caen dentro de la
  caja de la rejilla.

Dos advertencias del cuaderno que conviene repetir tal cual:

- La ventaja de la aleatoria (0,9939 frente a 0,9927) está **dentro de la
  dispersión**. Con otra semilla o en otro problema, la rejilla puede ganar.
- Por eso la conclusión defendible **no es que una estrategia gane**, sino el
  procedimiento: dominio, presupuesto, pliegues y métrica fijados antes de
  mirar resultados.

Relación con PyCaret: `compare_models` compara familias de modelos completas; no
afina los hiperparámetros de una. Esto que se hace aquí es lo segundo, a mano.

## 5. Cambiar el presupuesto: de 6 a 3 candidatos

Ejercicio de la sección 11 del cuaderno: cambiar `N_ITER = 3` en la celda de
variables (sección 1) y reejecutar esa celda, la de la búsqueda aleatoria
(sección 7) y la de la tabla (sección 8). **No reejecutar la celda de test de la
sección 10.**

Qué se espera observar según el cuaderno, con la semilla 42:

- Se muestrean **3 de las 16** configuraciones del dominio grande (15 ajustes).
- La búsqueda no llega a la zona buena del dominio: la mejor de las tres
  (`C=1, gamma=0.001`) se queda en F1 macro **0,6652**, muy lejos de la
  referencia de la sección 4 (0,9865).
- Lectura correcta: menos presupuesto, menos cobertura del dominio. Es la misma
  idea que reducir candidatos en cualquier búsqueda. Tampoco esta única
  ejecución demuestra nada universal: se compara con la referencia y se describe
  el procedimiento.

Al terminar el ejercicio, el cuaderno pide devolver `N_ITER = 6` y reejecutar
las mismas celdas para dejar el cuaderno en su estado original. En la tarea ese
detalle puntúa.

## 6. La reserva final no se usa para elegir

Sección 10 del cuaderno. El orden importa y es el siguiente:

1. Se **cierra la decisión** mirando solo la media de validación cruzada de las
   12 configuraciones evaluadas: se queda `C=100, gamma=0.01` (0,9939 ± 0,0121).
2. Solo después se predice en test **una sola vez**: F1 macro **0,9710**.
3. No se calcula el F1 en test de la otra configuración. Eso sería usar test
   para elegir: test pasaría a ser un segundo conjunto de validación y la cifra
   dejaría de ser una estimación honesta.

¿Por qué 0,9939 en validación y 0,9710 en test no coinciden? Cada pliegue
interno valida sobre unos 28 vinos, el test son 36, y no son los mismos vinos.
La brecha es normal en muestras pequeñas, no una alarma.

## 7. Mapa rápido del cuaderno y del cierre

| Sección del cuaderno 16 | Qué hay allí                                                                | Documento                    |
| ----------------------- | --------------------------------------------------------------------------- | ---------------------------- |
| 1                       | variables fijas del experimento (`SEED`, `N_ITER`, `SCORING`)               | secciones 1 y 3 de esta guía |
| 2–4                     | split estratificado 142/36, pipeline, `cross_validate` base 0,9865 ± 0,0167 | secciones 2 y 3              |
| 5–8                     | dominios, las dos búsquedas y tablas legibles por `rank_test_score`         | sección 4                    |
| 10                      | decisión cerrada y única evaluación en test (0,9710)                        | sección 6                    |
| 11                      | ejercicio `n_iter` de 6 a 3                                                 | sección 5                    |
| 12                      | cierre con la tabla de cifras para el cuestionario                          | todas                        |

La tabla de la sección 12 del cuaderno es el resumen de referencia: contiene las
mismas cifras de esta guía más los tamaños exactos de clases en train
(47/57/38) y test (12/14/10). El cuestionario de repaso se separa del trabajo de
tarea: no hay que contestarlo dentro de la entrega.

## Ampliación opcional: eliminación sucesiva

Al final del cuaderno hay una búsqueda adicional, independiente de la tarea y
del cuestionario. `HalvingGridSearchCV` comienza con la misma rejilla de seis
configuraciones y pocos recursos, descarta una parte de los candidatos tras cada
ronda y aumenta los recursos para los supervivientes. En el ejemplo el recurso
es el número de muestras de entrenamiento; el pipeline, el objeto de validación
cruzada y la métrica F1 macro son los mismos que antes. Se habilita la API
experimental antes de importarla.

La ejecución muestra los candidatos y recursos reales de cada ronda. El número
de ajustes es la suma de candidatos por ronda multiplicada por los cinco
pliegues, sin contar el reajuste final. Puede haber más ajustes que los 30 de
la rejilla completa, pero muchos usan menos muestras: el ahorro de tiempo es
aproximado y no está garantizado. Las primeras rondas con pocas muestras pueden
ser inestables y eliminar una buena configuración. Las puntuaciones tampoco son
directamente equivalentes a las de una búsqueda con todos los datos en cada
evaluación. La ampliación no cambia la decisión ya cerrada ni usa test.

`HalvingRandomSearchCV` combina candidatos aleatorios con eliminación sucesiva.
También hay buscadores externos que admiten estimadores de scikit-learn:
[GASearchCV](https://sklearn-genetic-opt.readthedocs.io/en/latest/api/gasearchcv.html)
evoluciona una población de configuraciones, y
[OptunaSearchCV](https://optuna.readthedocs.io/en/stable/reference/integration.html)
usa Optuna para proponer configuraciones. Son estrategias distintas de la
eliminación sucesiva y no son dependencias de esta práctica ni parte de su
evaluación.
