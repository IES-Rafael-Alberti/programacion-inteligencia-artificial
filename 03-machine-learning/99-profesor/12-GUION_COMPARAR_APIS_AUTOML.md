# Guion 12 — Cuatro API para un mismo problema de regresión

> PIA · UD3 · sesión posterior a PyCaret, sin fecha asignada · 90 min orientativos · [LOCAL].
> Rutas relativas a la raíz de PIA.

## 1. Punto de partida

- El guion de PyCaret ya tiene un respaldo comprobado con `load_diabetes`, incluido en scikit-learn y sin descarga. Confirmar qué ejemplo llegó a ver el grupo antes de esta sesión: el cuaderno 03 original usa `diamond`, no ese conjunto.
- Usaremos el problema del respaldo: predecir un valor numérico en la escala del conjunto docente. No es una práctica de diagnóstico clínico. Si en el aula se usó `diamond`, presentar `load_diabetes` como el caso común de esta comparativa, no como una repetición exacta de lo visto.

## 2. Objetivo

Distinguir dónde se especifica el objetivo, quién prepara las variables, quién elige el modelo y cómo se obtiene una predicción en cada API. Al final, recomendar una herramienta para un proyecto concreto y justificar la decisión por control, instalación, recursos y mantenimiento.

**Mínimo:** leer los cuatro recorridos, ejecutar la referencia y al menos una alternativa disponible y justificar una elección. **Fuera de alcance:** decidir un ganador por MAE o por tiempo, migrar P2 o crear una entrega.

## 3. Preparación docente

- [ ] Abrir el ejemplo común. Comprobar qué ramas funcionan en el equipo que se proyectará y conservar sus salidas, identificadas por entorno y versión.
- [ ] Usar `ud3-pycaret` y `ud3-flaml` por separado; no mezclar las dependencias del primero con scikit-learn de UD3. Confirmar un entorno scikit-learn + Optuna y un entorno aislado de AutoGluon antes de contar con su ejecución. No instalar paquetes en el aula.
- [ ] Acordar la partición y el MAE externo de validación y test. Los conjuntos cumplen papeles distintos: comparar y ajustar con validación; reservar el test hasta después de fijar cada configuración. El resultado del ensayo histórico de PyCaret por validación cruzada no es un MAE de test del ejemplo nuevo.
- [ ] Verificar que el grupo pueda abrir el código o distribuir una copia autorizada; preparar la lectura de los fragmentos para las ramas que aún no se puedan ejecutar.

## 4. Material en orden de apertura

| Orden | Ruta visible | Para quién y cuándo |
|---|---|---|
| 1 | `03-machine-learning/02-ejemplos/automl-comparativa/README.md` | Profesor y alumnado: protocolo, comandos y matriz de decisión. |
| 2 | `03-machine-learning/02-ejemplos/automl-comparativa/automl_comun.py` | Profesor y alumnado: datos compartidos, referencia y cuatro ramas. |
| Consulta | `03-machine-learning/99-profesor/10-GUION_AUTOML_PYCARET_Y_CUML.md` | Profesor: respaldo original del que parte el ejemplo. No repetir el bloque cuML. |

## 5. Cronograma

| Bloque | Minutos | Tipo | Comprobación |
|---|---|---|---|
| 1 | 0–8 | EXPLICACIÓN | Cada persona identifica qué queda fijo y por qué el test se reserva. |
| 2 | 8–20 | DEMOSTRACIÓN | Localizar objetivo, candidatos y predicción en PyCaret; obtener el MAE de referencia o leer la salida verificada. |
| 3 | 20–32 | PRÁCTICA GUIADA | Identificar en FLAML qué restringe la búsqueda y qué controla la validación. |
| 4 | 32–50 | PRÁCTICA GUIADA | Localizar el `Pipeline` y el objetivo de Optuna; cambiar un límite de búsqueda sin tocar test. |
| 5 | 50–62 | DEMOSTRACIÓN | Reconocer qué decide AutoGluon y dónde deja los artefactos. |
| 6 | 62–72 | TRABAJO AUTÓNOMO | Completar la comparación por API y formular una recomendación. |
| 7 | 72–85 | PUESTA EN COMÚN | Defender elecciones distintas según el proyecto y sus restricciones. |
| 8 | 85–90 | CIERRE | Guardar decisiones y registrar qué se ejecutó realmente. |

## 6. Desarrollo

**1 · El contrato común.** Abrir el README y el bloque de datos del script. Historia: un equipo necesita un primer predictor y duda entre automatizar todo o conservar su proceso manual. Mostramos un conjunto numérico pequeño, con objetivo continuo; el MAE se expresa en las unidades de ese objetivo, no en dólares ni como resultado clínico. Pregunta: «Si cambio el reparto entre bibliotecas, ¿qué estoy comparando?».

**2 · PyCaret como punto de referencia.** Abrir la rama correspondiente. Pedir que predigan qué oculta `setup` antes de mostrar `compare_models`: preparación, candidatos y criterio. Contrastar con la referencia trivial; no anticipar un ganador. Distinguir los nombres de las particiones de la API de su papel real en el protocolo común.

**3 · FLAML.** Por parejas, localizar `AutoML.fit`, la métrica y el límite de búsqueda. Si el entorno está preparado, cambiar solo el límite o la lista de estimadores y observar qué información devuelve. Comparar salidas de **validación**; no elegir mirando el MAE de test. Si no arranca, marcar en el código qué parte delega FLAML y qué decide la pareja.

**4 · scikit-learn + Optuna.** Seguir un ensayo desde el parámetro sugerido hasta `Pipeline.fit` y el MAE devuelto. Una persona explica el flujo y otra cambia el máximo de ensayos en una copia de aula; luego intercambian papeles. Pregunta de control: «Si quito Optuna, ¿sigue existiendo el mismo pipeline?». Resultado: reconocer que Optuna optimiza el objetivo que le damos, pero no diseña ni valida el flujo por sí solo.

**5 · AutoGluon.** Predecir qué hay que decirle a `TabularPredictor` para identificar la columna objetivo. Mostrar `fit` y `predict` y señalar el límite de tiempo y los artefactos de una ejecución. Usar un modo pequeño; el ejemplo no usa bagging porque comparte una validación externa. Si no hay entorno verificado, explicar con el código, sin mostrar cifras no ejecutadas.

**6 · Decisión por parejas.** En una nota, poner para cada API quién prepara los datos, quién controla los candidatos y cuál sería su principal coste en un proyecto propio. Elegir una opción para uno de estos casos: pipeline que hay que auditar, prototipo con presupuesto corto o primera referencia tabular automatizada. Evidencia: una razón a favor y una renuncia concreta. Consultar el README y el script; no hay tarea nueva.

**7 · Puesta en común.** Tres parejas, desde su sitio, defienden una elección cada una. Orientación para el contraste: Optuna si ya hay un pipeline y se quiere control; FLAML si prima explorar con presupuesto limitado; AutoGluon si se quiere delegar más trabajo tabular y se dispone del entorno y recursos; PyCaret si ya existe un flujo docente o de proyecto que funciona y se quiere mantener. Son criterios, no un orden absoluto.

**8 · Cierre.** Guardar la nota. Anotar qué ejecutó la clase y qué se vio solo en código. No confundir una métrica menor en esta tabla con un resultado general: familias de modelos, preprocesado y presupuestos no son equivalentes por compartir datos y MAE.

## 7. Si falta tiempo o falla el entorno

Mantener datos, métrica y tabla de decisión; recortar las segundas ejecuciones, no las justificaciones. Con un solo entorno disponible, ejecutar la referencia y esa alternativa, y comparar las otras leyendo su API. No afirmar que se ejecutó ninguna rama que solo se haya leído.

## 8. Registro

Sin entrega nueva ni cambio en Moodle o P2. Tras impartir, registrar las API realmente ejecutadas y si el alumnado puede distinguir control manual de automatización.
