# Estado actual y pendientes — PIA 2026-2027

> **UD3 cerrada (29/12/2026, decisión del profesor):** se da por terminada con lo impartido y publicado; el resto queda como lista de posibles repasos, no como bloqueo para UD4. Teoría 05j–05l, cuadernos 16–18, tarea Digits, ampliación «Selección frente a PCA», capstone publicado (GitHub interno `faa1a00` y Moodle, según confirmación docente del 28/12), calificador montado, Lab2/Lab3 como recuperación y FAQ docente de clustering/PCA: hecho y verificado. **Repasos posibles de UD3 (a decidir caso a caso, sin fecha):** cotejo de carpetas/cuestionarios de Moodle en UD3 y decidir el 05 (pipelines); avance real de Digits y finalización de las modificaciones encargadas de 17 y 18; validar las 176 propuestas de UD2/UD3 pendientes; sesión GPU/cuML sin fecha con ensayo previo en Windows y respaldo en CPU; comparativa AutoML y continuación PyCaret/Bank Marketing («otra sesión»: mantener o descartar); apertura o descarte de los GIFT ocultos UD3-03 (scikit-learn) y UD3-04 (cuML); piloto IA de tickets como laboratorio guiado listo, sin fecha ni canal; publicación de Lab2/Lab3 cuando toque el momento adecuado. Handoff de correcciones: `reference/handoff-correcciones-locales-2026-12-28.md`. **Siguiente módulo: UD4.**

> **Relevo del capstone (23/12):** el enunciado, el kit corregido, sus pruebas y referencias, la propuesta de evaluación y `03-machine-learning/99-profesor/RELEVO-CAPSTONE-PELICULAS.md` se consolidaron en `e74c5da5`, subido y verificado en `teacher/main` del remoto docente; `afeb4a47` («registrar traslado docente») es el último commit local en `teacher` (referencia local `teacher/main` en `afeb4a47`; estado real del remoto tras ese commit sin comprobar, sin `fetch` en el turno). **Copia en disco Evo500 verificada el 23/12:** ZIP cotejado por SHA-256 y tamaño con la original y con el comprobante del disco, documentos del relevo idénticos por SHA-256, kit idéntico salvo el ZIP (`diff -rq`), repositorio del disco en `teacher` con HEAD `afeb4a47` y hoja idéntica por SHA-256 antes de esta edición; detalle en la entrada «Verificación de transporte al Evo500». Permanecen cambios previos ajenos al capstone sin consolidar.

**Snapshot inicial (histórico):** 2026-12-02 — es la fecha del primer volcado, no de la última actualización. Este fichero es la hoja de ruta viva y se actualiza por turnos; prevalece el contenido más reciente.
**Veredicto general:** **OPERATIVAMENTE TERMINADO / SEMICERRADO**

> **Cierre de evaluación parcial del capstone (23/12; actualizado 25/12, noche):** §§ 2.1–2.3 aprobados e incorporados al enunciado en borrador. Autoetiqueta resuelta por descriptores; operativa de preguntas individuales, acreditación individual por CE, política de entrega, retrasos y no entrega y ponderación de CE (todos iguales, media aritmética) también decididas (24/12); el cuestionario de IA (cuarta pregunta de ensayo sin peso propio; régimen «libre con bitácora»), el tratamiento del resto de incumplimientos en cuatro familias y las fechas, visibilidad y sorteo de parejas quedaron decididos el 25/12; siguiente punto: revisión por un compañero y pasada de publicación (retirar cabeceras de borrador, visibilidad del repositorio plantilla y aviso de rama) antes de la autorización de publicación; los demás puntos se aplazan sin reabrir lo acordado. Verificados en `manwe` la rama `teacher` en `3f7b86ff` y el ZIP vigente (238 990 482 bytes, SHA-256 `2d242c71…11a4d2`). Actualizadas las vistas de la bóveda; no se ha abierto el test ni publicado el proyecto.

## Revisión de material de UD4 — 29/12/2026 (sesión de revisión; sin clase impartida)

Decisión docente: UD4 se abre con **Keras-primero** restaurado (el diseño original: Sequential declarativo antes que PyTorch explícito, JAX como apéndice) y evaluación conforme al calificador: **tres tareas separadas** (Lab1 Playground 25, Lab2 backprop 30, Lab3 código real 45) y cuestionario único; 75/25 sobre la unidad.

Hecho y verificado:

- [x] Nomenclatura «capítulos» → **bloques** (12 ficheros renombrados con `git mv`; cabeceras y referencias del glosario actualizadas; derivados PDF/DOCX pasados a `90-archivo/generados/ud4-teoria/`). Índice real nuevo `04-deep-learning/01-teoria/01-fundamentos-redes-neuronales/Parte-I-Fundamentos/UD4_Indice_Parte_I.md` (bloques 01-09 canónicos + extras como lectura opcional); los cuatro chats de diseño (índice Parte 1 y tres de planificación) archivados en `90-archivo/diseno-ud4-chats/` con README. 0 enlaces rotos en 63 `.md` activos.
- [x] Ampliación de teoría tras juicio de suficiencia de Jev («nada más falta», 0,92): **Bloque 09 nuevo** «Sobreajuste y regularización» (dropout, BatchNorm, early stopping, L1/L2; snippets Keras y PyTorch; exigencia docente «sí o sí») y **Bloque 01 §1.10** «¿Cuándo NO usar redes neuronales?» destilado de la alternativa; autoevaluaciones ampliadas.
- [x] Lab 3: enunciado reencuadrado (fuera las referencias obsoletas «UD5/CNN y visión»; Keras recomendado para la primera implementación) y PDF regenerado. Lab 2: **ejecutable** — `wheat-seeds.csv` y `xor.csv` en la carpeta (distribución por Moodle; fuera de Git); versión OO reescrita en NumPy sobre el mismo dataset y probada (90,48 % en test; escalado min-max ajustado solo con entrenamiento, punto de análisis frente a la funcional); la versión rota original archivada en `90-archivo/laboratorios/Laboratorio2/`.
- [x] Entorno pixi `ud4`: añadidos Keras/TensorFlow, matplotlib y scikit-learn. TF por conda en linux-64 y **por PyPI en win-64** (conda-forge no publica builds ≥2.16 para Windows). `KERAS_BACKEND` fijado por plataforma en la activación (blindado contra `~/.keras/keras.json` fosilizados; el local tenía `theano` y está corregido). Validación completa: imports OK; las 7 celdas del notebook de datasets ejecutan; mini-flujo Keras-primero sobre `make_circles` entrena y dibuja; **Fashion-MNIST sin red** verificado con proxy muerto mediante `02-ejemplos/frameworks/preparar_cache_keras.py` (copia los IDX vendados a la caché de Keras).
- [x] GIFT del quiz ampliado de 18 a **24 preguntas** (nuevo bloque 5: elección activación+pérdida, cuándo no usar RNA, L1/L2, `model.eval()`, `loss.backward()`, Adam vs SGD), sintaxis validada (24/24 con una correcta y ≥3 distractores).
- [x] `00-planificación/CONFIGURACION_CALIFICADOR_MOODLE_2026_2027.md`: UD4 pasa a tres tareas (ítems `ud4-lab1-playground`, `ud4-lab2-backprop`, `ud4-lab3-codigo-real`, 25/30/45 internos) con nota de montaje para el curso 930.
- [x] Revisión de `02-ejemplos/frameworks/` (29/12): `actividades/` (Lightning + CNN con rúbrica y cuadernos de soluciones) no es un ejemplo y queda fuera de la evaluación canónica de UD4; trasladada a `90-archivo/frameworks-actividades-lightning/` con README. `data/` (82 MB: 4 `.gz` y 4 `.idx` descomprimidos duplicados) no la usa ningún laboratorio evaluable (solo es caché offline de los notebooks de frameworks): eliminados los `.idx` descomprimidos (55 MB); se conservan solo los `.gz` locales (30 MB) y no entra en el ZIP de Moodle. README de frameworks y de Keras/PyTorch/JAX actualizados. ZIPs regenerados desde las fuentes sin duplicar carpetas: `ud4-01-documentacion.zip` (19 MB, 106 entradas, con figuras y PDF) y `ud4-02-ejemplos.zip` (989 KB, solo ficheros versionados; sin `data/`, soluciones del profesorado ni ejecutados). `preparar_cache_keras.py` verificado con los `.gz`.
- [x] `02-ejemplos/modelado-avanzado-ejemplos/` (demo antigua `fashion-mnist-flask`, 2022) sin referencias activas en teoría, laboratorios ni evaluación: archivada y después **eliminada por indicación docente** (56 MB; `PIA_S15 Codigo Fuente.zip` duplicaba el código descomprimido).

Pendientes reales de UD4:

- [ ] Probar el entorno `ud4` en un Windows del aula (TF por PyPI; el resto idéntico) y revisar tiempos de instalación.
- [ ] Al publicar UD4: crear en Moodle 930 `ud4-tareas`/`ud4-cuestionarios` con los tres ítems y el quiz (GIFT de 24), asignar idnumbers y decidir el **peso de la categoría UD4 en el curso** (¿150, espejo RA2?).
- [ ] Fijar fechas escalonadas de los tres labs con el calendario de enero (capstone en paralelo) y preparar los guiones de sesión (skill `guiones-clase`).
- [ ] Decidir si los enunciados de Lab 1 y Lab 2 se publican como PDF regenerado o solo Markdown (Lab 3 ya tiene su PDF regenerado sin emojis).

## Capstone Películas — relevo para 22/12/2026

- **Preparación cerrada y tarea publicada en Moodle (28/12, confirmación del profesor):** enunciado y plantilla vigentes publicados en GitHub (`faa1a00`); lista `PAREJAS-MOODLE.md` y script preparados fuera de Git, con el sorteo reproducido y cotejado con las 10 parejas aprobadas. El profesor confirma la publicación en Moodle. Configuración acordada: material consultable al publicar, entregas desde el **11/01/2027**, cierre el **27/01/2027 a las 23:59**. No se han cotejado el enlace, los adjuntos ni los ajustes en Moodle. Pendientes: comprobar la actividad y su ítem en el calificador (UD3–Tareas, peso 40 dentro del bloque) y presentar el proyecto el 11/01.

- **Cambio de apertura confirmado por el profesor (28/12):** Moodle mostrará la tarea y sus materiales desde la publicación, pero no admitirá entregas hasta el **lunes 11/01/2027**, día de presentación. No hay trabajo obligatorio en vacaciones. Cierre intacto: **27/01/2027 a las 23:59**. Este acuerdo sustituye «entrega abierta desde la publicación». Enunciado actualizado en la plantilla interna, remoto verificado en `faa1a00`. El profesor configura la tarea en Moodle; en este turno no se ha tocado el curso.

- **Publicado en GitHub y saneado (28/12):** adoptado por indicación docente el enunciado reescrito de `capstoneReescrito/` (sustituido el marcador de cuenta GitHub por `tulkas72`, cuenta docente comprobada). El repositorio plantilla interno `IES-Rafael-Alberti/plantilla-capstone-peliculas`, `fcab6a5`, contiene las 11 rutas del ZIP mínimo más guías, preparador y pruebas; se comprobó el remoto y los enlaces a archivos. El documento de evaluación recoge el commit anterior al test introducido por el texto reescrito. Sin abrir `test.csv`; las 11 pruebas del generador histórico de Lab1 pasan tras exigir destinos explícitos para no regenerar la carpeta retirada. En el repositorio del alumnado (`origin/main`, `ecae698e`) queda un acceso a la plantilla y se han retirado los materiales y las referencias activas del capstone anterior. El directorio docente activo conserva solo ese acceso y `plantilla-capstone/`; los ZIP, cuadernos y documentos anteriores y el resumen duplicado de entrega se conservan fuera de Git en `~/.local/state/pia/archivo-capstone-peliculas-2026-12-28/`. La nota del 28/12 inmediatamente posterior es el estado previo a esta autorización. **Pendiente:** crear la tarea y anunciar parejas en Moodle; no se ha tocado Moodle.

- **Plantilla cotejada con el mínimo del profesor (28/12):** `03-machine-learning/03-practicas/capstoneReescrito/plantilla-peliculas.zip` fija el contenido mínimo, no es un adjunto para Moodle. La copia de trabajo cubre sus 11 rutas; se añadieron `requirements.txt` orientativo y `docs/individual/plantilla.md` y se corrigió el README para funcionar en un repositorio independiente. Se mantienen los recursos operativos que el ZIP no trae pero enlaza o invoca: guías y protocolo, utilidad de partición y pruebas. Enunciado oficial sin sustituir: el profesor decide y hace el eventual cambio. No se modificaron acuerdos de evaluación ni se abrió el test. Siguiente paso: confirmar el enunciado antes de sincronizar la plantilla interna y publicar en Moodle. Sigue pendiente separar el material histórico del directorio padre; no se ha borrado ni incorporado al repositorio plantilla.

- **Confirmación del profesor:** no asistió alumnado a la sesión reciente; la preparación y las pruebas docentes no constituyen una actividad impartida ni acreditan presentación o publicación al grupo.
- **Acordado con el profesor, 21/12:** una sola tarea integradora previa a redes neuronales, dividida en etapas CRISP-DM documentadas en uno o varios Markdown: comprensión del negocio, comprensión de datos, preparación (incluido EDA), modelado y evaluación iterativa. No se exige despliegue. Reservar test antes de las decisiones exploratorias que puedan influir en el modelo; transformaciones aprendidas solo con entrenamiento.
- **Orden de trabajo acordado (21/12):** primero definir y revisar el recorrido; después preparar la plantilla autónoma; una vez completo, plantear la creación del repositorio en GitHub y su configuración como plantilla. Aún no se ha creado ni publicado. La modalidad y parte de la evaluación se acordaron después, el 22/12; siguen pendientes visibilidad, organización y permisos del repositorio plantilla y los detalles de evaluación indicados abajo.
- **Objetivo principal acordado:** predecir la valoración individual de un usuario para una película, como puente hacia recomendadores y redes neuronales. Con MovieLens se evaluaría la predicción sobre interacciones con valoración observada, no si el usuario verá la película ni cómo ordenaría todo el catálogo. Como posible extensión, o eventual segunda parte, abordar la valoración que pueda alcanzar una película como regresión clásica; quedan por definir el objetivo concreto y su dimensión temporal.
- **Recorrido, paso 1 acordado con el profesor (21/12):** una plataforma estima la valoración de un usuario para una película con la información disponible antes de esa valoración; se contrasta con valoraciones conocidas, sin afirmar capacidad de ranking ni de predecir visionados.
- **Recorrido, paso 2 acordado (21/12):** comprender filas, información disponible, valoraciones e historiales; una valoración ausente no implica rechazo. Reservar por fecha validación y test antes de realizar el EDA en entrenamiento.
- **Recorrido, paso 3 acordado (21/12):** separación temporal antes del EDA, información disponible al predecir, transformaciones y estadísticas ajustadas solo con entrenamiento, y tratamiento de usuarios o películas sin historial. Validación para comparar y elegir modelos; test reservado hasta el final.
- **Cortes temporales comunes acordados (21/12):** entrenamiento antes del 01/01/2022 00:00 UTC; validación desde ese instante hasta antes del 01/01/2023 00:00 UTC; test desde ese último instante. El ensayo contabilizó respectivamente 30 293 045, 913 105 y 794 054 valoraciones.
- **Perfiles acordados (21/12):** el recorrido principal mantiene congeladas durante validación y test las estadísticas de usuarios y películas calculadas en entrenamiento. La actualización progresiva puede proponerse como ampliación opcional y escenario separado, con la advertencia de usar solo información estrictamente anterior a cada predicción, sin usar test para volver a seleccionar o ajustar el modelo principal. (La lectura de «ampliación opcional y escenario separado» quedó sustituida el 22/12 por la decisión de perfiles congelados obligatorios y recorrido progresivo adicional: ver la entrada siguiente.)
- **Perfiles: congelado obligatorio y progresivo adicional, decisión final del profesor (22/12), que sustituye la indicación intermedia de elegir un solo camino:** los perfiles congelados —calculados con entrenamiento y sin actualizaciones con validación ni test— son la base común obligatoria; el recorrido de perfiles progresivos (información estrictamente anterior a cada predicción, p. ej. hasta el día anterior) es adicional y voluntario, solo después de completar el congelado, y debe documentarse explícitamente. Se explica su complejidad (orden de disponibilidad y actualizaciones, evitar usar información futura o la propia valoración, evaluación coherente) y se mantiene la aclaración de que los agregados calculados con todo el conjunto de entrenamiento no equivalen a una simulación histórica fila a fila y no deben presentarse como si cada fila usara solo su pasado. Se mantiene sin cambios la detección de autoetiqueta exigida. No se anuncian puntos extra por el recorrido progresivo: las ampliaciones puntuadas siguen siendo clasificación y clustering, el reparto 8 + 1 + 1 no cambia, el progresivo no altera los criterios existentes del trabajo obligatorio y no puede usarse el test para volver a seleccionar o ajustar el modelo principal; la evaluación concreta del recorrido adicional queda sin reglas nuevas ante la ambigüedad, pendiente de decisión docente. **Consideración docente, no decisión ni promesa:** un posible reconocimiento discrecional a quien realice ambos permanece como mera intención del profesor, sin puntos establecidos y sin recogerse en el enunciado ni en el protocolo. Incorporado al borrador del enunciado y a `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/docs/protocolo.md`; sin commit ni push, sin publicación.
- **Andamiaje de plantilla acordado (21/12):** incluir estructura, instrucciones y carga/partición verificable; el alumnado construirá las referencias y el modelo. Preparación en curso dentro del módulo; aún no existe repositorio plantilla en GitHub ni se ha publicado al alumnado.
- **Distribución de datos acordada (21/12):** el alumnado recibirá MovieLens completo desde el principio para aplicar conscientemente la prevención de fuga. La plantilla apartará el test del flujo habitual, pero no impedirá abrirlo desde el ZIP original: su reserva es metodológica, no una protección de acceso.
- [x] **Recordatorio de fuga de datos incorporado al borrador:** ayuda conceptual y ejemplos en `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/docs/protocolo.md`, separados de los criterios obligatorios y sin resolver el ejercicio. Código y documentación integrados en la plantilla del repositorio docente (`d60219b6`); sin publicación al alumnado.
- **Reparto confirmado por el profesor (22/12):** hasta 8 puntos por el recorrido obligatorio de regresión, hasta 1 por la ampliación opcional de clasificación de valoraciones observadas y hasta 1 por clustering de películas con información de entrenamiento. Quien no realice ampliaciones opta como máximo a 8. Deben ser de alcance contenido y reutilizar la preparación de datos. Los descriptores de la rúbrica quedaron aprobados ese mismo día (ver entrada de confirmación más abajo); siguen pendientes la fórmula exacta de nota y la concreción de entregables. La estimación de dedicación es provisional y no está validada en aula. No están publicadas.
- **Ampliación de clasificación, umbral acordado (22/12):** valoraciones observadas de 4 estrellas o más son «altas», inferiores «no altas»; ausencia no implica clase negativa. Propuesta breve en `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/docs/ampliacion-clasificacion.md`: etiqueta y reparto, comparación con referencia en validación, prevención de fuga y métrica justificada. Cinco descriptores de calificación aprobados y registrados en el borrador del enunciado; no publicada.
- **Ampliación de clustering, alcance acordado (22/12):** agrupar películas con características construidas solo con entrenamiento; explicar variables y preparación, aplicar un método y mostrar tamaños y características. El profesor exige interpretar qué representa cada grupo y sus diferencias con apoyo en datos, sin asumir que sean géneros. Borrador `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/docs/ampliacion-clustering.md`; la rúbrica de sus cinco niveles quedó aprobada el 22/12 (ver entrada de rúbrica aprobada más abajo); no publicado.
- [x] **Partición de la plantilla verificada en Linux (22/12):** la [plantilla autónoma en borrador](03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/README.md) incluye documentación, partición en streaming y pruebas sintéticas; referencias y modelo quedan para el alumnado. Tras corregir los riesgos detectados en revisión, 13 pruebas sintéticas pasan y una segunda revisión no encontró hallazgos. Con MovieLens 32M real y ruta con espacios: 48,71 s, 11 988 KiB de memoria residente máxima y 806 MiB para los CSV; recuentos técnicos correctos y salidas idénticas al ensayo previo. Sin calcular métricas de test ni ensayar en Windows. El test está separado metodológicamente, no protegido del acceso al ZIP original.
- **Pendiente de la plantilla:** revisión docente del paquete y concreción de evidencias archivables, fechas y visibilidad. Modalidad y entrega individual del enlace en Moodle acordadas; reparto 8 + 1 + 1, máximos de regresión 2 + 3 + 3 y porcentajes de los niveles también acordados. Aprobados los descriptores de los cinco criterios (22/12), incluidos los tres niveles inferiores de los dos primeros; siguen pendientes el tratamiento de otros incumplimientos, las ponderaciones de CE y otros detalles. Aún no se ha creado ni publicado el repositorio plantilla.
- **Recorrido, paso 4 acordado (21/12):** comparar en las mismas valoraciones de validación la media global y la media por película calculadas con entrenamiento; usar la media global para películas nuevas. Explicar cálculo y respaldo. Las preguntas sobre una película con una sola valoración y el suavizado son pistas opcionales, no un método obligatorio.
- **Recorrido, paso 5 acordado (21/12):** construir al menos un modelo que incorpore información del usuario; explicar datos y tratamiento de usuarios sin historial, ajustar solo con entrenamiento y comparar con las referencias en las mismas valoraciones de validación. Justificar si mejora y en qué casos. El sesgo habitual del usuario es una pista opcional, no un algoritmo obligatorio.
- **Recorrido, paso 6 acordado (21/12):** comparar referencias y modelo con la misma métrica y las mismas valoraciones de validación; comunicar error y recuento global y por usuarios con y sin historial, explicar si mejora y para quién, y justificar elección sin consultar test. Se sugiere RMSE sin imponerla: explicar qué error mide la métrica utilizada, cómo se interpreta y por qué es adecuada; se puede estudiar otra y justificar si es más o menos adecuada, sin comparar directamente valores de métricas distintas. Reflexionar sobre si una mejora global oculta falta de ayuda a usuarios nuevos es pista opcional.
- **Recorrido, paso 7 acordado (21/12):** fijar el modelo elegido con validación y evaluarlo una sola vez en el test reservado; comunicar error global y por usuarios con y sin historial con recuentos, compararlo con validación, explicar diferencias posibles y límites. No reajustar ni elegir usando test. Los cambios posibles entre períodos son pista opcional.
- **Recorrido, paso 8 acordado (21/12):** resumir el modelo elegido y por qué con apoyo en resultados, identificar al menos una limitación de datos y otra de evaluación, y proponer una mejora o pregunta futura sin darla por comprobada. La transición a recomendaciones ordenadas es pista opcional.
- **Acuerdo transversal del recorrido (21/12):** cada etapa separará puntos a cumplir, explícitos y comprobables, de pistas opcionales para quien necesite orientación. Lo evaluable debe figurar en la tarea y su rúbrica; faltan concretar criterios, evidencias y pesos restantes; los máximos de regresión 2 + 3 + 3 están acordados.
- **Reparto de regresión acordado por el profesor (22/12):** problema, datos y preparación: hasta 2 puntos; referencias y modelo: hasta 3; evaluación y reflexión: hasta 3. Registrado en la rúbrica del borrador del proyecto; suma 8. Aprobados los descriptores de los cinco criterios (22/12), incluidos los tres niveles inferiores de los dos primeros criterios; siguen pendientes el tratamiento de otros incumplimientos y las ponderaciones de CE. Sin publicación. Actualizar las vistas de la bóveda cuando se confirme la sincronización.

- **Uso de test para ajustar o seleccionar modelo, acuerdo docente (22/12):** es un fallo grave y el resultado de test deja de ser una evaluación final fiable. Se valoran las demás evidencias; dentro del bloque de evaluación y reflexión de regresión (máximo 3), la penalización es de hasta 0,5 puntos si se detecta y explica el error, o de hasta 1 punto si no se detecta o se presenta el resultado como válido. Son máximos, no descuentos automáticos; se consideran lo ocurrido y la explicación, sin doble descuento por el mismo fallo, puntuación negativa del bloque ni anulación automática del proyecto. Graduación incorporada al borrador `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/ProyectoIntegrador_AnalisisValoracionesPeliculas.md`; queda pendiente el tratamiento de otros incumplimientos. Actualizar `../00-dia-a-dia/POR-DONDE-VAMOS.md` y `TAREAS.md` cuando se confirme el intercambio de Syncthing; no se ha confirmado en este turno. No publicado.
- **Niveles acordados por el profesor (22/12):** Avanzado 100 %, Adecuado 75 %, En desarrollo 50 %, Muy incompleto 25 % y Sin evidencia evaluable 0 % del máximo del criterio, también en las ampliaciones. Ejemplo para 2 puntos: 2 / 1,5 / 1 / 0,5 / 0. En problema, datos y preparación, 2 puntos exigen documentar y comprobar los riesgos y justificar cómo se abordaron; 1,5 puntos corresponde a identificar los riesgos principales y realizar comprobaciones básicas aunque la justificación sea incompleta. En referencias y modelo, 3 puntos exigen además de implementar, justificar decisiones y explicar qué aporta el modelo frente a las referencias; 2,25 puntos corresponden a implementaciones y comparación comprobables aunque la justificación sea limitada. En evaluación y reflexión están aprobados los cinco niveles: 3 puntos por justificar métrica y elección, presentar resultados y desgloses, respetar test e interpretar diferencias y límites; 2,25 por comparación, elección, test reservado y desgloses con alguna justificación o interpretación limitada; 1,5 por resultados sin desgloses, justificaciones o reflexiones importantes; 0,75 por algún resultado o comentario comprobable sin evaluación suficiente; 0 sin resultados ni reflexión evaluables. Registrado en el borrador. Los tres niveles inferiores de los dos primeros criterios están aprobados (22/12): trabajo evaluable pero implementación, preparación o explicación parcial con aspectos importantes sin cubrir en 50 %, y solo fragmento o descripción comprobable insuficiente para valorar el proceso completo en 25 %; 0 % sin evidencia evaluable. Los descriptores concretos de la tabla ya recogen ese sentido y no han requerido cambios. Los cinco niveles de clasificación y agrupamiento están aprobados como se detalla más abajo. La graduación acordada por uso indebido de test se aplica sin bajar automáticamente de nivel y descontar otra vez por el mismo fallo; el tratamiento de otros incumplimientos queda pendiente. Actualizar las vistas de la bóveda cuando se confirme el intercambio entre dispositivos.
- **Checklist en el enunciado acordada (22/12):** las mini tareas por etapa de `plantilla-capstone/docs/recorrido.md` se han incorporado al borrador de enunciado, con pistas separadas. La checklist ayuda a organizarse; la calificación dependerá de las evidencias y de su calidad según la rúbrica, no simplemente del número de casillas marcadas. Descriptores de los cinco criterios aprobados (22/12); siguen pendientes la revisión completa de la evaluación, los detalles de evaluación restantes y la publicación del enunciado y su rúbrica.
- [x] **Enunciado y rúbrica en borrador (22/12):** `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/ProyectoIntegrador_AnalisisValoracionesPeliculas.md` integra las ocho etapas y checklist, entregables propuestos, relación orientativa de evidencias con RA2.c/d/e y rúbrica cualitativa con máximos 8 + 1 + 1. Revisado contra la programación local y el protocolo; 13 pruebas de la plantilla pasan en Linux. El README enlaza el borrador sin sustituir el enunciado. Descriptores de los cinco criterios aprobados (22/12); siguen pendientes los contenidos y la comprobación de los entregables —las rutas quedaron aprobadas el 22/12, incluido el reparto `notebooks/`/`src/`—, el tratamiento de otros incumplimientos, las ponderaciones de CE, la regla operativa completa de nota y las fechas; no publicado ni repositorio plantilla creado.
- [x] **Nombre exacto del archivo del enunciado (22/12):** el profesor precisó el nombre `ProyectoIntegrador_AnalisisValoracionesPeliculas.md`, en la misma carpeta `plantilla-capstone/`; el README queda para información técnica y enlaces, sin sustituir al enunciado. El archivo `Proyecto integrador - análisis de valoraciones de películas.md` se ha renombrado con `mv` preservando todo su contenido, y se han actualizado las referencias directas al nombre antiguo en el README de la plantilla, `HORIZONTE.md` y esta hoja de ruta; los enlaces relativos verifican. El nombre es exclusivamente ASCII, lo que evita el problema de codificación que estaba pendiente de comprobar en Windows. Sin commit ni push; el cambio queda pendiente de consolidación.
- **README con enlace al enunciado y al índice del análisis (22/12):** el profesor aprueba que el README incluya, además de las instrucciones técnicas, un enlace al enunciado y al índice `docs/analisis.md` del análisis del equipo. Registrado como requisito del README en la tabla de rutas del enunciado. En el README de la plantilla el índice no se enlaza todavía —`docs/analisis.md` no existe y es entrega del alumnado—: se describe como compromiso del equipo sin enlace activo, para no crear un enlace roto. No se crea el archivo.
- **Contenido de `docs/preparacion.md` aprobado (22/12):** problema (qué valoración se predice y sus límites), datos (qué contiene una fila, exploración solo con entrenamiento y calidad de los datos), preparación (cortes temporales y recuentos, variables construidas, tratamiento de usuarios y películas sin historial) y comprobaciones (disponibilidad temporal de la información y cómo se aborda la fuga, incluida la autoetiqueta); explicar qué, por qué y las comprobaciones con sus resultados y referencias al código, sin duplicar íntegramente los cuadernos. Se conserva la condición acordada de puntuación parcial cuando se identifica y explica la fuga de autoetiqueta sin resolverla correctamente: no se exige la resolución como requisito nuevo ni se valida un modelo con fuga. Registrado en el enunciado; no se crea el archivo (entrega del alumnado).
- **Contenido de `docs/modelado.md` aprobado (22/12):** las dos referencias —media global y media por película, con su alternativa para películas sin historial—, el modelo con información del usuario (variables, preparación y tratamiento de usuarios sin historial) y los resultados y comparaciones en validación, con referencia al código que los genera. La comparación conjunta, la elección del modelo y su justificación permanecen en `docs/evaluacion.md`. Registrado en el enunciado; no se crea el archivo (entrega del alumnado).
- **Contenido de `docs/evaluacion.md` aprobado (22/12):** validación y elección (métrica, comparación conjunta y justificación), test con su uso único respetado (resultado final, errores y recuentos globales y por usuarios con y sin historial, comparación con validación, grupos vacíos indicados sin métrica inventada) y reflexión (conclusiones, limitación de los datos y de la evaluación, mejora o pregunta futura sin darla por comprobada), con referencias al código y todas las condiciones previas (sin reelegir ni reajustar con test, desgloses exigidos). Registrado en el enunciado; no se crea el archivo (entrega del alumnado). Queda pendiente el contenido detallado de otros documentos, como `docs/analisis.md`.
- **Revisión docente por un compañero antes de publicar (22/12):** cuando la plantilla y el enunciado estén completos, el profesor los pasará a un compañero para revisión y prueba de las instrucciones antes de publicarlos. Es un paso de control docente aún pendiente de realizarse; no se impone al alumnado una revisión por compañeros ni figura como requisito del trabajo, y no consta que se haya hecho. Condición del proceso docente, no nueva exigencia del enunciado ni de la plantilla.
- **Entrega y modalidad acordadas (22/12):** de momento, los grupos del proyecto se formarán mediante sorteo aleatorio, habitualmente en parejas y, si hace falta, en grupos de tres. Cada integrante debe entregar personalmente en Moodle el enlace al repositorio compartido de su equipo; la entrega de un compañero no sustituye la propia y **sin entrega individual no hay nota**. No implica automáticamente cero, suspenso definitivo ni sanción por retraso: tratamiento y plazos pendientes. Cada integrante incluirá en el repositorio compartido un documento individual identificado con la explicación de su aportación personal al trabajo del equipo, sus conclusiones, lo que ha aprendido y las dificultades encontradas; puede añadir otras reflexiones. Registrado en `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/ProyectoIntegrador_AnalisisValoracionesPeliculas.md`; quedan pendientes las posibles preguntas adicionales del documento y decidir si habrá una entrega adicional de este en Moodle; la ruta quedó aprobada el 22/12: `docs/individual/` con la convención de nombre acordada (ver entrada de organización de la documentación); siguen pendientes otras reglas de evaluación y la revisión individual por CE; la fórmula de suma quedó aprobada el 23/12. No se ha fijado extensión ni formato. Siguiente paso: concretar estos extremos y revisar el borrador antes de publicarlo. Pendiente actualizar las vistas de la bóveda cuando se confirme la seguridad de la sincronización.
- **Versión de corrección acordada (22/12):** cada estudiante indicará en Moodle, junto al enlace, el identificador del último commit que entrega, para dejar constancia de la versión. Se corregirá el último commit anterior a la hora de cierre en la rama elegida: la principal, salvo que el equipo avise de qué otra rama quiere usar. Los commits posteriores no se corregirán salvo explicación muy justificada. Registrado en el borrador del enunciado. Sigue pendiente definir un procedimiento verificable que establezca la disponibilidad anterior al cierre y el tratamiento de excepciones: ni el identificador entregado prueba que se haya subido al repositorio ni la fecha del commit prueba por sí sola cuándo se publicó. No se han fijado canal ni plazo para el aviso. Actualizar las vistas de la bóveda cuando se confirme la seguridad de la sincronización.
- **Previsión de presentación y plazo (22/12):** el profesor prevé presentar el proyecto en Moodle para lectura anticipada durante las vacaciones, sin exigir trabajo en ese período; el plazo de entrega se fijará después de vacaciones. Registrado en el borrador docente del enunciado; no consta presentación ni publicación. Pendiente revisar y aprobar el borrador antes de distribuirlo y concretar el plazo tras las vacaciones. Actualizar las vistas de la bóveda cuando se confirme la seguridad de la sincronización.
- **Estimación provisional de dedicación (22/12), no validada en aula:** incorporadas al borrador aproximadamente 20–40 horas por estudiante para la parte obligatoria, incluyendo preparación, documentación y reflexión individual; las ampliaciones pueden requerir tiempo adicional. Una estimación independiente previa contemplaba 14–40 horas; se usa 20–40 como rango central aproximado, sin precisión falsa. Es un juicio orientativo de planificación, no un plazo ni una exigencia de trabajo en vacaciones; depende de experiencia, coordinación, equipo y problemas con los datos de MovieLens 32M. Pendiente ajustarla tras observar al alumnado y actualizar las vistas de la bóveda cuando se confirme la seguridad de sincronización.
- **Evaluación y reflexiones individuales acordadas (22/12):** integrantes de un mismo equipo pueden recibir notas diferentes. Las reflexiones son personales y pueden compartir conclusiones del trabajo común; su coincidencia por sí sola no se penaliza. Si se detecta texto sustancialmente copiado, se revisará y se pedirá explicación antes de aplicar una posible penalización. Acuerdos incorporados al borrador del proyecto; siguen pendientes las reglas de evaluación y los demás extremos indicados arriba.
- **Rutas de evidencias de las ampliaciones aprobadas (22/12):** las evidencias de cada ampliación se registran en archivos independientes y opcionales: `docs/ampliacion-1-resultados.md` solo si se realiza la ampliación de clasificación y `docs/ampliacion-2-resultados.md` solo si se realiza la de agrupamiento; no se exige realizar ambas y quien no realice una ampliación no necesita su archivo. Esta decisión **sustituye la propuesta única de `docs/ampliaciones.md`**, retirada de la tabla de rutas del borrador del enunciado. Los archivos de resultados se distinguen de las guías ya existentes `docs/ampliacion-clasificacion.md` y `docs/ampliacion-clustering.md`, que orientan cómo hacer cada ampliación y no recogen evidencias. Registrado en el borrador del enunciado (tabla de rutas, párrafo de rutas aprobadas y secciones de ampliaciones). No se crean los archivos ni la carpeta: son entregas del alumnado. Siguen pendientes el contenido detallado de los documentos de evidencias y los demás extremos indicados arriba; no publicado.
- **Uso de IA y trazabilidad acordados por el profesor (22/12):** se permite como apoyo; cada estudiante debe comprender, comprobar y explicar lo entregado y redactar su reflexión individual desde su experiencia. El repositorio documentará herramientas y usos relevantes, aportaciones incorporadas y su verificación; cada integrante indicará su uso o no uso. Si se usa IA, se conservarán el prompt inicial relevante y una selección de prompts que hayan influido en decisiones, código o análisis importantes, indicando para cada uno la aportación de la respuesta y cómo se comprobó. No se exige guardar todos los prompts ni un formato específico; no se incluirán claves ni datos sensibles y no se garantiza la reproducción exacta de respuestas de IA. Incorporado al borrador; quedó aprobada la ruta común `docs/uso-ia.md` (ver entrada siguiente). El cuestionario asociado quedó decidido el 25/12 (cuarta pregunta de ensayo sobre el propio uso de IA, sin peso propio; régimen etiquetado «libre con bitácora»). No se han fijado herramientas, controles de detección ni penalizaciones nuevas; no publicado.
- **Trazabilidad de IA con ruta aprobada (22/12):** el profesor aprobó `docs/uso-ia.md` como documento común del equipo con la trazabilidad del uso de IA: herramientas y usos relevantes, aportaciones incorporadas, comprobaciones y selección de prompts relevantes, según las exigencias ya acordadas (prompt inicial relevante y selección de los que hayan influido, indicando aportación y comprobación de cada uno; sin guardar todos los prompts ni formato específico; sin claves ni datos sensibles). Cada integrante indicará además en su documento individual (`docs/individual/`) su uso o no uso de IA. Registrado en el borrador del enunciado (párrafo de trazabilidad, tabla de rutas y documento individual). No se crea el archivo: es entrega del alumnado. Siguen pendientes los demás extremos indicados arriba, no el cuestionario asociado (decidido el 25/12); no publicado.
- **Reproducibilidad de la entrega acordada (22/12):** el repositorio documentará preparación del entorno y obtención de datos, versiones y configuraciones relevantes, comandos o cuadernos en orden, generación y verificación de resultados y explicación de variaciones. Incorporado al borrador del proyecto; las rutas principales de documentación quedaron aprobadas el 22/12 (ver entradas de organización de la documentación, de rutas de evidencias de las ampliaciones y de trazabilidad de IA), y sigue pendiente la comprobación de instrucciones ejecutables. Sin publicación. Actualizar las vistas de la bóveda cuando se confirme la seguridad de la sincronización.
- [x] **Autoetiqueta en regresión, exigencia acordada incorporada al enunciado:** se explica con el ejemplo de una valoración de 5 estrellas incluida en su propia media y se pide revisar las estadísticas derivadas de valoraciones y explicar cómo evitar la contribución de cada ejemplo a sus propias características de entrenamiento. Sin imponer técnica; también se exige respetar los cortes temporales, pues excluir la propia valoración no evita por sí solo usar información futura. El enunciado sigue en borrador, pendiente de revisión y publicación.
- **Puntuación parcial por análisis de autoetiqueta, confirmación docente (22/12):** si se identifica y explica el riesgo pero no se resuelve correctamente, se puede valorar parcialmente el análisis, sin validar un modelo con fuga; el resultado afectado no es fiable. Incorporado al enunciado sin fijar puntos específicos; los descriptores de los cinco criterios están aprobados (ver entrada de confirmación), siguen pendientes las ponderaciones de CE.
- **Redondeo y uso de IA en la calificación, acuerdo docente (22/12):** las calificaciones intermedias conservan sus decimales (criterios, bloques y suma de la tarea); el redondeo habitual —fracción igual o superior a 0,5 al entero superior— se aplica solamente a la nota final media que se introduce en plataforma. La nota del proyecto es una nota de tarea: no se confunde con la nota final del módulo ni del período, que se obtiene después con las medias establecidas. No se fija regla de nota mínima (como una escala mínima de 1); queda pendiente cómo tratar un cero o la no entrega. En cuanto al uso de IA: no se recorta ni se trunca la nota por la impresión de su uso; la comprensión y el aprendizaje se valoran mediante evidencias individuales, reflexión personal y trazabilidad, pidiendo al estudiante explicación de una decisión o resultado si hace falta, y reflejando lo observado en los criterios pertinentes de la rúbrica; sin procedimiento obligatorio adicional ni pesos o presunción de IA. Registrado en el borrador del enunciado. Actualizar las vistas de la bóveda cuando se confirme la sincronización; el commit y el push se harán en casa.
- **Bóveda actualizada (23/12):** el relevo y el acuerdo de evaluación parcial figuran en `../00-dia-a-dia/POR-DONDE-VAMOS.md`, `TAREAS.md` y `HOY.md`. No se anota una clase impartida.
- **Entrega principal acordada (22/12):** el repositorio del proyecto será la entrega principal y permitirá revisar parte del proceso; documentación, código y apreciaciones constituirán evidencias del trabajo. El enlace se entrega individualmente en Moodle y la modalidad y el criterio de versión están acordados como se indica arriba; quedan por concretar los formatos, la visibilidad y la verificación de disponibilidad y excepciones; las rutas de la documentación del análisis y del documento individual quedaron aprobadas el 22/12 (ver entrada de organización de la documentación).
- **Nombre del enunciado y organización acordados (22/12):** la tarea se llamará «Proyecto integrador: análisis de valoraciones de películas». El enunciado está redactado en borrador en un Markdown propio, no en `README.md`; el profesor precisó después el nombre de archivo exacto, `ProyectoIntegrador_AnalisisValoracionesPeliculas.md` (ver entrada correspondiente), exclusivamente ASCII, lo que evita el problema de codificación que estaba pendiente de comprobar en Windows. `README.md` puede orientar sobre ejecución y localización; documentación en `docs/` y código según el reparto acordado el 22/12 en la entrada siguiente. No versionar MovieLens ni los CSV generados.
- **Organización de la documentación del análisis acordada (22/12):** el profesor aprobó mantener `docs/analisis.md` como índice central, con enlaces a documentos separados por bloques para facilitar la consulta y el trabajo paralelo, y agrupar las ocho etapas en tres documentos con reparto concreto: `docs/preparacion.md` para las etapas 1–3 (comprender el problema, comprender los datos y preparar los datos), `docs/modelado.md` para las etapas 4–5 (construir referencias y construir un modelo, con las comparaciones en validación) y `docs/evaluacion.md` para las etapas 6–8 (comparación conjunta y elección, evaluación en test y reflexión final). La comparación conjunta y la elección figuran en el bloque de evaluación, aunque el modelado recoge las comparaciones en validación. Aprobada también `docs/individual/` como carpeta compartida para el documento identificado de cada integrante —aportación personal, conclusiones, lo aprendido y dificultades, ya acordados—, con la convención de nombre: nombre y apellidos sin tildes ni espacios, separados por guiones (p. ej. `docs/individual/ana-garcia-lopez.md`). Registrado en el borrador del enunciado. No se han creado los documentos ni la carpeta: son entregas del alumnado. Siguen pendientes los posibles preguntas adicionales del documento individual, una eventual entrega adicional en Moodle, la extensión y el formato, y la regla operativa completa de nota; los contenidos de `docs/preparacion.md`, `docs/modelado.md` y `docs/evaluacion.md` quedaron aprobados el 22/12 (ver entradas correspondientes) y no se han fijado reglas adicionales no acordadas. Actualizar las vistas de la bóveda cuando se confirme la sincronización.
- **Reparto de código en el proyecto acordado (22/12):** `notebooks/` acoge la exploración, los experimentos y el análisis ejecutable; `src/` queda solo para el código reutilizable que el equipo decida extraer, y ya incluye `src/movielens_split.py` en la plantilla para la partición verificable. **No se obliga a desarrollar código nuevo en `src/`:** el trabajo puede resolverse con cuadernos claros y ejecutables que sigan las instrucciones del `README.md`. Se mantiene la no-exigencia de despliegue, ya recogida en el enunciado. Registrado en el borrador `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/ProyectoIntegrador_AnalisisValoracionesPeliculas.md` (párrafo de entrega y tabla de rutas). Siguen pendientes los contenidos exactos de los entregables y su comprobación, además de los demás extremos indicados arriba; sin publicación ni repositorio plantilla creado. Actualizar las vistas de la bóveda cuando se confirme la sincronización.
- **Dataset de trabajo — decisión docente (21/12):** el profesor da por válida la viabilidad del primer ajuste y se continúa preparando el capstone con MovieLens 32M completo, sin esperar una nueva prueba en Windows. Esto no acredita tiempos ni ejecución del ajuste en ese sistema ni garantiza la viabilidad de modelos más exigentes. Tiene `ratings.csv` (`userId,movieId,rating,timestamp`) y `movies.csv` (`movieId,title,genres`); el CSV de valoraciones no está ordenado por fecha. Según el [README oficial](https://files.grouplens.org/datasets/movielens/ml-32m-README.html), se permite redistribuir bajo las mismas condiciones de licencia. Para la plantilla se propone enlazar a la [descarga oficial](https://grouplens.org/datasets/movielens/32m/) y no versionar el ZIP ni los CSV. ZIP descargado para el ensayo local: 238 950 008 bytes; SHA-256 calculado `e4a68655d7386b8f95f2f2424b2ff975dfdd15ffd59e0d864a14dca43e99d6ee`.
- [x] **Primera comprobación local (21/12):** lectura desde el ZIP de 32 000 204 valoraciones (de 0,5 a 5 estrellas en saltos de 0,5) y 87 585 fichas de películas, sin referencias a películas ausentes. Se ensayaron los cortes de 2022 y 2023 posteriormente acordados. Datos y salida temporal en `/tmp/opencode/pia-movielens.SuhI2G/`; no se han versionado.
- [x] **Referencias simples en validación (21/12):** RMSE en estrellas: 1,086 con la media global, 1,062 con la media por usuario y 1,010 con la media por película. Ambas medias por entidad se calcularon solo en entrenamiento y se suavizaron con 10 observaciones equivalentes a la media global, que también sirve para entidades nuevas. **Arranque en frío:** 616 556 de 913 105 valoraciones de validación proceden de usuarios sin historial en entrenamiento (67,5 %). Conviene informar del error global y separarlo por presencia de historial; no eliminar los casos nuevos para mejorar la cifra. El test no recibió predicciones. Ensayo local, dos pasadas de lectura en CPU: 148,24 s y 80 364 KiB de memoria residente máxima; no mide el coste de un modelo más complejo ni representa el aula.
- **Lista provisional para comentar en clase:** `03-machine-learning/03-practicas/midterm-capstone/Peliculas/lista-provisional-capstone-peliculas.md`. No consta presentación ni publicación al alumnado. La previsión inicial de publicar el 22/12 queda superada por la previsión de presentación para lectura anticipada durante vacaciones; sigue condicionada a la revisión y aprobación del material y no equivale a una fecha de entrega.
- [x] **Kit docente offline preparado y comprobado (21/12):** [guía Windows/Linux](03-machine-learning/99-profesor/kit-movielens-aula/GUIA-AULA.md), autoprueba sintética, ensayo con biblioteca estándar y hoja de registro por puesto. ZIP de traslado local `03-machine-learning/99-profesor/kit-movielens-aula/capstone-movielens-aula.zip`: incluye `ml-32m.zip` intacto, el README/licencia original de GroupLens y la documentación del kit en Markdown, sin HTML. Integridad, extracción en carpeta con espacios, autoprueba y ensayo completo verificados en Linux (108,3 s, 66 472 KiB de memoria residente máxima); `REFERENCIA-LINUX.json` junto al ZIP, con los mismos recuentos y RMSE de validación que el primer ensayo. El ZIP y su comprobante no se añaden a Git ni a la bóveda.
- [x] **Primera prueba en un puesto Windows del alumnado:** el profesor comunicó el 21/12 que probó MovieLens en ese puesto y que funcionó correctamente. No constan el JSON, los tiempos, el uso de memoria ni comprobaciones en otros puestos. No se da por impartida ni publicada la tarea.
- [x] **Primer modelo personalizado entrenado en Linux (21/12):** [script del kit](03-machine-learning/99-profesor/kit-movielens-aula/entrenar_movielens.py) con dos ajustes secuenciales: media por película suavizada hacia la media global y corrección por usuario sobre los residuos de entrenamiento, suavizada hacia cero (10 pseudoobservaciones en cada ajuste). De referencia a modelo, RMSE de validación: global 1,010 → 0,986 (913 105 valoraciones), con historial 0,957 → 0,878 (296 549), sin historial 1,034 → 1,034 (616 556). Test sin predicciones. Desde el ZIP completo en Linux: 146,6 s de ajuste, 45,4 s de validación y 67 040 KiB de memoria residente máxima. `REFERENCIA-MODELO-LINUX.json` junto al ZIP, con métricas y recuentos contrastados; no cierra el protocolo definitivo ni acredita una prueba del modelo en Windows. **Histórico no conforme (22/12, noche):** estas métricas corresponden al ajuste con autoetiqueta (residuo que incluía la propia valoración); el archivo se conserva renombrado como `REFERENCIA-MODELO-LINUX-no-conforme.json` y el ajuste corregido se revalidó en validación (ver entrada «Corrección de autoetiqueta trasladada al kit docente»).
- **Recorrido en revisión:** `03-machine-learning/03-practicas/midterm-capstone/Peliculas/recorrido-propuesto-capstone.md` es una propuesta para el profesor, no enunciado ni publicación. Resume CRISP-DM hasta evaluación, los cortes temporales acordados y las decisiones pendientes.
- **Clasificación opcional, rúbrica aprobada (22/12):** 1 punto por construir y comparar clasificador y referencia, justificar etiqueta y métrica, explicar la prevención de fuga e interpretar resultados; 0,75 por construir y comparar ambos y explicar etiqueta, fuga y métrica, con alguna justificación o interpretación limitada; 0,5 por implementación o comparación parcial o falta de explicaciones importantes; 0,25 por algún fragmento comprobable sin comparación o explicación suficientes; 0 si no se realiza o no hay evidencia evaluable. Registrado en el borrador. Los niveles inferiores de los dos primeros criterios ya no están pendientes: están aprobados (22/12) como se detalla en la entrada de niveles.
- **Agrupamiento opcional, rúbrica aprobada (22/12):** 1 punto por construir grupos solo con entrenamiento, justificar características y método e interpretar grupos con evidencia y límites; 0,75 por construir grupos con entrenamiento, explicar tamaños y diferencias, interpretarlos e indicar una limitación, aunque la justificación sea limitada; 0,5 por agrupamiento o interpretación parcial; 0,25 por fragmento comprobable sin descripción o interpretación suficientes; 0 si no se realiza o no hay evidencia evaluable. Registrado en el borrador; no publicado.
- **Confirmación docente de los tres niveles inferiores de los dos primeros criterios (22/12):** aprobados el 50 % (trabajo evaluable pero implementación, preparación o explicación parcial, con aspectos importantes sin cubrir), el 25 % (solo un fragmento o una descripción comprobable, insuficiente para valorar el proceso completo) y el 0 % (sin evidencia evaluable). Los descriptores concretos ya presentes en la tabla del borrador recogen ese sentido y sus distinciones, por lo que no han requerido ajustes. Con esto están aprobados los descriptores de los cinco criterios de la rúbrica (regresión 2 + 3 + 3, clasificación y agrupamiento). Quedan pendientes el tratamiento de otros incumplimientos, las ponderaciones de CE, la regla operativa completa de nota y la autorización de publicación; la aprobación de descriptores no equivale a la revisión completa de la evaluación ni a la publicación. Registrado en el borrador del enunciado.
- **Siguiente paso:** concretar las evidencias y condiciones pendientes —las rutas de documentación y el reparto `notebooks/`/`src/` quedaron aprobados el 22/12—. La viabilidad del itinerario es técnica y parcial: la mecánica de los pasos 4–7 se ensayó en Linux con datos reales (22/12, tarde, entrada del flujo integral), pero ese ensayo no acredita conformidad metodológica —autoetiqueta en la fase B del flujo y en el ajuste del kit, verificado por lectura del código—, el test se abrió una sola vez en ese ensayo no conforme y no se ejecuta de nuevo, y el recorrido completo (pasos 1–3 y 8) sigue sin ensayar; con la corrección del ajuste de usuario pendiente de adoptarse (variante LOO revisada de forma independiente; abiertos el enfoque temporal y el traslado al kit), se decide la creación del repositorio plantilla; sin publicar todavía. Repetir el ajuste en un puesto Windows es recomendable, no bloqueante; no consta realizado. La fórmula de suma y la precedencia para el test de regresión quedaron aprobadas el 23/12; el test de clasificación quedó resuelto el 24/12 y la operativa de autoetiqueta quedó resuelta y el siguiente punto son las preguntas individuales post-entrega; las demás operativas permanecen pendientes (ver entrada correspondiente). Actualizar las vistas de la bóveda cuando se confirme la sincronización.
- **Cierre parcial (22/12):** el profesor indica que el commit y el push se harán en casa. Permanecen cambios locales previos y del proyecto sin consolidar; no se ha hecho commit ni push en este cierre y no se afirma sincronización. Revisar y separar los cambios antes de consolidarlos.
- **Estado previo:** el enunciado, el entregable, la rúbrica y los tres cuadernos base revisados en `5d2d28b1` corresponden al objetivo anterior (clasificar si una película alcanza IMDb ≥ 7), no al nuevo. Son referencia de proceso, no la tarea vigente. El snapshot local de 154 películas coincide con su manifiesto, pero no se ha distribuido. El reparto general 8 + 1 + 1, la modalidad y el canal individual del enlace están acordados; los descriptores de la rúbrica quedaron aprobados después (22/12) y siguen pendientes la regla operativa completa de nota y las fechas. No abierto en Moodle. Las ideas de Lab2, Lab3 y FAQ quedan para otro momento, sin decisiones.
- [x] **Saneamiento de la documentación de la plantilla (22/12, tarde):** coherenciados el enunciado, el README de la plantilla y las guías con los acuerdos del 22/12 ya registrados en esta hoja. En `ProyectoIntegrador_AnalisisValoracionesPeliculas.md`: nota de cabecera, párrafo de entrega (dos-puntos colgante eliminado y remisión a la tabla), tabla de rutas retitulada «Ruta desde la raíz — aprobada el 22/12» con párrafo que separa ruta aprobada de comprobación pendiente, y condiciones pendientes reajustadas (comprobación de entregables con instrucciones ejecutables reales; ruta `docs/individual/` y convención de nombre marcadas como aprobadas, pendientes las preguntas adicionales, la entrega adicional en Moodle y la revisión individual por CE). En el `README.md`: sección «Condiciones pendientes» reescrita, porque afirmaba pendientes la modalidad, el canal y la rúbrica detallada, contradiciendo la entrega individual del enlace en Moodle acordada y los descriptores aprobados; ahora distingue pendientes reales (autorización de publicación, fechas, visibilidad, regla operativa de nota, ponderaciones de CE, otros incumplimientos). En `docs/ampliacion-clasificacion.md` y `docs/ampliacion-clustering.md`: el encabezado ya no dice «rúbrica detallada… pendiente», señala los descriptores de los cinco niveles aprobados (22/12) y su archivo de resultados (`docs/ampliacion-1-resultados.md` / `docs/ampliacion-2-resultados.md`). En `docs/recorrido.md`: la rúbrica ya no aparece como «aún pendiente» sin más, sino como del borrador del enunciado con descriptores aprobados sin publicar. En `HORIZONTE.md` (entrada del capstone del relevo 22/12): «faltan aprobación docente, rúbrica operativa y condiciones» sustituido por el estado exacto de descriptores aprobados y pendientes de nota, ponderaciones, revisión completa y autorización. No se han creado archivos de entregas del alumnado, ni cambiado fechas, calificación, CE, visibilidad ni modalidad; solo coherencia documental.
- [x] **Flujo integral MovieLens 32M ejecutado (22/12, tarde): viabilidad técnica parcial, sin acreditar conformidad metodológica.** Ejecución de extremo a extremo del flujo auxiliar con datos reales, abriendo test una sola vez. Todo en Linux (Python 3.10.12, equipo docente), leyendo los CSV de la partición generada ese mismo turno por la plantilla. La fuente fue el `ml-32m.zip` del kit docente, verificado por SHA-256 (`e4a686…d6ee`) y CRC del ZIP antes de extraerlo a `/tmp/opencode`; sin descargas ni datos nuevos. **Partición re-ejecutada** con ruta con espacios: 47,10 s, 11,5 MiB RSS y recuentos 30 293 045 / 913 105 / 794 054 (idénticos a los acordados). **Flujo posterior** (estadísticas de películas y media global, corrección por usuario, ambos ajustes solo con entrenamiento; comparación de media global, media por película y modelo con información del usuario en las mismas filas de validación; elección fijada por RMSE de validación sin abrir test; un único uso de test con el aviso explícito de la plantilla): 89,19 s en total —ajuste de películas 37,96 s, ajuste de usuario 43,97 s, validación 4,34 s, test 2,91 s— y 64,4 MiB de memoria residente máxima; pipeline integral completo ≈ 2 min 16 s. **Referencias y modelo en validación coinciden con los ensayos previos del kit:** RMSE global 1,086 (media global), 1,010 (base por película) y 0,986 (modelo); con historial 0,957 → 0,878 sobre 296 549; sin historial 1,034 sobre 616 556 (el modelo coincide con la base sin historial, perfiles congelados). **Resultado nuevo en test** (794 054 valoraciones, modelo elegido por validación): RMSE global 0,943, MAE 0,717; con historial 0,860 sobre 188 022; sin historial 0,968 sobre 606 032. El error en test resulta algo menor que en validación. **Fallo esencial detectado en revisión independiente y verificado después por lectura del código, sin nueva ejecución (22/12):** en la fase B del flujo (`/tmp/opencode/pia-integral-20261222/flujo_integral.py`, líneas 102–110) el residuo de entrenamiento `rating - estimate(movies, movie, mean)` se calcula contra estadísticas de película que incluyen la propia fila y una media global que también la incluye: autoetiqueta en la característica de la que depende la corrección por usuario, exactamente la contribución de cada ejemplo a sus propias características que el enunciado pide evitar y explicar. El mismo patrón está presente en el ajuste del kit (`03-machine-learning/99-profesor/kit-movielens-aula/entrenar_movielens.py`, línea 107, contrastado por lectura). **Consecuencias:** el ensayo no acredita conformidad metodológica del itinerario ni que el modelo evite la fuga; las cifras de modelo con ajuste de usuario aquí registradas y las de los ensayos previos del kit (0,986 global y 0,878 con historial en validación; 0,943 global, 0,860 con historial y 0,968 sin historial en test) corresponden a un flujo no conforme y no valen como evaluación final fiable. Las referencias sin ajuste de usuario (1,086 media global y 1,010 base por película) no están afectadas. El efecto numérico esperado es pequeño (LAMBDA = 10 frente a recuentos de millones de valoraciones por película), pero no se ha medido. **El test se abrió una sola vez, en este ensayo no conforme, y no se ejecuta de nuevo**; cualquier revalidación se limita a validación. **Límites:** ensayo en el equipo docente Linux, no representa el aula ni Windows; el script del flujo es auxiliar temporal en `/tmp/opencode/pia-integral-20261222/` (junto a `resultado-flujo-integral.json` y la partición), no forma parte de la plantilla ni de los entregables y no altera datos preexistentes; no mide el coste de modelos más exigentes que los de referencia ni la ejecución por un estudiante sin experiencia; el ensayo en un puesto Windows sigue pendiente (recomendable, no bloqueante). **Alcance del ensayo:** la partición era una repetición de un paso ya verificado; el flujo cubre solo la mecánica de los pasos 4–7 (referencias, ajuste de usuario, comparación en validación y apertura única de test). Los pasos 1–3 (comprensión del problema y de los datos, EDA y preparación) y el paso 8 (reflexión sobre limitaciones y mejora futura) no están cubiertos por ningún ensayo, por lo que no existe viabilidad integral validada: lo acreditado es viabilidad técnica parcial de la mecánica 4–7, pendiente de corregir el ajuste de usuario, revalidarlo en validación y ensayar Windows/aula.
- [x] **Variante LOO del flujo integral como corrección de la autoetiqueta (22/12, tarde): revisión independiente completada y variante endurecida; enfoque temporal decidido y traslado al kit completado (22/12, noche, ver entrada «Corrección de autoetiqueta trasladada al kit docente»):** variante temporal en `/tmp/opencode/pia-integral-20261222/flujo_integral_loo.py`, junto a `pruebas_loo.py` y `resultado-flujo-integral-loo.json`; no forma parte de la plantilla ni del kit. Verificado por lectura: el residuo de la fase B se calcula fila a fila excluyendo la propia observación tanto de la media de la película como de la media global (leave-one-out directo, función `loo_estimates`), lo que corrige directamente la autoinclusión detectada en el flujo original; la variante no abre `test.csv` en ningún momento (`usos_de_test: 0`, `test_abierto: false` en el JSON; la interfaz solo acepta train/val/salida). Ejecución con datos reales solo de entrenamiento y validación: 30 293 045 filas de entrenamiento y 913 105 de validación, sin fila de test. Las métricas de validación coinciden con los ensayos previos: RMSE global 1,086 (media global), 1,010 (base por película) y 0,986 (modelo); con historial 0,957 → 0,878 (296 549); sin historial 1,034 (616 556). Añade diagnósticos LOO de entrenamiento por separado (RMSE 1,059 media global LOO y 0,959 base película LOO), con nota metodológica explícita de que los agregados totales con los que se predice validación NO equivalen a la cronología fila a fila y que ninguno de los dos juegos de errores sustituye al otro. Casos borde sin datos inventados: película con una sola observación decae en el prior global LOO; entrenamiento de una fila se contabiliza en `sin_estimacion_loo` sin fabricar valores. **Revisión independiente completada (22/12, tarde), por lectura del código y pruebas ejecutadas:** la corrección es suficiente contra la autoetiqueta detectada —el LOO excluye la contribución directa de la fila propia tanto de la media de película como de la media global— pero **no es una evaluación cronológica**: cada fila sigue usando el resto de las filas del MISMO entrenamiento, incluidas las posteriores (declarado así en `nota_metodologica`); el agregado de usuario contiene el residuo LOO de las propias filas de entrenamiento del usuario y se aplica solo a filas de validación, nunca a las de train que lo generaron. La variante está endurecida respecto a la versión ejecutada con datos reales: usuarios vistos en entrenamiento separados de perfiles disponibles (`usuarios_vistos_entrenamiento` frente a `perfiles_usuario`, con usuario visto sin perfil computable recibiendo ajuste neutro), error explícito con entrenamiento vacío y espionaje de apertura en las pruebas (`real_open`) que confirma que `main` nunca abre `test.csv`. Las 31 pruebas sintéticas de `pruebas_loo.py` pasan en Linux (`python3 pruebas_loo.py`, exit 0, «31 pruebas superadas», ejecutadas en este turno, sin ejecutar `test.csv`). **Pendientes y límites:** la ejecución con datos reales registrada antes (métricas de `resultado-flujo-integral-loo.json`) corresponde a la versión anterior al endurecimiento, por lo que **no se afirma que la variante endurecida ya se haya probado con datos reales**; si se adopta, la revalidación se limita a validación. El enfoque temporal de los agregados quedó decidido (22/12, ver entrada «Perfiles: congelado obligatorio y progresivo adicional»): congelados como base obligatoria y la variante estrictamente anterior como recorrido adicional voluntario de perfiles progresivos. Queda pendiente si trasladar la corrección al kit tras la revisión: el kit (`entrenar_movielens.py`) sigue sin modificar y no se modifica en este turno. No se afirma validez integral: los pasos 1–3 y 8 siguen sin ensayar, el test no se abrió ni se volverá a abrir y cualquier revalidación se limita a validación. Sin commit ni push. **Actualización (22/12, noche):** el traslado al kit se completó ese mismo día en `entrenar_movielens.py` (residuos LOO, casos borde, pruebas sintéticas y revalidación en validación con datos reales sin abrir test); ver entrada «Corrección de autoetiqueta trasladada al kit docente».
- [x] **Corrección de autoetiqueta trasladada al kit docente (22/12, noche, sin commit ni push): residuos leave-one-out en `entrenar_movielens.py`, pruebas sintéticas y revalidación en validación; referencias antiguas marcadas como históricas y ZIP exterior sin actualizar.** En `03-machine-learning/99-profesor/kit-movielens-aula/entrenar_movielens.py` (exclusiva propiedad del kit docente, hallazgo confirmado en su línea 107): el residuo de cada valoración de entrenamiento —base del ajuste de usuario— se calcula ahora contra la media de su película y la media global excluyendo la propia fila (leave-one-out por fila, adaptado con cuidado de la variante endurecida `/tmp/opencode/pia-integral-20261222/flujo_integral_loo.py`), mientras que los agregados totales con los que se predice validación se mantienen tal cual (perfiles congelados, decisión del 22/12). Casos borde sin datos inventados: película con una sola observación decae en el prior global LOO; entrenamiento de una sola fila no tiene media global LOO (0/0) y esas filas se contabilizan en `filas_sin_estimacion_loo` sin fabricar residuos ni perfiles; usuario visto en entrenamiento separado de perfiles disponibles (visto sin perfil computable recibe ajuste neutro y cuenta como con_historial); entrenamiento vacío rechazado con error explícito. Documentado en el propio script y en la guía: el LOO **no es cronológico** (cada fila usa el resto del entrenamiento, incluidas filas posteriores) y no sustituye al corte temporal; el ajuste de usuario solo se aplica a filas de validación, nunca a las de train que lo generaron; del test solo se lee la marca temporal para el recuento, nunca sus valoraciones (una fila de test con valor no numérico no provoca error), sin predicciones de test. **Pruebas:** autoprueba del script y nuevas `pruebas_entrenar_movielens.py` (21 comprobaciones sintéticas, exit 0 en Linux, en este turno): LOO verificado número a número contra la variante antigua autoetiquetada (RMSE modelo 18/11, no 20/11), test excluido de las estadísticas (base RMSE 2.0 intacta con una fila de test presente), entrenamiento de una fila, entrenamiento vacío, unidades y espionaje de apertura que confirma que el programa solo abre el ZIP sintético, ningún fichero de test (corrección del 23/12: el espionaje original de `builtins.open` no registraba ninguna apertura porque zipfile abre por `io.open`; ver entrada siguiente). **Revalidación con datos reales, solo train/validación, sin abrir test:** `ml-32m.zip` comprobado por SHA-256 (`e4a686…d6ee`) antes de ejecutar; recuentos idénticos a los acordados (30 293 045 / 913 105 / 794 054); 30 293 045 filas con estimación LOO y 0 sin ella, 193 618 usuarios vistos con perfil; ajuste 159,4 s y validación 37,4 s en el equipo docente Linux. **Nueva referencia `REFERENCIA-MODELO-LINUX.json` (solo train/validación):** RMSE de validación global: base 1,009815 (idéntica a la anterior, no depende del ajuste de usuario) y modelo 0,986253; con historial 0,956562 → 0,877609 (296 549); sin historial 1,034453 (616 556, modelo idéntico a base, perfiles congelados); diagnósticos LOO de entrenamiento: media global LOO 1,058798 y base película LOO 0,958653, coincidentes con los de la variante del flujo integral (1,059 / 0,959), y sin valor de «modelo» por fila en entrenamiento. Efecto de la corrección pequeño, como se anticipó: global 0,986302 → 0,986253 y con historial 0,877777 → 0,877609; las cifras antiguas 0,986 / 0,878 corresponden al flujo no conforme y no valen como evaluación final fiable. **Referencia antigua:** `REFERENCIA-MODELO-LINUX.json` del 21/12 renombrado a `REFERENCIA-MODELO-LINUX-no-conforme.json` sin modificar su contenido, marcado como histórico no conforme también en la entrada del primer modelo y en `GUIA-AULA.md`; la referencia sin ajuste de usuario (`REFERENCIA-LINUX.json`) no está afectada. **ZIP exterior:** en ese turno quedó pendiente de regeneración (copias embebidas antiguas no conformes comprobadas por lectura) y la guía indicaba usar siempre los scripts de la carpeta; se regeneró con los scripts corregidos el 23/12 (ver entrada siguiente). **Límites:** ejecución en el equipo docente Linux, no representa el aula ni Windows (ensayo en un puesto Windows pendiente, recomendable no bloqueante); la revalidación cubre train/validación, no el recorrido completo ni los pasos 1–3 y 8; el test sigue sin ejecutarse ni evaluarse y los resultados de test del ensayo no conforme anterior no se usarán; sin bóveda, commit ni push.
- [x] **Referencias docentes internas revisadas para distribución (22/12, tarde):** en el borrador del enunciado `ProyectoIntegrador_AnalisisValoracionesPeliculas.md` se retiró la única remisión a un recurso local del repositorio docente («Fuente local para revisión docente en PIA: `00-planificación/RA_CE-Programacion_IA.md`, líneas 15–22»). Se conserva el contenido evaluativo acordado: la definición de RA2 y la correspondencia orientativa de evidencias con RA2.c/d/e, cualitativa y separada de los puntos. La trazabilidad docente de esa fuente queda registrada aquí: la correspondencia se contrastó con `00-planificación/RA_CE-Programacion_IA.md`, líneas 15–22. Las cabeceras de estado («Borrador para revisión docente» en las guías de ampliaciones y la nota de previsión docente del enunciado) se mantienen mientras el material siga en borrador y se retirarán o reformularán en la pasada de publicación, junto con la autorización de distribución. Tras la edición, los enlaces relativos de la plantilla verifican y las 13 pruebas sintéticas pasan (`Ran 13 tests ... OK`).
- **Preguntas individuales post-entrega: operativa decidida (24/12).** Un único cuestionario en Moodle con **tres preguntas de Ensayo comunes** para todo el grupo, redactadas a partir de las entregas y con respuesta **individual**; si algún proyecto diverge mucho, se comunica por privado qué pregunta debe sustituir esa persona, sin crear actividades adicionales ni un cuestionario por pareja (el Quiz estándar no reparte preguntas distintas por grupo; verificado en MoodleDocs y en el esquema oficial de `quiz_overrides`). El cuestionario **no suma puntos por CE por defecto**: una respuesta se registra como evidencia solo si demuestra algo pertinente. La decisión del 22/12 se mantiene: **no crea un requisito de defensa oral con formato, duración ni guion fijos, ni convierte la contestación en requisito de entrega, ni cambia la modalidad de entrega acordada** (enlace individual en Moodle, documento individual y rúbrica vigentes); es la forma operativa de la previsión ya registrada de pedir explicación de una decisión o resultado. Aún no se ha creado la actividad en Moodle. **Actualización (25/12):** el cuestionario pasa a **cuatro** preguntas de Ensayo con la incorporación de la pregunta individual sobre el propio uso de IA, sin peso propio (ver entrada «Cuestionario de IA y régimen decididos»).
- **Acreditación individual por CE acordada (24/12), incorporada al enunciado.** Regla de atribución: el repositorio aporta la evidencia del equipo; el documento individual y el cuestionario permiten atribuirla y comprobar qué demuestra cada estudiante. Evidencia individual exigida: **RA2.c** justificar la elección del modelo frente a una alternativa según lo que se predice y la información disponible; **RA2.d** señalar una aportación concreta al código o al cuaderno y cómo se comprobó su funcionamiento (explicar el código del equipo ayuda a contrastar, pero no sustituye la evidencia de implementación); **RA2.e** interpretar un resultado concreto, distinguir qué se decidió en validación y qué se comprobó en la evaluación final, y señalar un límite. Registro en **una fila por estudiante y CE** (evidencia, estado y qué falta), separado de la puntuación de la rúbrica y sin repartir los puntos de la tarea por CE. Sin publicación.
- **Política de entrega, retrasos y no entrega acordada (24/12), incorporada al enunciado.** **Disponibilidad verificable:** a la hora de cierre se registra el estado remoto de cada repositorio —commit en cabeza de la rama elegida y hora de la comprobación—; ese registro, y no la fecha del commit, acredita qué estaba disponible. Se corrige el commit indicado si consta en el registro; si no consta, se corrige lo registrado y se pide explicación. **Reenvíos** permitidos mientras el plazo esté abierto: cuenta la última entrega. **Retraso** de hasta 48 h en la entrega del enlace: −0,5 puntos sobre la nota de la tarea, una sola vez y sin valorar la calidad; más de 48 h, operativa de no entrega. **Sin entrega individual:** la tarea queda sin calificar provisionalmente, contacto por Moodle y plazo de 3 días lectivos para entregar o justificar; si transcurre sin entrega ni respuesta, la tarea se registra como no presentada y sus consecuencias pasan por las medias del período, con el contacto documentado; sin cero automático. **Excepciones** justificadas (caída de plataforma u otros impedimentos acreditados) documentadas, sin penalización automática. Quedan por fijar la fecha y hora límite, la visibilidad y el aviso de rama alternativa. Sin publicación.
- **Ponderación de CE decidida (24/12), incorporada al enunciado:** **todos los CE del RA2 ponderan igual** —media aritmética de los CE acreditados dentro del RA—, sin desglose numérico por CE ni hoja de cálculo. Criterio del profesor: la nota debe poder explicarse con claridad por la rúbrica y la acreditación individual, evitando el efecto «aprobado el examen pero suspenso por un RA» que produce el reparto de pesos por CE. Coherente con la pauta general ya registrada de ponderar RA y promediar los CE dentro de cada RA.
- **Cuestionario de IA y régimen decididos (25/12), incorporados al enunciado.** El cuestionario único posterior a la entrega (24/12) pasa de tres a **cuatro preguntas de Ensayo**: la cuarta, individual, pide describir **un uso concreto de IA en el propio trabajo** —qué aportó, cómo se comprobó y qué se cambió de lo aportado por la IA— o justificar el no uso. **Sin peso propio**: la respuesta cuenta como evidencia solo si demuestra algo pertinente, igual que las otras tres; no contradice el texto acordado de que no se añaden pesos o presunción de uso de IA. Además, el enunciado etiqueta el régimen de IA como **«libre con bitácora»** (uso libre documentado con `docs/uso-ia.md` y declaración individual), cumpliendo la pauta común del 20/12 de fijar el régimen antes de publicar, sin cambiar ninguna regla de fondo ya acordada. Con esto queda cubierto el requisito de la pauta de que toda tarea nueva lleve cuestionario sobre el propio trabajo. Aún no se ha creado la actividad en Moodle. Sin publicación.
- **Otros incumplimientos: regla de cuatro familias decidida (25/12), incorporada al enunciado.** Cubre lo no tratado por los acuerdos previos (test de regresión, clasificación, autoetiqueta, retrasos y no entrega, rama/commit e IA). **(1) Calidad o forma del trabajo** (documentos pobres o ausentes, instrucciones incompletas, análisis parcial): los gradúa la rúbrica con las evidencias fiables, sin penalización aparte. **(2) Ausencias de evidencia individual** (documento individual o trazabilidad de IA no creados): sin deducción; lo no demostrable no acredita y se pide la pieza que falte antes de cerrar la corrección —coherente con la pauta común: material no inspeccionable = pendiente, no sanción—. **(3) Integridad** (copia entre equipos; texto o trabajo presentado como propio sin serlo): lo copiado o no propio no cuenta como evidencia, se pide explicación individual y se aplica una **única deducción con escala paralela a la del test**: hasta 0,5 sobre el bloque afectado si el fallo se explica al pedirlo, hasta 1 si se presenta como propio a sabiendas o se disimula, fijando primero el nivel con las demás evidencias fiables y con mínimo 0. **(4) Instrucciones logísticas** (versionar dataset o salidas, claves o datos sensibles, rama sin avisar): aviso y corrección dentro del plazo, sin deducción; claves retiradas y rotadas inmediatamente. Se preservan los principios acordados: una sola consecuencia por fallo, quien lo intenta puntúa más que quien no, punto completo solo para trabajo completo. Sin publicación.
- **Fechas, visibilidad y parejas decididas (25/12, noche), incorporadas al enunciado.** La evaluación del módulo es el **jueves 4 de febrero de 2027** y las notas deben estar en plataforma 24 horas antes (miércoles 3). **Calendario fijado:** presentación en clase el **lunes 11 de enero** (primer día de clase: el 7 y el 8 son festivos provinciales en Cádiz); tarea visible y **entrega abierta desde la publicación** en Moodle, para lectura anticipada durante las vacaciones sin exigir trabajo; **cierre de la entrega el miércoles 27 de enero de 2027 a las 23:59** (una semana antes de las notas, para una corrección en condiciones); registro del estado remoto al cierre el día 28; retrasos −0,5 hasta el viernes 29 a las 23:59; primera lectura de repos y redacción de las tres preguntas comunes el 28–29; cuestionario individual abierto del 30 al 2 de febrero; corrección y acreditación por CE hasta el 2; notas volcadas el 3. **Parejas:** sorteo aleatorio verificable decidido (25/12) y **ejecutado ese mismo día**: semilla fija **2027**, orden por `sha256("2027:" + nombre)` (determinista e independiente de la versión de Python), censo de **20 personas** —cotejado 20/20 con la lista oficial `99-profesor/evaluaciones/2026-2027/Primera/Alumnos-PIA_2026_27.csv` (Séneca; antes confirmado contra la unión de las 44 hojas de calificación de Moodle del 23/11; la hoja `Resumen_CE` del seguimiento usa seudónimos con iniciales y no vale como censo)—. Resultado: **10 parejas, sin trío**. Script (`sorteo_parejas.py`, con el censo embebido para que el alumnado lo reejecute y compruebe), parejas (`PAREJAS-SORTEO.md`) y revisión del censo (`REVISION-CENSO.md`) en `03-machine-learning/99-profesor/sorteo-parejas-capstone/`, **fuera de Git por contener nombres**. **Parejas revisadas y aprobadas por el profesor (25/12, «las veo, bien»)**; se anunciarán en Moodle junto a la tarea al publicarse. **Política de cambios (25/12, incorporada al enunciado):** el sorteo es definitivo; cambio solo con **causa razonada** presentada como muy tarde el **miércoles 13 de enero** y decisión final del profesor, normalmente como intercambio entre dos parejas; los ajustes admitidos se publican junto a las parejas. **Ruptura durante el proyecto:** obligación de avisar cuanto antes y solución caso a caso con el profesor; la calificación individual (entrega propia, documento individual y cuestionario) permite notas distintas dentro de la pareja sin disolverla. **Rama alternativa:** el equipo la indica en el `README.md` (y puede añadirla en el texto de su entrega). La publicación en Moodle sigue supeditada a la autorización.
- **Verificación ejecutable de la plantilla, condiciones menores y repositorio plantilla (25/12, noche).** **(1) Verificación:** las 13 pruebas sintéticas de la plantilla pasan; los enlaces relativos de los seis ficheros verifican (0 rotos); la ruta del `README.md` reproducida con el conjunto real —`ml-32m.zip` extraído del ZIP del kit docente (SHA-256 exterior y del dataset verificados antes), `mkdir data` previo como documenta el propio README, `prepare` en 66 s con marcador `.complete`, `paths` sin abrir test y recuentos idénticos a los acordados (30 293 045 / 913 105 / 794 054)—; datos de verificación temporales en `/tmp/opencode/plantilla-verify-20261225/`. El README de la plantilla pasó de una sección «Condiciones pendientes» desfasada a «Estado de las condiciones» al día, y `docs/protocolo.md` ya no cita fechas pendientes. **(2) Decisiones menores aprobadas (25/12, noche), incorporadas al enunciado:** el documento individual incorpora las preguntas orientadoras «Si tuvieras más tiempo, ¿qué comprobarías o reforzarías de tu trabajo, y por qué?» y «¿Qué harías distinto si empezaras de nuevo?»; **sin copia adicional del documento individual en Moodle** (vive solo en el repositorio; la entrega es enlace + commit); la acreditación individual por CE se registra en la **hoja `Registro_CE` del `SEGUIMIENTO_CURSO_PIA.xlsx`** (privada), una fila por estudiante y CE. **(3) Repositorio plantilla creado:** `IES-Rafael-Alberti/plantilla-capstone-peliculas`, **interno**, marcado como plantilla, con el contenido actual en borrador (creado por API tras un fallo de `gh repo create` con owner; push y contenido verificados); **no publicado ni visible al alumnado**; visibilidad definitiva —público frente a interno, o ZIP por Moodle— a decidir en la pasada de publicación según cómo el alumnado deba crear su repositorio desde la plantilla. Quedan como pendientes reales: **revisión por un compañero** (dosier preparado en `03-machine-learning/99-profesor/REVISION-COMPANERO-CAPSTONE-PELICULAS.md`; el profesor se lo enviará por si le echa un vistazo en vacaciones; si no puede, visto bueno solo con lo verificado por el profesor) y **crear la tarea en Moodle** con el anuncio de las parejas y el script del sorteo al autorizar la publicación en Moodle.
- **Pasada de publicación ejecutada y repositorio plantilla definitivo (25/12, noche).** Retiradas las cabeceras y marcas de borrador de los seis ficheros de la plantilla: la nota docente de cabecera del enunciado se sustituye por las **fechas del proyecto** para el alumnado (presentación 11/01, cierre 27/01 23:59, evaluación 4/02 con notas 24 h antes, sorteo verificable); la «Previsión docente» y la sección «Condiciones pendientes antes de publicar» se eliminan; las procedencias de decisión (fechas 22–25/12, «acordado», «aprobado») desaparecen del texto para el alumnado; se corrige la frase obsoleta «todavía no existe una regla operativa completa» y la de «otros incumplimientos queda pendiente» (ahora remite a «Entrega principal»); y se **añade la instrucción de crear el repositorio del equipo desde el repo plantilla** («Use this template»), que faltaba. El README pasa a «Condiciones de evaluación (resumen)» sin procedencias; protocolo, recorrido y ampliaciones pierden sus cabeceras de borrador. Verificación tras la limpieza: 13 pruebas OK y 0 enlaces rotos. **El repositorio plantilla queda definitivo:** `IES-Rafael-Alberti/plantilla-capstone-peliculas`, interno (el alumnado es miembro de la organización, con repos propios en ella), marcado como plantilla, 3 commits, descripción actualizada y contenido limpio empujado (`a7a4fad`). Solo se modificará si la revisión del compañero aporta algo.
- **Revisión de texto completa del material definitivo y corrección de cuatro defectos (25/12, noche).** Lectura íntegra del enunciado y de los cuatro docs buscando fallos de coherencia, cifras, referencias cruzadas y ortografía: todo coincide (8+1+1, 2+3+3, 0,75, −0,5, tres días lectivos, 48 horas y fechas idénticas en enunciado, README y protocolo; sin faltas de ortografía). Corregidos con aprobación docente: **(1)** párrafo de narración docente residual en la rúbrica («se han confirmado… Esta aprobación…»), reescrito en neutro con el sentido de los niveles 50 % y 25 %; **(2)** nombre del fichero interno del profesor (`SEGUIMIENTO_CURSO_PIA.xlsx`) citado en el texto del alumnado, sustituido por «el registro privado de seguimiento del módulo»; **(3)** gramática «Si se hace el test opcional de clasificación…»; **(4)** «incluir claves o datos sensibles» mal situado en «No se exige» (es prohibición, no exención; la lista queda solo con los prompts). Además, con aprobación docente, el bloque de «Entrega principal» se dividió en cuatro párrafos legibles **sin cambiar el contenido**. Verificación tras corregir: 13 pruebas OK, 0 enlaces rotos, sin restos docentes. Empujado al repositorio plantilla (`a511f97`) y anotado en el dosier del compañero. El registro por CE sigue existiendo en la hoja `Registro_CE`; solo desapareció su nombre de fichero del texto del alumnado.
- **Consolidación del material de diciembre de UD3 y publicación al alumnado (25/12, noche, a petición docente de confirmar y subir lo pendiente ajeno al capstone).** Se versionaron en el repo docente (`teacher`) la teoría `05j`/`05k`/`05l` de `01-teoria/` (novedades de silueta, ARI y anexo de PCA), los cuadernos `17-clustering-comparativa.ipynb` (+7 celdas de silueta) y `18-pca-wine.ipynb` (+8 de reconstrucción con *k* componentes), el guion `19-GUION_PCA.md` (checklist verbal), el **Lab1 completo** de `03-practicas/laboratorios/Lab1/` (guías, cuaderno EDA guiado, proyecto `mi_dataset_peliculas` con tests; sin `__pycache__`, sin `.env` —ambos ignorados— y sin `caso_practico/`, plantilla PyCharm), la `05-recursos/guia_instalacion_cuda.md` (17/12), el aviso `00-recursos-comunes/DescuentosCertficadosAWS.txt` (instrucciones genéricas, **sin códigos ni credenciales, comprobado**) y `graphify-out/` al día. **Publicación al alumnado aprobada por el profesor, solo `05k`, `05l`, `17` y `18`**: empujada al repo público como `94275ca8` sobre `2f3751c0` (mismos blobs previos en `main` y `teacher` verificados antes; `mkdocs build --strict` sin errores). `05j`, el guion 19, el Lab1 y la guía CUDA quedan solo en el docente. **Excluidos y sin versionar** (decisión docente «solo lo sustancial»): `05-recursos/datos/` + `logs.log` + `best_pipeline.pkl` + PNG (16 M, material heredado de jun-2026 con permisos privados), `salidas-vuelos-meteo/` (2,3 M de datos), `.playwright-mcp/`, `.vscode/` y los cuadernos reejecutados sin cambios de código (04, 08–14 y `13_houseprices`, solo kernelspec/salidas). El Lab1 no está publicado al alumnado ni montado en Moodle; las anotaciones del móvil sobre lab2/lab3 (ampliaciones de clustering/PCA y su FAQ) siguen pendientes de tratar.
- **Calificador de Moodle del curso 930 montado y verificado (25/12, noche).** Con el acceso docente recuperado (login CAS operativo; la incidencia TDE ya no bloquea), se capturó el árbol real (42 filas, todo plano, sin categorías; `99-profesor/moodle-operaciones/capturas/arbol-930-20261225.json`) y se aplicó la estructura con `configurar_calificador_930.py` —adaptación por importación de la herramienta verificada de DWES, sin copiarla—, verificando cada paso y guardando el árbol posterior como evidencia. **Decisiones docente (25/12):** escala **/10** (corregido el «sobre 100» del documento de configuración); **solo UD1–UD3**; **capstone de películas como ítem de UD3** (peso 40 dentro del bloque de tareas al crearse su tarea de Moodle; no se precrea el ítem); **peso 0** para seguimiento, recuperación y ampliación; pesos relativos UD1/UD2/UD3 = **100/150/150** (espejo de la proporción RA1:RA2 de Seneca, 25/37,5/37,5 %); Titanic I y II dentro del bloque de tareas de UD2; el cuestionario «numpy base + avanzado» pasa a los cuestionarios de UD1 («como todo NumPy»), por lo que UD2 queda solo con tareas al 100 %; los tres cuestionarios originales de UD1 iguales. **Estructura aplicada:** UD1 — prácticas 60 % (4 bloques de ejercicios a 15 %) + comparativa 20 % + cuestionarios 20 % (4 × 5 %) y diagnóstico a 0; UD2 — tareas 100 % (tareas 01–10 + Titanic I/II, 12 ítems a 25 % relativos) y los cuatro «Hazlo tú» a 0; UD3 — tareas 75 % (6 tareas a 10 % relativo) + cuestionarios 25 % (5 activos a 20 % relativo; UD3-03 oculto a 0). A peso 0 en la raíz: diagnóstico, 4 «Hazlo tú», UD3-03, Lab2 y Lab3 (recuperación) y «Selección vs PCA» (ampliación). Sin cambios en notas ni actividades; total del curso **informativo** (media ponderada; la nota oficial es la única de Séneca, media de todo — filosofía docente registrada: RA/CE para justificar y estructurar, no para calcular). **Pendientes:** idnumbers de los ítems (solo las categorías los llevan; asignar al tocar cada actividad); el cuestionario 05, sin publicar, se añadirá a `ud3-cuestionarios` cuando exista; el ítem del capstone se moverá a `ud3-tareas` con peso 40 al montarse la tarea de Moodle; calificadores de SBD y PIM_DW pendientes (tareas de bóveda).
- **Lab2 y Lab3 reorientados como actividad opcional de recuperación o mejora con ampliaciones, y FAQ de clustering/PCA (25/12, noche).** Decisión docente al retomar las ideas aplazadas el 21–22/12 («quedan para otro momento, sin decisiones»): los labs de creación de datasets quedan **subsumidos por el capstone** (la práctica de creación ya está cubierta por Lab1 y el cuaderno de vuelos/meteorología) y pasan a ser **actividad opcional para recuperar o mejorar**, con **acreditación CE fija**: quien entregue la actividad completa con la ampliación acredita los CE de RA2 que le falten (evidencia en la rúbrica de datasets y en la propia ampliación), **sin puntos extra sobre otras tareas**; para recuperar se hace individualmente. **Ampliaciones añadidas:** Lab2 (meteo) — apartado opcional «tipificar los días con clustering»: escalar variables, K-means eligiendo `k` por silueta (05k/17), interpretar los grupos por las medias y opción de usar el clúster como característica ajustada solo con entrenamiento; Lab3 (dataset propio) — apartado opcional «selección de variables o PCA»: selección si hay variable objetivo (05j, ampliación «Selección frente a PCA») o PCA descriptivo con criterio de varianza acumulada y lectura de cargas (05l/18). **Entornos propios:** Lab3 pasa de instrucciones exclusivas de Pixi a venv/conda/uv (como Lab1 el 23/11); Lab2 no tenía sección de entorno y se le añade una; la rúbrica de datasets pasa a «entorno declarado (Pixi, venv, conda o uv)» en el criterio 5 y en las recomendaciones. Plantillas de entrega con nota de realización individual en recuperación y apartados de ampliación (Lab2 §11, Lab3 §14). **FAQ docente nueva:** `99-profesor/FAQ_CLUSTERING_PCA.md` (silueta frente a ARI, sesgo globular, escalado previo, ruido, elección de `k`, PCA centra pero no escala, cuántas componentes, cargas, PCA dentro del pipeline, reconstrucción, clúster como característica y `predict` en DBSCAN/HDBSCAN), con las cifras de 17/18/05k/05l. **Pendiente:** **publicar los labs actualizados al alumnado** —decisión docente 25/12: cuando se republiquen será presentándolos como lo que son, **recuperación o subida de nota**, y se harán visibles **cuando sea el momento adecuado** (hoy ocultos en Moodle, recursos 498927 y 498929; regenerar los ZIP de Moodle al publicar)—; el `mi_dataset_custom.zip` antiguo de Lab3 queda como histórico local.
- [x] **Regeneración del ZIP exterior del kit con los scripts corregidos (23/12, sin commit ni push, sin abrir el dataset de test y sin reentrenar):** tras la revisión independiente, en `03-machine-learning/99-profesor/kit-movielens-aula/` se corrigió `pruebas_entrenar_movielens.py` (exclusiva propiedad del kit docente): el espionaje de apertura registraba vacuo porque interceptaba solo `builtins.open` mientras zipfile abre el fichero por `io.open`; ahora intercepta `io.open` y `builtins.open`, exige que se haya registrado alguna apertura y que toda ruta abierta sea el propio ZIP sintético (los descriptores internos de subprocess se contabilizan aparte), añade dos casos nuevos (etiqueta de test no numérica ignorada sin error y usuario con varias filas de entrenamiento y validación, con RMSE/MAE exactos del perfil agregado) y cada caso limpia su carpeta temporal (la versión anterior filtraba `mkdtemp`; eliminados también los tres restos de `fixture.zip` del 22/12 en `/tmp`). 36 pruebas superadas (exit 0, Linux), autoprueba incluida. **Guía (`GUIA-AULA.md`):** la referencia del ensayo decía 148 s sin cuadrar con `REFERENCIA-LINUX.json` (108,2 s); corregida a 108 s; la nota del 22/12 que decía que el ZIP aún llevaba copias antiguas se sustituye por la nota de regeneración del 23/12 y se añade la referencia de tiempos del modelo corregido (ajuste 159 s, validación 37 s, de `REFERENCIA-MODELO-LINUX.json`); el registro histórico de la referencia no conforme se mantiene. **ZIP exterior regenerado con cuidado, sin descargar ni tocar el dataset:** reconstrucción entrada a entrada desde el ZIP anterior copiando metadatos (fecha, compresión, atributos), reemplazando solo `Prueba MovieLens/entrenar_movielens.py`, `GUIA-AULA.md` y `REGISTRO-AULA.md` por las versiones corregidas de la carpeta y preservando byte a byte `ml-32m.zip` (SHA-256 interno `e4a686…d6ee`, el del dataset oficial GroupLens), `LEEME-GROUPLENS.txt`, `LISTA-PROVISIONAL-CAPSTONE.md` y `ensayo_movielens.py`. **Verificación:** `testzip` íntegro; hash SHA-256 de cada entrada preservada idéntico al del ZIP anterior; hash de cada reemplazo idéntico al fichero local correspondiente; scripts extraídos del paquete pasan autoprueba y las 36 pruebas sintéticas; comprobante `capstone-movielens-aula.zip.sha256` actualizado y verificado con `sha256sum -c`. Nuevo SHA-256 `2d242c71ba461e21f2b4717ca181062fdbed2c2f44efde3f0baf370aca11a4d2` (el anterior era `ac1cf338…80efb`); tamaño 238 990 482 bytes (antes 238 983 225). **Sin cambios** en `ensayo_movielens.py`, referencias JSON, registro de aula (ya al día del 22/12) ni lista provisional; no se añadieron ficheros nuevos al paquete (`pruebas_entrenar_movielens.py` sigue fuera del ZIP, en la carpeta); sin bóveda, commit ni push, y la edición en aula sigue pendiente del ensayo en un puesto Windows (recomendable, no bloqueante).
- [~] **Propuesta privada de evaluación del capstone (22–23/12), parcialmente aprobada:** el profesor aprobó los §§ 2.1–2.2 (23/12) y 2.3 (24/12) de `03-machine-learning/99-profesor/PROPUESTA-EVALUACION-CAPSTONE-PELICULAS.md`. La nota de la tarea suma los cinco criterios con máximos **2 + 3 + 3 + 1 + 1**, conservando decimales; las ampliaciones no realizadas aportan 0. Por uso indebido del test de regresión se fija primero el nivel de evaluación y reflexión con las demás evidencias, sin validar ese resultado ni bajar el nivel por el mismo fallo; después se aplica una sola deducción de hasta 0,5 si se detecta y explica, o hasta 1 si no se detecta o se presenta como válido, con mínimo 0 en el bloque. El enunciado y el README de la plantilla recogen el acuerdo, sin modificar los descriptores. **Clasificación (§ 2.3): resuelta el 24/12** como se detalla en el hallazgo correspondiente; la autoetiqueta quedó resuelta (§ 3) y el siguiente punto es la operativa de preguntas individuales post-entrega. Siguen sin aprobarse las demás propuestas: trazabilidad individual, tratamiento del cero o no entrega y coherencia de CE; las preguntas posteriores ya están decididas, pero no su canal, momento ni valor probatorio. La regla completa y la publicación siguen pendientes.
- [x] **Verificación de transporte al Evo500 (23/12, equipo `numenor`, disco montado en `/media/jmsa/Evo500`; sin commit, push ni `fetch`):** cotejos ejecutados y resultados, todos sobre la copia del módulo en disco: (1) **ZIP del kit:** `03-machine-learning/99-profesor/kit-movielens-aula/capstone-movielens-aula.zip` en disco con SHA-256 idéntico al original y al vigente `2d242c71ba461e21f2b4717ca181062fdbed2c2f44efde3f0baf370aca11a4d2` y tamaño 238 990 482 bytes; `sha256sum -c capstone-movielens-aula.zip.sha256` correcto en disco («La suma coincide»); (2) **documentos del relevo:** `RELEVO-CAPSTONE-PELICULAS.md` (`5ff02c04…40cd`) y `PROPUESTA-EVALUACION-CAPSTONE-PELICULAS.md` (`be5bc936…0da9`) idénticos por SHA-256 entre `numenor` y el disco; trazabilidad: el documento de relevo figura rastreado en Git docente pese a su cabecera «no viaja por Git» (verificado con `git ls-files`), por lo que su presencia en disco puede provenir de Unison o del repositorio; por SHA-256 el contenido está verificado en ambos lados; (3) **kit:** `diff -rq` entre la carpeta local y la del disco, excluido el ZIP y su comprobante: sin diferencias (scripts, guías, `REFERENCIA-*.json` y `REGISTRO-AULA.md` idénticos); (4) **repositorio del disco:** rama `teacher`, HEAD `afeb4a47`, `e74c5da5` presente, y el mismo estado de trabajo sin consolidar que en `numenor`; (5) **hoja:** `ESTADO_ACTUAL_Y_PENDIENTES.md` idéntico por SHA-256 (`cefc357e…8e4c`) en ambos lados antes de esta edición; la edición de este turno no está en el disco hasta el próximo Unison manual; (6) **pruebas:** `pruebas_entrenar_movielens.py` re-ejecutadas en `numenor` el 23/12: «36 pruebas superadas», exit 0. **Bóveda comprobada el 23/12 desde `numenor`:** sin ficheros `*.sync-conflict-*` en `Modulos/00-dia-a-dia/`; Syncthing activo con la carpeta `dia-a-dia` en estado `idle`, `needFiles 0`, `needBytes 0`, `errors 0` y completitud 100 % en `Casa` (Y3GOUKI…) y `Móvil` (UKQCAR6…), ambos conectados en el momento de la comprobación, tras la confirmación previa del profesor de que Unison y bóveda están sincronizados. **No verificado y sin afirmar:** sincronización con cualquier equipo destino distinto del disco y de esta máquina; estado real del remoto docente tras `afeb4a47` (sin `fetch`); ensayo en un puesto Windows. **Bóveda no editada:** `numenor` no es el equipo maestro (protocolo: solo `manwe` edita `TAREAS.md`, `HOY.md` y `POR-DONDE-VAMOS.md`); anotación registrada en `ENTRADA-PORTATIL.md` y bloque de integración entregado para `manwe` (incluye la entrada del 22/12 10:20, que no consta en `ENTRADAS-INTEGRADAS.md`).
- [x] **Relevo docente del capstone para cambio de ordenador (23/12):** creado `03-machine-learning/99-profesor/RELEVO-CAPSTONE-PELICULAS.md`, documento docente privado (ignorado por Git, igual que la propuesta: no viaja por Git ni a ningún remoto), que recopila sin aprobar nada: estado de transporte sin afirmar sincronización, commit ni push (último commit local de `teacher` `55e242aa` con los cambios del 21–23/12 sin consolidar, incluido el renombrado del enunciado; sin `fetch` en el turno, estado de remotos sin afirmar); rama `teacher` y remoto docente frente a `origin` público (jamás publicar `99-profesor`, hoja, propuesta, kit); copia en disco **obsoleta al último control** (incidencia abierta del 25/11 en `../00-dia-a-dia/PROTOCOLO-SINCRONIZACION.md`, sin conciliar después: no usar el disco como transporte sin protocolo Unison manual); restricciones Syncthing de la bóveda (sin escribir en ella sin confirmar el intercambio, sigue sin registrar los acuerdos del 21–23/12); cronología de las decisiones finales contrastada (perfiles congelados obligatorios, progresivo adicional voluntario solo tras el congelado y sin puntos anunciados; reparto 8+1+1 con 2+3+3; preguntas individuales después de la entrega con canal y valor probatorio pendientes; fecha pospuesta a después de vacaciones; nombre del enunciado `ProyectoIntegrador_AnalisisValoracionesPeliculas.md`; rutas aprobadas); trabajos y evidencia; riesgo de autoetiqueta corregido en el kit con residuos LOO y 36 pruebas re-ejecutadas el 23/12 (exit 0); ZIP del kit vigente verificado por `sha256sum` y tamaño: `2d242c71ba461e21f2b4717ca181062fdbed2c2f44efde3f0baf370aca11a4d2`, 238 990 482 bytes, con advertencia expresa de no confundirlo con el ZIP obsoleto del 22/12 (`ac1cf338…80efb`, 238 983 225 bytes) ni con el `ml-32m.zip` oficial GroupLens (`e4a68655…d6ee`, 238 950 008 bytes, intacto dentro del paquete); test reservado ya abierto una sola vez en el ensayo no conforme y **no reutilizar para seleccionar ni ajustar**; datos reales temporales de `/tmp/opencode/` no garantizados, con obligación de verificar en el equipo destino; propuesta de evaluación privada no aprobada; y checklist mínima de verificación al llegar. Próximo paso concreto registrado: decidir la evaluación, sin imponer decisiones. Sin commit ni push; la edición de la bóveda y el transporte quedan supeditados a las verificaciones del documento.
- [x] **Verificación técnica de la plantilla (22/12, tarde):** las 13 pruebas sintéticas de `tests/` pasan en Linux (`Ran 13 tests ... OK`); los enlaces Markdown relativos de los seis archivos de la plantilla verifican sin enlaces rotos; la referencia del enunciado a `00-planificación/RA_CE-Programacion_IA.md`, líneas 15–22, corresponde a RA2 y sus CE c/d/e; las instrucciones del `README.md` (marcador `.complete`, comprobación de `train.csv`/`val.csv` en `paths`, aviso y apertura de test solo con `--final`, conservación del directorio parcial en error) coinciden con `src/movielens_split.py`. Sin commit ni push; los cambios del turno quedan pendientes de consolidación en casa.
- **Pendientes reales tras el saneamiento (22/12, tarde):** autorización de publicación y revisión docente completa (incluido el paso por un compañero), comprobación de los entregables con instrucciones ejecutables reales y evidencias archivables, preguntas adicionales del documento individual y eventual entrega adicional en Moodle, viabilidad técnica parcial —solo la mecánica de los pasos 4–7 se ensayó en Linux con datos reales; el ensayo no acredita conformidad metodológica por la autoetiqueta detectada en la fase B del flujo (`/tmp/opencode/pia-integral-20261222/flujo_integral.py`) y en el ajuste del kit (`entrenar_movielens.py`), y el test se abrió una vez en ese ensayo no conforme sin repetirse (22/12, tarde); la corrección LOO del ajuste de usuario quedó trasladada al kit (`entrenar_movielens.py`) y revalidada en validación el 22/12, noche (ver entrada «Corrección de autoetiqueta trasladada al kit docente»); el enfoque temporal de los agregados quedó decidido el 22/12, ver entrada «Perfiles: congelado obligatorio y progresivo adicional»: congelados como base obligatoria y la variante estrictamente anterior como recorrido adicional voluntario—, el recorrido completo (pasos 1–3 y 8), el ensayo en un puesto Windows (recomendable, no bloqueante) y la representatividad del aula—, creación y configuración del repositorio plantilla en GitHub (el cuestionario asociado y su peso quedaron decididos el 25/12). Las rutas, los contenidos de los tres documentos del análisis, el reparto `notebooks/`/`src/`, la modalidad de entrega y los descriptores de la rúbrica están acordados; no deben volver a listarse como pendientes. **Actualización (23/12):** bóveda sin editar desde `numenor`, que no es el equipo maestro; el intercambio de Syncthing quedó confirmado por el profesor y comprobado sin conflictos con ambos dispositivos al 100 % y 0 pendientes (ver entrada «Verificación de transporte al Evo500»). Su línea de estado de PIA sigue pendiente de integración en `manwe`: `TAREAS.md` y `POR-DONDE-VAMOS.md` reflejan el relevo de las 01:20 del 22/12, no el del 22/12 10:20 ni los trabajos del 23/12 (enunciado borrador con descriptores aprobados, kit corregido LOO con 36 pruebas, ZIP vigente verificado en disco y relevo docente consolidado en `e74c5da5`/`afeb4a47`).

## Hallazgos a revisar — revisión del capstone (22/12)

**Advertencia de estado:** lo que sigue son **hallazgos a revisar, no hechos decididos ni contradicciones concluyentes**. Cada punto se contrastó antes de registrarlo con los textos actuales (enunciado borrador, protocolo, recorrido, guías de ampliación y entradas de esta hoja). Quedan pendientes de decisión docente: corregir texto, concretar regla o mantener como está. Ninguno altera los descriptores aprobados ni las reglas de evaluación ya acordadas; los acuerdos vigentes se conservan tal cual.

- **Diferencias de nota entre integrantes: falta mecanismo transparente.** El enunciado declara que personas de un mismo equipo pueden recibir notas diferentes y prevé revisión de evidencias por persona para cada CE sin presumir la aportación individual del producto compartido, pero no define cómo se individualiza la nota ni qué evidencias la determinan: el procedimiento de revisión individual por CE está pendiente. Revisar si hace falta una regla verificable y comunicable antes de publicar, o si basta con lo ya previsto (documento individual, trazabilidad y reflexión personal más revisión por CE).
- [x] **Doble descuento por uso indebido del test de regresión: resuelto (23/12).** Sin cambiar los descriptores aprobados, se fija el nivel con las demás evidencias y después se aplica una sola deducción, de hasta 0,5 o 1 según lo acordado, con mínimo de 0 en el bloque. Registrado en la etapa 7 del borrador; no se extiende al test de clasificación.
- **No verificabilidad física (Windows).** La viabilidad solo está probada físicamente en Linux; en Windows solo consta la comunicación del profesor del 21/12 de que funcionó en un puesto, sin JSON, tiempos ni memoria.
- [x] **Test de clasificación: resuelto (24/12).** Opcional para entregar la ampliación; solo se opta a 1/1 con nivel avanzado y evaluación válida en test. Sin test o con test inválido, máximo 0,75; se aplica la rúbrica a evidencias fiables y se reconoce la explicación del fallo como comprensión, sin validar métricas contaminadas, sin deducción adicional ni afectar regresión. Incorporado al enunciado y a `docs/ampliacion-clasificacion.md`; la operativa de autoetiqueta se resolvió después y el siguiente punto son las preguntas individuales post-entrega. Sin publicación ni apertura de test.
- [x] **Operativa de autoetiqueta resuelta (24/12):** valorar la detección y explicación dentro del criterio de problema, datos y preparación mediante sus descriptores y las demás evidencias, sin puntos fijos, aunque no se resuelva. Las métricas y comparaciones contaminadas no son evidencias válidas; se valoran las evidencias fiables y no se aplica deducción adicional por el mismo fallo. Incorporado al enunciado y a la propuesta privada, sin cambiar descriptores, clasificación ni test. Siguiente punto: concretar canal, momento y valor probatorio de las preguntas individuales post-entrega, ya decididas. Sin publicación ni apertura de test.
- **Perfiles progresivos llamados «ampliación» sin rúbrica ni puntos.** El acuerdo del 21/12 describe la actualización progresiva de perfiles como «ampliación opcional y escenario separado», pero el reparto acordado 8 + 1 + 1 solo puntúa clasificación y agrupamiento: la de perfiles progresivos no tiene rúbrica ni puntos, y el enunciado no la recoge como ampliación evaluable. Revisar si se mantiene como escenario opcional no puntuable —evitando la confusión con las dos ampliaciones puntuadas— o se define su tratamiento en la nota. **Actualización (22/12, decisión del profesor):** decisión final: perfiles congelados obligatorios como base común y perfiles progresivos como recorrido adicional voluntario, solo después de completar el congelado y con documentación expresa; sin puntos anunciados ni cambios en los criterios del trabajo obligatorio, y con la evaluación concreta pendiente de decisión. La consideración docente sobre un eventual reconocimiento discrecional a quien realice ambos no es decisión ni promesa y solo consta en esta hoja.
- **Ambigüedad de agregados de entrenamiento y temporalidad.** El enunciado pide ajustar «estadísticas, agregados y modelos» solo con entrenamiento y congelar perfiles, y exige justificar la disponibilidad temporal de cada variable; pero no precisa si los agregados de entrenamiento (p. ej., la media por película del paso 4) se calculan con todo el conjunto de entrenamiento —incluidas valoraciones posteriores a la que se predice dentro del propio entrenamiento— o solo con lo estrictamente anterior a cada predicción. La exigencia de autoetiqueta cubre la contribución de la fila propia, no esta diferencia. Revisar y fijar la regla o declarar expresamente la decisión acordada de congelar estadísticas de entrenamiento. **Actualización (22/12, decisión del profesor):** se declara expresamente la decisión en el enunciado y el protocolo: en el escenario obligatorio los perfiles y estadísticas se calculan con todo el conjunto de entrenamiento y quedan congelados, y esos agregados totales no equivalen a una simulación histórica fila a fila; la variante estrictamente anterior a cada predicción queda como recorrido adicional voluntario de perfiles progresivos, después de completar el congelado y con documentación expresa.
- **Viabilidad 32M y Windows sin prueba física completa.** La decisión docente del 21/12 da por válida la viabilidad del 32M sin nueva prueba en Windows; los ensayos registrados (partición 48,71 s; recorridos de ~146–148 s y ~67–80 MB RSS) son de Linux, no miden modelos más exigentes ni representan el aula. Revisar antes de publicar: ensayo en un puesto Windows y una estimación de coste del trabajo completo (recomendable, no bloqueante, según lo ya registrado).
- **Alcance de metadatos en clustering y definición de «sin historial».** La ampliación de agrupamiento dice «características construidas solo con valoraciones de entrenamiento», mientras el protocolo permite metadatos con disponibilidad temporal justificada: no está claro si `movies.csv` (géneros, año) puede entrar en el clustering. Además, «usuario (o película) sin historial de entrenamiento» se usa de forma consistente en enunciado, protocolo y recorrido, pero no se define explícitamente en ningún texto (¿ausencia total de valoraciones en el conjunto de entrenamiento a la fecha del corte?). Revisar ambos términos y, si procede, precisarlos.

**Pendientes operativos añadidos (no son hallazgos):**

- [ ] **Limpiar cachés antes de empaquetar o crear el repositorio plantilla:** `plantilla-capstone` contiene en disco `src/__pycache__/` y `tests/__pycache__/` (excluidos por `.gitignore`, pero presentes localmente). Borrarlos antes de empaquetar el ZIP para el aula o de crear el repositorio plantilla en GitHub, y comprobar que el paquete no arrastra datos, salidas ni cachés.
- [x] **Revisar las referencias internas docentes antes de distribuir:** resuelto el caso principal el 22/12, tarde: la remisión a `00-planificación/RA_CE-Programacion_IA.md` del borrador del enunciado se retiró (trazabilidad registrada en la entrada «Referencias docentes internas revisadas»), conservando el contenido evaluativo. Queda para la pasada de publicación retirar o reformular las cabeceras de estado («Borrador para revisión docente», nota de previsión docente), junto con la autorización de distribución.

## Taller transversal de IA — 18/12/2026

- [x] **PIA · preparación y ensayo técnico (21/12/2026):** [guion docente de 90 min](03-machine-learning/99-profesor/20-GUION_PILOTO_IA_TICKETS.md) y [material de tickets](03-machine-learning/03-practicas/taller-ia-tickets/ACTIVIDAD.md), con CSV sintético reproducible, cuaderno base, bitácora y preguntas individuales escritas. Vuelo es solo recordatorio. Ensayado en `ud3` desde carpeta plana: 768 filas, 72 h de maduración, F1 0,504 sin fuga y 0,848 al añadir la valoración posterior al cierre en una copia de prueba. Sin fecha de aula, publicación al alumnado ni calificación.
- **Cierre individual ampliado (21/12):** pregunta explícita sobre por qué rechazar el modelo con F1 0,848 al abrir los tickets y dónde se comprobó la disponibilidad de la valoración; incorporada a la ficha y al guion.
- [ ] **PIA · siguiente paso:** revisión docente y decisión de fecha y canal de distribución. El material preparado no cambia el avance confirmado de PCA, clustering y Digits.
- [ ] **Adaptaciones acordadas (18/12/2026, profesor):** concretar ejercicio y comprobación en SBD (repetición de un delta) y DWES (contrato del alta del catálogo PHP), según el [relevo del 19/12](03-machine-learning/99-profesor/relevo-talleres-ia-2026-12-19.md). Ciclo común: decisión inicial sin IA → delegación acotada → verificación reproducible → transferencia individual sin IA.

## Seguimiento inmediato SBD → PIA — 01/12/2026

- **Relevo PIA, 16/12:** teoría de PCA y clustering vista; modificaciones de los cuadernos 17 y 18 encargadas, finalización por comprobar. Digits: siete entregas comunicadas por el profesor y cuestionario 09 abierto según su confirmación. Ampliación opcional Wine publicada en GitHub del alumnado (`2f3751c0`); capstone de Películas revisado en el repositorio docente (`5d2d28b1`), no abierto en Moodle. Al retomar, revisar las modificaciones y el avance en Digits; para el capstone, revisar plantillas y cerrar evaluación y entrega antes de publicarlo.

- **PCA y clustering — avance confirmado el 16/12:** se vio la teoría y se encargaron las modificaciones previstas en los cuadernos 17 y 18. Pendiente comprobar el avance del alumnado, sin dar las modificaciones por completadas.
- **Digits — avance comunicado el 16/12:** se planteó la tarea «Agrupar miniaturas para preparar una revisión visual», basada en `load_digits()` y documentada en `03-machine-learning/03-practicas/clustering-digits/`. No constan ejecución, entregas ni un nuevo cotejo de visibilidad en Moodle.
- **Cuestionario 09 «Clustering con Digits» (16/12):** el profesor confirma que lo abrió en Moodle (`517829`). Las preguntas se refieren al trabajo de la tarea de Digits. Esta confirmación sustituye el estado histórico de «oculto» del 9/12 para el cuestionario; no acredita intentos, entregas ni cambios de visibilidad en otros recursos.
- **Ampliación opcional (16/12):** el profesor comunica siete entregas de Digits. Para quienes han terminado, publicada «Selección frente a PCA» en GitHub del alumnado (`2f3751c0`), individual, 25–30 minutos y sin nota ni envío a Moodle. Se ejecutaron en `ud2` el cuaderno 18 y las tres variantes de referencia de la ampliación; queda que el alumnado haga la comparación.
- **Convención de tareas nuevas (profesor, 16/12):** `nombre_tarea.md` para el enunciado (no `README.md`), `entregable_nombre_tarea.md` para los entregables y `rubrica_nombre_tarea.md` para la rúbrica y los RA/CE. Primera aplicación en `03-machine-learning/03-practicas/seleccion-vs-pca-wine/`.
- **Capstone Películas — revisión preparada el 16/12:** enunciado, entregable y rúbrica separados en `03-machine-learning/03-practicas/midterm-capstone/Peliculas/`. Permite snapshot docente o dataset propio validado; añade clustering, selección frente a PCA, lista corta PyCaret y comprobación de dos finalistas antes de un único test. Antes de abrirlo al alumnado: validar ponderaciones (rúbricas históricas incompatibles) y fecha, concretar el documento individual y revisar las plantillas existentes con el recorrido nuevo. La modalidad y el canal del enlace quedaron acordados el 22/12; no abierto en Moodle.

- **Sesión del 9/12 impartida:** el profesor confirma que se trabajó la tarea de selección de modelos con Wine y que parte del alumnado aún debe terminarla. No constan el número de personas ni los apartados pendientes. Siguiente paso: comprobar las entregas pendientes, sin repetir la sesión con todo el grupo.
- **14/12, sesión ocupada y aplazamiento:** franja de PIA del lunes 14/12 ocupada por un hackathon de David (externo, no actividad de PIA); no se impartieron PCA/clustering en esa franja; pasan al martes 15/12 por la tarde. Cierre técnico confirmado por el profesor en la noche del 14 al 15: Unison actualizado y Syncthing sincronizado.
- **Publicación de alumnado 15/12 (`61f0e863`, `origin/main`):** versión docente de 13 materiales ya presentes en el repo público (05j y cuaderno 16 de Wine con la ampliación de eliminación sucesiva, 05f, índices de UD3, `docs/unidades/ud03` y `ud10`, notebooks de pandas/pyarrow, seaborn-Spotify y Altair, comparativa de motores Titanic y cuDF en Colab), con los cuadernos en limpio y `mkdocs build --strict` correcto.
- **Correcciones tras esa publicación:** excluido inicialmente `13_houseprices_seaborn.ipynb` por una ruta absoluta local en su celda de datos; restaurada la ruta relativa `DATA_DIR / "house_prices"` en docente (`bd09038b`, `teacher/main`) y publicada en limpio. Retirados además los enlaces públicos a materiales aún no publicados (05e, cuaderno 10 de Ames y 05i) y restauradas las líneas de Recursos de `ud03`/`ud10` (commit de alumnado `b23cc9e3`, `origin/main`).

- **Cotejo 9/12 en Moodle, fase PIA (511270):** 17 envíos de 20 participantes, los 17 pendientes de calificar. No se abrieron entregas ni se comprobó su contenido. No repetir el cuaderno 15 con todo el grupo.
- [x] **Sesión 9/12 (120 min), preparada localmente:** selección de modelos con Wine. Guion `03-machine-learning/99-profesor/17-GUION_SELECCION_MODELOS_WINE.md`: 15 min de explicación y 15 min de lectura con `03-machine-learning/01-teoria/05j-seleccion-modelos-wine.md`; 90 min con `03-machine-learning/04-evaluacion/08-tarea-seleccion-modelos-wine.md` y cuaderno 16. Cuaderno probado sin red, incluida la variante `N_ITER` de 6 a 3; fuente sin salidas y render comprobado. Cuestionario 07 local e independiente, para después de la tarea.
- [x] **Moodle 930, UD3 (9/12):** creado [UD3-07: Selección de modelos con Wine](https://educacionadistancia.juntadeandalucia.es/centros/cadiz/mod/quiz/view.php?id=518711), oculto desde el primer guardado. Verificadas las cinco preguntas importadas del GIFT y añadidas al cuestionario, el máximo de 10 y la visibilidad oculta en el curso.
- [x] **Wine en Moodle (9/12):** cuestionario 07 mostrado al alumnado; visibilidad comprobada tras recargar el curso. El profesor confirma que publicó los demás materiales. No se modificó Titanic.
- [x] **Ampliación opcional de Wine (9/12):** eliminación sucesiva en la guía 05j y el cuaderno 16, ejecutado con `ud2`: 6, 3 y 2 candidatos con recursos de 35, 70 y 140 muestras, respectivamente; 55 ajustes de validación, sin contar el reajuste y sin usar la reserva en la ampliación. Incluye referencias a búsquedas externas sin dependencias nuevas. No se modificaron la tarea ni el cuestionario, ni se sustituyeron los archivos en Moodle.
- [ ] **Primero, cerrar la búsqueda de hiperparámetros (acordado con el profesor, 9/12):** preparar una ampliación GPU opcional para la guía 05j y el cuaderno 16. Cotejar qué modelos, pipelines, búsquedas y métricas funcionan con las versiones de cuML/RAPIDS del aula, probar en una GPU real y distinguir lo que debe permanecer en CPU. Mantener el recorrido CPU y la reserva final sin cambios.
- [x] **Lectura previa GPU:** publicada en GitHub del alumnado (`77f8dee2`), `00-recursos-comunes/guia_instalacion_cuda.md`. Solo comprobaciones antes de clase, sin instalar nada; rutas Windows/WSL2 y Linux. Sintaxis de la prueba cuDF/cuML comprobada, sin ejecución en GPU.
- [x] **Martes 15/12 por la tarde:** impartir PCA y clustering en UD3. **Confirmado el 16/12:** se vio la teoría (fecha de aula no indicada) y se encargaron modificaciones de los cuadernos 17 y 18; finalización por comprobar. La previsión del lunes 14/12 (15:30–18:30, clustering + GPU) quedó desplazada: esa franja quedó ocupada por un hackathon de David (externo, no actividad de PIA) y no se impartieron PCA/clustering. Precauciones GPU que siguen aplicando: antes de clase, ensayar en un puesto Windows del aula con los permisos del alumnado si procede; contrastar el recorrido para portátiles Linux por separado; comprobar GPU y controlador antes de reinstalar nada, validar CUDA Toolkit/runtime y ejecutar la prueba mínima de la guía. Si el aula no está lista, continuar clustering en CPU. Según confirmación del profesor el 16/12, la teoría se vio (fecha de aula no indicada); quedan las modificaciones encargadas y su finalización por comprobar.
- [ ] **Después de cerrar hiperparámetros:** preparar detección de anomalías y aprendizaje semisupervisado como dos bloques independientes. Sin fecha ni avance de aula atribuido.
- [ ] **Comparativas de modelos (acordado el 9/12, sin fecha):** preparar 10 clasificadores (incluido k-NN), 10 regresores y una selección amplia de algoritmos de clustering, aprovechando el cuaderno 17 existente. Para cada uno, explicar cuándo conviene, qué supuestos tiene y cuándo descartarlo; comparar con el mismo protocolo dentro de cada problema, sin convertir la tabla en un ranking universal. No se empieza hoy ni se añade a la sesión del lunes 14/12.
- [ ] **ACORDADO (15/12/2026, profesor) — Ampliar el no supervisado para el curso que viene (2027-28):** preparar un bloque algo mayor que el actual PCA + clustering. Primero, un mapa por familias —clustering, reducción de dimensionalidad/representación, densidad y anomalías, reglas de asociación y tópicos/estructura latente— con ejemplitos pequeños por familia; ampliar en profundidad más adelante. Sin empezar ahora: no altera la sesión de PCA/clustering del 15/12 ni los pendientes ya anotados de detección de anomalías y aprendizaje semisupervisado arriba.
- [x] **GitHub del alumnado (9/12, `5e6c8bf2`):** publicadas las lecturas 05j–05l, los cuadernos 16–18 y el enunciado y cuaderno de Digits. Verificados `origin/main`, `mkdocs build --strict` y los cuatro cuadernos de la copia pública. Guiones, GIFT y borrador de tarea Wine solo en el repositorio docente.
- [x] **Continuación UD3 preparada (09/12):** dos sesiones independientes de clustering y PCA. Guiones `03-machine-learning/99-profesor/18-GUION_CLUSTERING.md` y `03-machine-learning/99-profesor/19-GUION_PCA.md`; cada una con lectura amplia y cuaderno con notas breves junto a las celdas.
- [x] **Moodle 930, UD3 (9/12):** carpeta «Clustering y PCA — guías y cuadernos» (`517827`), tarea Digits (`517828`) y cuestionario 09 (`517829`), ocultos desde el primer guardado y con visibilidad verificada. Seis archivos cotejados por SHA-256. Tarea y cuestionario sobre 10, sin fechas ni límite de tiempo; diez preguntas del GIFT en la categoría `159621`. No se tocaron actividades ni pesos existentes. Mostrar al alumnado solo cuando se decida.
- [x] **Comparativa de clustering:** `03-machine-learning/02-ejemplos/17-clustering-comparativa.ipynb` y `03-machine-learning/01-teoria/05k-clustering.md`. Once métodos de agrupación de scikit-learn y GaussianMixture sobre los mismos 334 puntos; dos ejemplos de biclustering aparte. Probado sin red en `ud2`; tabla con cobertura y ARI sobre un conjunto común de puntos. Rutas cuML documentadas y ejemplos comentados; sin prueba GPU.
- [x] **Silueta y ARI explicados en clustering (15/12/2026):** la guía `05k-clustering.md` (§6.1–6.3, sin renumerar §§1–10) y el cuaderno 17 (§10, antes de la tabla; §10 bis con el cálculo de ambas métricas) ahora definen silueta y ARI —qué pregunta responde cada una, quién necesita etiquetas, fórmula e interpretación— y conectan con los tres avisos de lectura y el contraste KMeans (0,482 / 0,248) frente a DBSCAN (0,329 / 1,000). El cuaderno incluye los gráficos de silueta punto a punto de los doce métodos (small multiples 4×3, solo puntos asignados, dibujados a mano con `silhouette_samples` + matplotlib: en sklearn 1.9.1 no hay función de dibujo verificada, Context7 consultado). Verificación: cuaderno ejecutado completo en copia temporal con el kernel `pia-ud2` (entorno `ud2`, sklearn 1.9.1), sin errores y con la tabla de referencia intacta (KMeans 0,482/0,248; DBSCAN 0,329/1,000; AffinityPropagation 3 grupos; métodos de densidad con `−1` excluidos de la silueta); `nbformat` válido, fuente sin salidas y render HTML comprobado. Material preparado, **no impartido**; sin cambios de datos, constantes ni cifras.
- [x] **Elegir k por silueta media en clustering (15/12/2026):** la guía `05k-clustering.md` (§6.4 nuevo, tras §6.3 y antes de §7, sin renumerar §§7–10) y el cuaderno 17 (§10 bis, mini-sección nueva tras los gráficos de silueta y su lectura, sin renumerar §11–§14) ahora enseñan el procedimiento completo sin etiquetas para elegir k en un método con-k: pasos 1–4 (mismo método/datos/escalado, `s̄(k)` por k, curva frente a k, `k* = argmax s̄(k)`), lectura explícita de los dos gráficos (perfiles por método —remisión breve a §6.3/celda «Cómo leer un panel»— y curva silueta-media–k: ejes, subida, pico, caída, plataforma y pico plano) y los avisos conectados con los tres de la §7 y el contraste KMeans/DBSCAN (k=1 sin silueta, sesgo a grupos compactos/convexos y k pequeños, ruido `−1` con conjuntos distintos por k, no aplica a métodos sin k, comprobar el k* mirando los grupos y con otro criterio). Demo del cuaderno: bucle `KMeans(n_init=10, random_state=SEED)` k=2..8 sobre `make_blobs` (300 puntos, 3 centros, `cluster_std=1.0`, semilla 42 del cuaderno; Context7 consultado y contrastado con `ud2`, sklearn 1.9.1), sin usar las etiquetas para elegir (ARI en k* solo como comprobación final). Verificación ejecutada: cuaderno completo en copia temporal con el kernel `pia-ud2` sin red y sin errores, tabla de §10 intacta (KMeans 0,482/0,248; DBSCAN 0,329/1,000; HDBSCAN 0,327/0,975; Spectral 0,333/0,987), `argmax` calculado en k=3 (siluetas 0,705/0,848/0,664/0,490/0,517/0,358/0,363; ARI de comprobación en k* = 1,000), gráfico nuevo generado solo en la copia ejecutada, `nbformat` válido y fuente sin salidas (`outputs == []`, `execution_count` None). Sin cambios en datos, constantes, métodos ni cifras del experimento de las lunas. Material preparado, **no impartido**; no cambia el estado de la sesión del 15/12.
- [x] **Tarea Digits y cuestionario 09 preparados:** `03-machine-learning/03-practicas/clustering-digits/` y `03-machine-learning/04-evaluacion/09-clustering-digits.gift`. Cuaderno ejecutado sin red en `ud2`, incluidos cambio `eps=12→16` y auditoría opcional; fuente limpia. Diez preguntas vinculadas a secciones concretas, tres a la variante. GIFT solo docente.
- [x] **PCA con Wine preparado:** lectura `03-machine-learning/01-teoria/05l-pca-wine.md`, cuaderno `03-machine-learning/02-ejemplos/18-pca-wine.ipynb` y guion independiente 19. Ejecución completa sin red en `ud2`; `nbformat` y HTML comprobados, fuente sin salidas. Las dos primeras componentes escaladas explican el 55,41 % de la varianza; 95 % requiere 10 y 90 % requiere 8. El anexo predictivo es opcional, con escalado y PCA dentro del pipeline y sin evaluar en test.
- [x] **Huecos conceptuales de PCA completados (15/12/2026, decisión del profesor):** fórmulas solo en un **apéndice opcional** al final de la guía 05l (sin demostraciones; el cuerpo va en palabras y ejemplos numéricos simples). Guía: §2 «PCA centra siempre pero NO escala», §3 definiciones de componente/varianza explicada/acumulada/cargas/scores, ortogonalidad ampliada y máximo min(n−1, p)=min(177,13)=13, §4 remite a los loadings escalados del cuaderno, §5 nombra *scree plot*/codo/Kaiser (autovalor > 1: en Wine daría 3, con cautela) y la regla del menor *k*. Cuaderno 18 (fuente sin salidas, sin cambiar datos/constantes/métodos/resultados): glosa SVD, frase del `ratio_` antes de leerlo, `explained_variance_[:3]` (4,7324/2,5111/1,4542) con comprobación ratio = absolutos/suma, nota centrar≠escalar, `coords_vino` etiquetado como scores/proyecciones, **§7 bis** con tabla de loadings escalados ordenada por |PC1| e interpretación con valores reales (PC1: `flavanoids` 0,4229, `total_phenols` 0,3947, `od280/od315_of_diluted_wines` 0,3762; PC2: `color_intensity` 0,5300, `alcohol` 0,4837, `proline` 0,3649), gráfico etiquetado «scree + acumulada» con la regla del menor *k*, y reconstrucción en §6 (`inverse_transform`, MSE 0,4459/0,0798/0,0383/0,0000 para *k* = 2/8/10/13). Guion 19: checklist verbal inicial y remisión al apéndice. Verificación: cuaderno completo ejecutado en copia temporal con el kernel `pia-ud2` (sklearn 1.9.1, Context7 consultado y contrastado con el entorno), sin errores y con todas las cifras de referencia intactas (178×13, 59/71/48, correlación 0,865, PC1 crudo 99,81 %/proline 0,9998, escalado 36,20 % y 55,41 %, 95 %→10/0,9617, anexo CV 0,9865±0,0167 / 0,9726±0,0252 / 0,9865±0,0167); `nbformat` válido, fuente sin salidas, render HTML comprobado. Material preparado, **no impartido**: el estado de la sesión del 15/12 (línea «Martes 15/12 por la tarde») no cambia con esta tarea.

- **Moodle:** publicadas, visibles y verificadas las tareas Titanic SBD UD02 `511271` y PIA UD03 `511270`: entrega 02/12 de 15:30 a 17:30 peninsular, sobre 10, hoja sin conexión, rúbricas y `entrega.md`; PIA adjunta el cuaderno 15. El cuestionario 05 es independiente y no se publicó en esta operación; sus demás estados comprobados no cambian.
- **Próximo paso, aún no impartido:** el miércoles 02/12, SBD dedica una hora a bucket privado, subida y descarga del CSV y comprobación SHA-256; en PIA se reutiliza el CSV en el cuaderno 15 para preprocesado, pipeline y modelo. AWS es la vía principal; si falla, continuar en PIA con la copia de respaldo verificada.
- **Pendientes de SBD:** simulación HDFS y Parquet; Boto3 es opcional.
- **Candidato local:** RustFS 1.0.7 reemplaza a MinIO como candidato, no como requisito. En manwe se validaron Docker y API S3: bucket, PUT/GET Titanic con SHA-256 coincidente y acceso anónimo 403; salud de consola OK. No se probó la interfaz ni el puesto de aula y no está desplegado.

## Recogida de entregas Moodle — 23/11/2026

- **29/12 · Auditoría UD2 01–06 preparada en copia.** Cotejadas 113 propuestas con los seis enunciados y rúbricas, las justificaciones, las hojas offline y los originales (113 huellas comprobadas, 0 descuadres y 7 filas sin archivo); contraste directo de celdas en una muestra de 26. **104 listas para validación docente ordinaria y 9 para revisión manual; ninguna validada.** Resumen y registro privado: `02-tratamiento-datos/99-profesor/correcciones/auditoria-local-2026-12-29/`. Sin ejecutar entregas, acceder a Moodle, descargar, publicar ni modificar originales. Los nueve casos incluyen cuatro posibles excepciones de plazo y cinco decisiones de rúbrica o evidencia.

- **Inventario de correcciones locales (28/12; retomar a la vuelta por indicación del profesor).** Comprobadas 22 tareas con capturas locales (5 UD1, 16 UD2 y 1 UD3); sin entrar en Moodle, descargar, corregir ni cambiar calificaciones. **UD1:** el CSV consolidado `01-fundamentos-python/99-profesor/00-entregas-y-correcciones/RESUMEN_PROPUESTAS_UD1_2026-11-08.csv` registra 38 notas ya publicadas en esa copia (19 Básico y 19 POO), y 58 propuestas sin validar: 19 NumPy, 19 EDA NumPy, 18 Comparativa y dos revisiones puntuales (una Básico y una POO). **UD2, tareas 01–10:** `02-tratamiento-datos/99-profesor/correcciones/tarea-*/revision-local-*/RESULTADOS.md`, 176 propuestas sin validar: 113 de 01–06 y 63 provisionales de 07–10, con novedades de entrega históricamente detectadas que habrá que cotejar. **Siete tareas con captura y sin corrección localizada en sus carpetas:** cuatro «Hazlo tú» (76 filas con archivos), Titanic I y II (29) y Primer clasificador (2), total 107 filas; aclarar atribución de equipo en Titanic II. LFM3 seleccionó el inventario en CPU (0 VRAM); Jev contrastó los estados agregados sin recibir identificadores ni entregas. **Reanudación:** empezar por validar las 113 propuestas de 01–06 sobre lo disponible, sin publicar; tratar las siete tareas descargadas y las 58 propuestas de UD1; separar el refresco de 07–10 y cualquier descarga restante para otra sesión autorizada.

- [x] **UD1:** comparadas las hojas offline actuales con las del 08–09/11. **No hay entregas nuevas** de las cinco tareas; solo cambian los contadores de retraso de quien no entrega y los comentarios de feedback publicados en EDA. Hojas nuevas en `01-fundamentos-python/99-profesor/00-entregas-y-correcciones/*/originales/consulta-20261123/`.
- [x] **UD2 y UD3:** descargadas las 17 tareas con entregas que no tenían captura local (16 de UD2 y «Primer clasificador: Titanic» de UD3), con **308 archivos originales** además de las hojas e inventarios. Cada tarea tiene su carpeta `99-profesor/correcciones/<tarea>/` con `originales/hoja-actual-20261123.csv` y `capturas-moodle/<marca-UTC>/`, todo verificado por SHA-256. No se ha extraído ni ejecutado código del alumnado. Caso especial: una entrega de los seguimientos venía agrupada en cuatro carpetas y Moodle solo mostraba «12 archivos»; se descargó aparte y se completó su inventario (26 → 38 archivos en esa tarea).
- [x] **Hojas de calificación offline activadas:** faltaban en Tarea 02 (`460885`), Tarea 03 (`460887`), Tarea 04 (`460890`) y Tarea 06 (`491507`). Se activaron replicando el formulario completo y cambiando solo `assignfeedback_offline_enabled`; verificado antes/después que no cambian fechas, nota máxima, visibilidad ni tipo de envío, y sin enviar aviso de actualización de contenido. Evidencias en `02-tratamiento-datos/99-profesor/correcciones/<tarea>/evidencias/`. Tras activarlas se descargaron sus hojas y originales.
- [x] **Resumen de entregas:** `02-tratamiento-datos/99-profesor/correcciones/RESUMEN_ENTREGAS_2026-11-23.md` y `03-machine-learning/99-profesor/correcciones/RESUMEN_ENTREGAS_2026-11-23.md`, con entregas, fechas, retrasos, archivos, escala y ausencias por tarea.
- [x] **Tarea 06 (`491507`):** máximo cambiado de **100 a 10**, sin enviar aviso de contenido. Verificados el importador y la nueva hoja offline, con 20 filas sin nota. Se conservan ambas hojas y la evidencia antes/después. Criterio docente: máximo 10 para calificaciones numéricas.
- [ ] **Escalas de seguimiento:** «Hazlo tú — pandas» (`454552`) usa IN/SU/BI/NT/SB y «Hazlo tú — seaborn» (`470527`) usa No apto/Apto. Sin cambios en estas actividades; confirmar criterio antes de corregirlas.
- [x] **Entregas en equipo:** detectadas por archivos idénticos. Titanic II: cinco personas comparten el ZIP de DuckDB y tres el material de cuDF; la ficha de DuckDB **no declara integrantes** y la de Polars sí, e incluye a una persona sin entrega individual. También hay archivos compartidos en «Hazlo tú — matplotlib» y Titanic I. Documentado en `02-tratamiento-datos/99-profesor/correcciones/NOTAS_ENTREGAS_EQUIPO_2026-11-23.md`. No se atribuyen entregas de equipo sin confirmar.
- [x] **Tarea 01, corrección local:** 20 propuestas pendientes de validación en `02-tratamiento-datos/99-profesor/correcciones/tarea-01-conocer-los-datos/revision-local-2026-11-23/RESULTADOS.md`; verificados el cruce de originales y los cálculos, incluidas dos penalizaciones por retraso. No se ha ejecutado código del alumnado.
- [x] **Tarea 02, corrección local:** 19 propuestas pendientes de validación y una ausencia sin calificar. Se aceptan ambas lecturas razonables del umbral de pases y no penaliza el test erróneo de la media de amarillas; detalle privado en `02-tratamiento-datos/99-profesor/correcciones/tarea-02-filtrar-y-ordenar/revision-local-2026-11-23/RESULTADOS.md`.
- [x] **Tarea 03, corrección local:** 19 propuestas pendientes de validación y una ausencia sin calificar. El CSV docente está versionado también en `origin/main`; `NA` significa Norteamérica y la carga predeterminada pierde 23 países al agrupar. Se valoró esa incidencia una sola vez. Detalle privado en `02-tratamiento-datos/99-profesor/correcciones/tarea-03-agrupamiento/revision-local-2026-11-23/RESULTADOS.md`.
- [x] **Tarea 04, corrección local:** 19 propuestas pendientes de validación y una ausencia sin calificar. Se aceptan equivalentes de `apply`, `map` y asignación directa cuando cumplen el enunciado. Detalle privado en `02-tratamiento-datos/99-profesor/correcciones/tarea-04-apply/revision-local-2026-11-23/RESULTADOS.md`.
- [x] **Tarea 05 (Unir datos), corrección local:** 19 propuestas verificadas y una ausencia sin calificar. Hay una entrega con la plantilla sin resolver, pendiente de confirmar con el docente. Detalle privado en `02-tratamiento-datos/99-profesor/correcciones/tarea-05-merge/revision-local-2026-11-23/RESULTADOS.md`.
- [ ] **Fichas individuales y validación docente UD2 01–06:** Tarea 01, **20 fichas** (15 de validación ordinaria y 5 en revisión manual); Tarea 02, **20 fichas** (17 de validación ordinaria y 3 en revisión manual: un ajuste de plazo, una identidad y el envío nuevo fuera del plazo ordinario, con valoración académica pero sin propuesta final hasta confirmar admisión). Rutas privadas: `02-tratamiento-datos/99-profesor/correcciones/tarea-0[12]-*/fichas-locales-2026-12-29/`. Sin notas validadas ni CSV de subida. Siguiente: Tarea 03. En 03–06 quedan 74 fichas de propuestas existentes y 6 entregas nuevas por corregir según el corte del 29/12. Aciertos y errores llevan evidencia, feedback ampliado y comentario breve separado para Moodle.
- **Tarea 02 · migración de nombres:** enunciado `02-tratamiento-datos/03-practicas/ejercicios_seleccionados/FiltrarYOrdenar-Pandas.ipynb` y `02-tratamiento-datos/99-profesor/practicas/solucion-FiltrarYOrdenar-Pandas.ipynb`; ambos conservan el contenido. Se ajustaron los nombres en `generar_todos.py`. Copias ya distribuidas y capturas no modificadas; si se vuelve a distribuir en Moodle, adjuntar el archivo con el nombre nuevo.
- [ ] **Tarea 07 (Visualización):** 16 propuestas provisionales sobre la captura del 23/11, en `02-tratamiento-datos/99-profesor/correcciones/tarea-07-visualizacion/revision-local-2026-11-24/RESULTADOS.md`. El último cotejo mostraba 17 envíos: recuperar el adicional y verificar posibles cambios de versión antes de cerrar. Cuatro filas de la captura sin nota.
- [ ] **Tarea 08 (Creación de datos):** 16 propuestas provisionales sobre la captura del 23/11, en `02-tratamiento-datos/99-profesor/correcciones/tarea-08-creando-datos/revision-local-2026-11-24/RESULTADOS.md`. Falta el envío adicional que mostraba Moodle, cotejar cambios y validar; las filas sin archivo no se califican.
- [x] **Feedback común de Tareas 01–10:** `FALLOS_FRECUENTES.md` junto al informe de cada tarea, con error, explicación y solución. Sin datos individuales ni publicación. Repetir el formato en las próximas correcciones.
- [ ] **Tarea 09 (Series temporales):** 16 propuestas provisionales en `02-tratamiento-datos/99-profesor/correcciones/tarea-09-series-temporales/revision-local-2026-11-24/RESULTADOS.md`. Falta descargar el envío adicional y cotejar cambios; cuatro filas de la captura sin nota.
- [ ] **Tarea 10 (Borrado e indexado):** 15 propuestas provisionales en `02-tratamiento-datos/99-profesor/correcciones/tarea-10-borrado-indexado/revision-local-2026-11-25/RESULTADOS.md`. El último cotejo mostraba 16 envíos. Las cinco filas sin archivo en la captura siguen sin nota.
- [ ] **UD2 07–10:** 63 propuestas provisionales, aplazadas hasta un cotejo de las capturas con Moodle expresamente autorizado. Las descargas quedan para otro turno. No publicar sin validación y autorización expresa.
- [ ] **Siete tareas sin informe localizado:** 107 filas con archivos, recuento ratificado el 29/12. Pendiente corregir las copias disponibles. **Titanic II:** 13 adjuntos, 6 archivos únicos; se puede valorar el material idéntico una vez, pero el docente debe confirmar equipos antes de atribuir notas.
- [ ] **UD1:** recuento local ratificado el 29/12: revisar 58 propuestas sin validar y concretar la rúbrica de NumPy/EDA. Conservar separadas las 38 notas que constan como publicadas en la copia.


## Moodle y seguimiento RA/CE — orden aprobado el 30/11

1. Cotejar en solo lectura el curso PIA 930: inventariar tareas antiguas y recientes y distinguir entregas nuevas, modificadas y sin base fiable. Separar actividades reales, previstas pero ausentes y sobrevenidas.
2. Conservar en la hoja docente el catálogo de actividades, el registro de notas originales y las pestañas de seguimiento y resumen RA/CE. Para identificar lo que evalúa cada actividad, usar los RA/CE del enunciado; si faltan, usar el RA completo de la unidad cuando sea inequívoco y marcar el origen. No repartir automáticamente la nota global entre los CE.
3. Configurar y verificar el calificador real en Moodle, respetando notas existentes, máximos y escalas; no duplicar ítems automáticos. No configurar competencias, resultados ni ítems por RA/CE. El total de Moodle es informativo y no sustituye a Séneca.
4. Exportar las notas reales de tareas y cuestionarios y volcarlas en la hoja privada, conservando las notas originales y distinguiendo cero de ausencia de calificación.

Cierre del 30/11: cotejo de entregas realizado en solo lectura y máximos comprobados. No volver a abrir Moodle hoy. Retomar el 1/12 por las categorías y ponderaciones; exportar y volcar las notas solo después de verificar el calificador. Plan local en `99-profesor/seguimiento/PLAN_CALIFICADOR_PIA.md`; el reparto interno de cuestionarios de UD1 sigue como propuesta.

- **Cotejo del 30/11:** acceso al curso 930 operativo. Localizadas 24 tareas y 9 cuestionarios. En 22 tareas comparables, 39 entregas nuevas respecto a las hojas locales, repartidas en 12 tareas; ninguna fecha de entrega previa cambió. UD1 sin novedades; UD2 aporta 25 entregas y Primer clasificador de UD3, 14. Sin captura previa: Lab1 Películas, 1 envío (2 archivos), y Cuadernos 10–13, 2 envíos (2 archivos). Pendiente aclarar el conteo de adjuntos de Entornos Python (las fechas cotejadas coinciden). No se han descargado archivos de entregas ni volcado notas.
- **Hoja RA/CE (paso 2):** plantilla privada en `99-profesor/seguimiento/seguimiento-ra-ce-pia-2026-2027.xlsx`, ignorada por Git, con 33 actividades y sin notas reales. El profesor confirma que se conservan las siete pestañas, incluido el seguimiento por CE y el resumen por RA; no trasladar esta estructura a Moodle. Antes de cambiar el calificador, cotejar ítems, máximos, escalas y visibilidad reales.
- [x] **Máximos de Moodle (30/11):** las 22 tareas numéricas y cinco cuestionarios ya tenían máximo 10. Los cuatro cuestionarios de UD3 (499029–499033, excepto 499032) pasaron de 0 a 10; se reabrió cada formulario y se verificaron máximo, preguntas y visibilidad sin cambios. Pandas y Seaborn conservan sus escalas. No se editaron calificaciones individuales ni se configuraron ponderaciones.
- **Matrícula:** cruzar Moodle con el listado oficial de PIA en Séneca antes de cerrar alumnado de la hoja. El profesor confirma dos bajas y dos incorporaciones a las 2 y 3 semanas: no usar falta de entregas iniciales como señal de matrícula incorrecta ni como cero.
- **Calificador (paso 3; auditoría en solo lectura):** cotejar categorías, ítems, agregación, pesos, máximos, escalas y visibilidad. El profesor aprueba el reparto propuesto de UD1 (15 % para cada una de las cuatro tareas de Python/POO/NumPy/EDA, 20 % Comparativa, 20 % Cuestionario de Fundamentos), con la salvedad de que todos los cuestionarios son evaluables y deben puntuar sobre 10; máximo y peso se deciden por separado, por lo que falta encajar los demás cuestionarios en el reparto. Poner sobre 10 las tareas con máximo numérico diferente. Distinguir las escalas cualitativas (confirmar si se van a convertir); si ya hay calificaciones o intentos, verificar el efecto del reescalado y conservar la equivalencia antes de aplicar el cambio. Para pesos no decididos, la cobertura explícita de CE es un criterio auxiliar, no un multiplicador automático. Sin ítems por CE.

## UD3 — avance confirmado el 29/11 y siguientes pasos

- **Cambio de dinámica aprobado el 1/12 (desde ahora):** el material nuevo de PIA se prepara como cuadernos ejecutables y autocontenidos para el alumnado. El profesor indica qué cuaderno abrir y qué resultado comprobar; el alumnado lee y ejecuta a su ritmo, y el profesor interviene cuando surjan preguntas, sin explicación expositiva como paso previo. La teoría, los parámetros, las instrucciones de entorno/datos y las comprobaciones van junto a las celdas que los necesitan. Los guiones docentes, si hacen falta, son breves y no sustituyen al cuaderno. Antes de dar un cuaderno por listo, verificar que la copia del alumnado se puede seguir y ejecutar sin explicación oral.

- [x] **Confirmación docente del 29/11 (sin fecha exacta de impartición):** el cuaderno 09 se ejecutó, el 10 se vio y se hizo la demo de fuga del 13. Quedan como repaso autónomo, no como bloques de clase. No implica que todo el alumnado ejecutara los tres ni que tenga acceso a Kaggle.
- [x] **Lunes 30/11 (180 min), impartido:** Lab1 Películas presentado; vistas las guías de datasets propios y de películas, 05d y 05f, y los cuadernos 11 y 12. No consta la ejecución por parejas ni el inicio del laboratorio en el aula.
- [x] **Martes 1/12, 03/04:** vistos ambos cuadernos. La ejecución en GPU fue parcial: durante buena parte de la sesión no hubo instancias disponibles y al final se pudo ejecutar algo. No consta qué celdas ni el avance individual. La incidencia de documentación y su revisión se registran aparte.
- [x] **Par de preprocesado y pipelines preparado localmente:** `03-machine-learning/02-ejemplos/15-preprocesado-pipelines-titanic.ipynb` y `03-machine-learning/04-evaluacion/05-preprocesado-pipelines-titanic.gift`, con ficha docente `03-machine-learning/99-profesor/16-ENLACE_SBD_PIA_Y_CUESTIONARIO_PIPELINES.md`. Cuaderno sin salidas, ejecutado con `ud2` desde la raíz, desde `02-ejemplos` y con el CSV al lado; comprobado también el cambio de `median` a `mean` del cuestionario. Evaluación del par: hasta 9 por cuestionario y 1 por el enlace SBD → PIA (o acreditación alternativa si falla la plataforma).
- [ ] **Miércoles 2/12 (120 min):** usar el cuaderno 15 en la fase PIA publicada (511270), con el CSV verificado de SBD o la copia de respaldo sin penalización. La tarea tiene rúbrica propia sobre 10; el cuestionario 05 es independiente y sigue sin importar. No se modifica la entrega 10–13; 06→05→07 aplazado.
- [ ] **Después de la sesión:** registrar el avance real y las incidencias de acceso. Decidir cuándo configurar el cuestionario 05 independiente y continuar por selección de modelos más allá de Grid Search, antes de clustering y PCA.
- [x] **Revisión prioritaria:** cuadernos PyCaret 03 (Ames) y 14 (Bank Marketing) revisados, probados y publicados para el alumnado en GitHub y Moodle. El 04 de cuML queda aparte. No cambia la entrega 10–13.
- [ ] **Evaluación a partir del 1/12: un par cuaderno–cuestionario.** Preparar un cuestionario por cada cuaderno trabajado esta semana y por cada cuaderno nuevo, con calificación sobre 10 en Moodle. Evaluar el trabajo del cuaderno mediante preguntas que exijan ejecutar, interpretar salidas y, cuando proceda, cambiar un parámetro y volver a ejecutar. Los cuadernos ya vistos se trabajan a ritmo propio; los siguientes pares se empiezan en clase. Aplicar el formato a pipelines, selección de modelos, clustering y PCA. Inventariar primero qué cuadernos se trabajaron realmente y qué actividades ya existen; la entrega 10–13 sigue vigente mientras no se decida expresamente otra cosa.
- [x] **Guion del lunes:** `03-machine-learning/99-profesor/09-GUION_PREPARACION_DATOS_CODIFICACION_DESBALANCEO.md` (180 min). Hoja del alumnado `03-machine-learning/01-teoria/05f-ruta-trabajo-con-datos.md`, con guías y cuadernos por paso. 09/10/13 quedan para consulta, sin alterar la tarea existente.
- [x] **Guion del martes:** `03-machine-learning/99-profesor/10-GUION_AUTOML_PYCARET_Y_CUML.md` (120 min). PyCaret aislado con respaldo probado sin red; para el 04 se comprobó en `ud3` el tramo CPU de regresión logística (exactitud 0,965), sin importar RAPIDS ni descargar California Housing.
- [x] **Caso aprobado para el cuaderno 03:** Ames Housing en vez de `diamond`, con `SalePrice` y MAE en dólares. `03-machine-learning/05-recursos/datos/house-prices-advanced-regression-techniques.zip` contiene un `train.csv` idéntico al extraído en la práctica de Kaggle (SHA-256 comprobado). No versionar el ZIP ni el CSV.
- [x] **Cuaderno 03 validado localmente sin red:** lectura del CSV y del miembro `train.csv` del ZIP sin extraerlo, con 1 021 viviendas para entrenar/validar y 439 de reserva. Ridge: MAE medio de validación 19 916,95 USD; MAE en reserva 18 923,89 USD. La regresión lineal sin regularizar dio un MAE anómalo en validación; no extraer una conclusión general sobre ambos modelos.
- [x] **Incidencia docente confirmada (1/12):** al sustituir `diamond` por Ames en `f0190368`, se reescribió el cuaderno 03 y se perdieron las secciones separadas de opciones de `setup` y comparación automática, además de la organización legible del material histórico. Quedó algo de Markdown, pero no la referencia utilizable de antes. El 04 no cambió en ese commit; en el historial comprobado ya era una demo con poco texto. Se dio por hecha la preparación antes de comprobar qué veía el alumnado y el profesor tuvo que recuperar documentación en plena clase. Fuente para comparar: `f0190368^`.
- [~] **Recuperación provisional, no aceptada como definitiva (1/12):** añadidas dos celdas Markdown en el 03 y nueve en el 04; `nbformat` válido y código intacto. El profesor considera que, aunque parte de la información se haya recuperado, el formato actual es sensiblemente peor que el anterior en legibilidad y uso en clase. La guía 05h es una referencia aparte, no un sustituto de las explicaciones junto al código. Revisiones solo locales.
- [x] **Revisión local del 03:** recuperada la estructura del histórico: secciones separadas, opciones de `setup` y `compare_models` junto a las celdas, comprobaciones tras cada paso, ejercicio y ampliación opcional. Ejecutado íntegramente sin red desde copia temporal con el ZIP de Ames junto al cuaderno. Ridge: MAE medio de validación 19 916,95 USD y de reserva 18 923,89 USD; la anomalía de la regresión lineal se explica sin atribuirle una causa no verificada. Fuente sin salidas; las tablas se renderizan correctamente.
- [x] **Revisión PyCaret publicada en GitHub del alumnado (`1b3a702b`):** 03, 14 y guía 05g, sin datasets ni salidas. Se comprobó que la copia de publicación coincide con las fuentes revisadas, `nbformat` válido, código compilable y MkDocs estricto correcto.
- [x] **Moodle 930:** sustituido el cuaderno 03 y añadido el 14 en «Notebooks-Ejemplos» (495027), dentro de `02-ejemplos/`; añadida la guía 05g en «Documentación UD03» (491559). Las tres descargas se verificaron por SHA-256. Se conservaron la visibilidad, los demás adjuntos y el ZIP existente; sin cambios en actividades ni calificador.
- [ ] **Antes de usar la revisión de PyCaret en el aula:** confirmar el kernel `ud3-pycaret`; las pruebas usaron un kernelspec temporal porque los registrados apuntan a otro curso. PyCaret puede dejar `logs.log` aun con `system_log=False`. Mantener guiones breves y el detalle junto al código.
- [x] **Guía detallada de parámetros de los cuadernos 03 y 04 (1/12):** `03-machine-learning/01-teoria/05h-parametros-pycaret-cuml.md` recoge los valores empleados, qué cambia al modificarlos, opciones generales de PyCaret 3.3.2 y límites de las demos CPU–GPU. Enlaces locales e inventario verificados. Solo en local; no modifica código ni acredita ejecución en GPU.
- [x] **Borrador de casos de uso de AutoML (1/12):** `03-machine-learning/01-teoria/05i-casos-de-uso-automl.md`, enlazado desde la comparativa. Incluye regresión, clasificación, búsqueda con presupuesto y ajuste de un pipeline, más una pauta para leer tablas. Borrador local; primero se muestra al profesor, después se integra en la documentación y los cuadernos de AutoML. La conversión de la comparativa a cuaderno queda para el segundo bloque.
- [x] **Demo histórica de clasificación PyCaret localizada (1/12):** `03-machine-learning/03-practicas/actividades/EDA-Titanic-Clasificacion.ipynb`, celda `Classification Functional API Example`. Usa `juice`, objetivo `Purchase`, y `compare_models()` sin restringir candidatos. Conserva una tabla HTML con 14 filas de modelos y estilos de color. No se volvió a ejecutar ni se cambió el notebook 14.
- [x] **GPU remota para el 04, consulta del 1/12:** el cuaderno no necesita CSV local; `fetch_california_housing()` puede descargar datos, pero no se usa en la regresión logística. Además de Colab, VS Code admite [Jupyter remoto](https://code.visualstudio.com/docs/datascience/jupyter-kernel-management#_existing-jupyter-server) para ejecutar las celdas conservando abierto el cuaderno local, o [Remote SSH](https://code.visualstudio.com/docs/remote/ssh/) para abrir el proyecto remoto (p. ej., [Lightning Studio](https://lightning.ai/docs/platform/build/ai-studio/connect-local-ide) o [Runpod](https://docs.runpod.io/pods/configuration/connect-to-ide)). Sin ensayos GPU en esos servicios. Verificar compatibilidad CUDA/RAPIDS y un ajuste pequeño antes de clase. No dar por garantizados los créditos GPU; Lightning no se suspende automáticamente con VS Code conectado y Runpod puede cobrar almacenamiento con el pod parado.
- [ ] **Antes de reutilizar las demos opcionales del 04 como comparación:** corregir en KNN la colisión del nombre `KNeighborsClassifier` (ambas ramas usan cuML), arreglar la sintaxis del diccionario de XGBoost y verificar su configuración GPU según versión. Igualar los parámetros de Random Forest si se quiere comparar las dos implementaciones (la demo usa 200 frente a 300 árboles). No afecta al tramo CPU de regresión logística.
- [ ] **En el aula:** comprobar el intérprete `ud3-pycaret` y que la copia actualizada del cuaderno 03 puede abrir el ZIP o el `train.csv`; si no, proyectar o usar el respaldo probado. Verificar RAPIDS y GPU solo si se va a ejecutar cuML.
- [x] **Portátil `numenor` (1/12):** antes de la instalación no existía el intérprete local de `ud3-pycaret`; VS Code registró que no podía resolverlo y no llegó a lanzar el kernel. Tras la instalación iniciada por el profesor, comprobado desde terminal que `.pixi/envs/ud3-pycaret/bin/python` importa PyCaret 3.3.2 e ipykernel 6.31.0. Falta confirmar la selección efectiva en el cuaderno 03.
- [x] **Continuación posterior (sin fecha):** guía `03-machine-learning/01-teoria/05g-clasificacion-bank-marketing-pycaret.md` y cuaderno independiente `03-machine-learning/02-ejemplos/14-pycaret-clasificacion-bank-marketing.ipynb`, validado de principio a fin sin red con PyCaret 3.3.2 y guardado sin salidas. En validación: la logística gana por F1 (0,3257 frente a 0,3204) y el árbol tiene mayor `recall` (0,3371 frente a 0,2164). En reserva, solo la logística: F1 0,3280, `recall` 0,2155 y 300 de 1 392 contrataciones detectadas. Referencia «siempre no»: exactitud 88,74 % y F1/`recall` cero. Las prácticas existentes no se han modificado.
- [x] **Copia de alumnado (1/12, `ed09290b`):** cuaderno 03 de PyCaret con Ames, cuaderno 14 y guía 05g de Bank Marketing, con índice actualizado. Cuadernos sin salidas, datos no incluidos; se enlazan las fuentes oficiales. Compilación estricta del portal comprobada. Sin cambios en Moodle.
- [ ] **Antes de impartir Bank Marketing:** comprobar disponibilidad del CSV y del kernel `ud3-pycaret` en el aula. La prueba local usó un kernelspec temporal porque los registrados apuntan al entorno del curso anterior; no se modificó la configuración.
- [x] **Revisión del 14 y de la guía 05g (1/12):** seis tipos de modelos y clasificador trivial, tabla ordenada y resaltada, opciones explicadas junto al código y práctica de ordenar por exhaustividad sin reevaluar en reserva. Probado sin red en PyCaret 3.3.2: naive Bayes gana por F1 medio de 0,4175; en reserva, F1 0,4256 y exhaustividad 0,4612 (642 de 1 392 contrataciones). Las cifras de la versión anterior quedan como histórico.
- [x] **Esbozos docentes preparados:** `03-machine-learning/99-profesor/15-ESBOZOS_HUECOS_SCIKIT_LEARN.md`: pipelines/preprocesado, selección más allá de Grid Search, clustering y PCA. Incluye casos, comprobaciones y herramienta propuesta. Sin fechas.
- [ ] **Prioridad aprobada el 1/12:** cerrar scikit-learn antes de pasar a otras herramientas. Convertir los esbozos en cuadernos autocontenidos: pipelines y preprocesado → selección de modelos más allá de Grid Search → clustering → PCA. CuML solo como extensión opcional y no bloqueante si hay un equivalente útil y se verifica su ejecución en GPU. AutoML y sus ampliaciones, así como el recorrido Open-Meteo → Hopsworks → FastAPI, quedan para después. Aún no están preparados los cuadernos nuevos.
- [x] **Guion del miércoles:** `03-machine-learning/99-profesor/11-GUION_OPENMETEO_HOPSWORKS_FASTAPI.md` (120 min). Hopsworks, solo demo con cuenta y entorno verificados; FastAPI local sirve datos, no predicciones.
- [ ] **Al retomar 06→05→07 (aplazado, sin fecha):** ejecutar Open-Meteo → CSV → FastAPI, preparar CSV de respaldo y alinear rutas; verificar Hopsworks solo si se va a usar. Guion revisado por lectura, sin prueba integral.
- [x] **Guía 05f en Moodle (30/11):** añadida a «Documentación de la Unidad 03» (491559). Descarga verificada por SHA-256; se conservan las guías 05c y 05d. Los cuadernos 11 y 12 ya estaban publicados y no requieren datasets aparte.
- [ ] **Resto de materiales en Moodle:** cotejar lo necesario para las próximas sesiones y los cuestionarios de UD3; reutilizar antes de crear y completar solo lo que falte.
- [x] **GitHub del alumnado (`c2c120b7`):** publicadas la ruta 05f, la comparativa AutoML (README y script) y los enlaces de navegación de UD3; `mkdocs build --strict` superado. El ejemplo y su README coinciden con los docentes. La ruta 05f remite a Moodle para los cuadernos 10 y 13. No se incluyeron guiones, planificación ni las revisiones locales de los cuadernos.
- [x] **Actualización de GitHub del alumnado (`31ff9d8f`):** publicado el cuaderno 13 sin salidas y el enunciado 10–13 ya distribuido; la ruta 05f enlaza al 13 en el repositorio y sigue remitiendo a Moodle para el 10. Verificados el contenido del cuaderno, la igualdad del enunciado y `mkdocs build --strict`; el 13 se ejecutó sin red con el CSV público. Sin cambios en Moodle.

- [x] Creada en Moodle UD3 «Cuadernos 10–13: ejecución y conclusiones» (504246): un ZIP, sin fecha límite fijada, sin adjuntar CSV. Enunciado `03-machine-learning/03-practicas/entrega-cuadernos-10-13.md`, descarga verificada por SHA-256. Reabierta la configuración: máximo 10 puntos y «Hoja de calificaciones sin conexión» activada. Criterio para nuevas tareas: usar ambos ajustes.
- **Distribución de datos en Moodle:** según indicación docente, los datasets descargables que se puedan redistribuir y se publiquen aparte de las entregas van en **General → Datasets**, accesibles sin desplegar la unidad. No duplicar ni mover archivos ya publicados sin comprobar antes su ubicación y referencias.

- [x] Creada la microdemostración `03-machine-learning/02-ejemplos/13-fuga-de-datos-vuelos.ipynb`, con revelación tras elegir A/B. Ejecutada en `ud2` desde `02-ejemplos` y en carpeta plana con el CSV, sin salidas guardadas. Con el mismo test cronológico (25–31 de enero, 3 686 vuelos), añadir `arr_delay` sube F1 de 0,415 a 0,763 y exactitud equilibrada de 0,619 a 0,880.
- [x] **Estado de Lab1 confirmado el 25/11:** presentado, pero aún sin arranque oficial en clase. Parte del alumnado ya trabaja por su cuenta; no consta hasta dónde ha llegado.
- [x] **Complemento IMDb de Lab1 (30/11):** `03-machine-learning/03-practicas/laboratorios/Lab1/Lab1-IMDb-descargas-y-atribucion.md`, publicado en Moodle UD03 como [archivo independiente](https://educacionadistancia.juntadeandalucia.es/centros/cadiz/mod/resource/view.php?id=509102). Prioriza las descargas, la atribución y los límites de uso, y desaconseja activar la prueba. DOCX de 12 077 B cotejado por SHA-256 (`f5e8ba03…7a10`). El ZIP y la tarea existentes no se modificaron.
- [x] **Ensayo docente de Lab1 (30/11):** cruce real TMDB + OMDb por título con dos páginas de TMDB; 17 filas y 6 columnas, 3 duraciones y 3 notas IMDb ausentes, sin títulos exactos repetidos. Las tres pruebas locales de Lab1 pasan. CSV temporal en `/tmp/opencode/peliculas.uWNcsm/dataset_peliculas.csv`; no sustituye al original ni acredita avance del alumnado. Siguiente paso: comprobar casos sospechosos de homonimia y medir cuántas películas quedan sin emparejar.
- [ ] **Tarea 10–13:** confirmar si se presentó y concretar el plazo. El 13 ya se proyectó; su ejecución individual sigue siendo parte del enunciado existente. No consta un avance de Lab1 posterior a la confirmación del 25/11; el guion 08 queda disponible, no asignado aún a la semana.
- [x] **Moodle:** cuaderno 13 publicado en UD03 → Ejemplos (495027) → `02-ejemplos`. Descarga de 5 966 B verificada por SHA-256 (`b594a2b4…f7dd1a`). Carpeta visible; no se resubió el CSV ni se modificaron otros archivos o actividades.

- [x] **Avance del 24/11:** 05d vista aproximadamente hasta la mitad, con bastantes ausencias por una charla. El diario no fijó ese día el alcance del 09; la ejecución se confirmó el 29/11.
- [x] **Apoyo para la recuperación:** añadido al cuaderno 09 un glosario de columnas y un antes/después con tres horas; validado con `nbformat`, sin tocar código. Creado `03-machine-learning/99-profesor/FAQ_CODIFICACION_ESCALADO_DESBALANCEO.md` como referencia docente.
- [x] Cuadernos autónomos 11 (codificación y escalado) y 12 (desbalanceo) en `03-machine-learning/02-ejemplos/`: ejecutados íntegramente en `ud2` sin avisos, guardados sin salidas y publicados en Moodle junto al 09 actualizado. Descargas comprobadas por SHA-256. FAQ solo docente. Sin entrega nueva.
- [x] **Ampliación del 30/11:** el cuaderno 11 añade un mapa de alternativas de codificación y aclara `TargetEncoder` con los recuentos del ejemplo (media por tejido, suavizado y cálculo fuera de pliegue), sin cambiar el código. Sustituido en Moodle → UD03 → «Notebooks-Ejemplos» → `02-ejemplos`; descarga de 27 439 B verificada por SHA-256 (`169a28f2…215eef`).
- [x] **Cuaderno 12, ampliación didáctica (30/11):** añadido un ejemplo antes del código para explicar submuestreo, sobremuestreo y ponderación. Se distingue la variante habitual de sobremuestreo de la implementación del cuaderno, que muestrea ambas clases con reemplazo. Código intacto. Sustituido en Moodle → UD03 → «Notebooks-Ejemplos» → `02-ejemplos`; descarga de 22 299 B verificada por SHA-256 (`f07b49db…084713`).

- [x] **Guía 05c:** incorporado un apartado de calibración tras las curvas ROC y PR, con ejemplo de vuelos, diagrama de calibración y puntuación de Brier. Fórmula de F1 con nombres completos y distinción entre AP y área trapezoidal de PR. Versión publicada y verificada en Moodle el 24/11.

- [x] **Continuación publicada:** `teacher/main` recibió el material docente en `97723f2`; `origin/main` recibió solo la guía 05c y el cuaderno 09 actualizados más los cuadernos 11/12 (`d09090af`), idénticos a los docentes. Compilación estricta de MkDocs y navegación pública comprobadas; 11/12/13 reejecutados en `ud2`. La 05d ya coincide con la copia pública. El 13 y el FAQ quedan solo en el remoto docente; 05e/10 siguen reservados hasta confirmar el acceso del alumnado a Ames. No se cambió Moodle en esta publicación.
- [x] **Moodle, materiales del 24/11:** añadidos 05d en «Documentación de la Unidad 03» y 09 en «Ejemplos → 02-ejemplos»; ambas descargas coinciden por SHA-256 con los archivos locales. 05c ya coincidía. Los cuadernos 02 y 08 están presentes en versiones anteriores; no se sustituyeron en este cotejo de ausencias.

- [x] **Plan original del 24/11 (120 min, no equivale a lo impartido):** `03-machine-learning/99-profesor/07-GUION_METRICAS_E_INGENIERIA_VUELOS.md` (0–40; guía 05c, 05d de consulta, cuaderno 09 hasta §5) y `03-machine-learning/99-profesor/08-GUION_ARRANQUE_LAB1_PELICULAS.md` (40–120; parejas con el ZIP de Moodle). Selección (05e/10) y ampliación de evaluación fuera de esa sesión; retomar métricas en UD4.
- [x] **Copia de alumnado del 24/11 (`18a6229e`):** guías de métricas e ingeniería (05c/05d) e índice, cuaderno 09 con los CSV de vuelos ya versionados, aclaraciones de los cuadernos 02/08 (sin cambios de código) y las dos guías de Lab1, idénticas al ZIP de Moodle. Excluidos guiones docentes, selección de variables (05e/10), correcciones y archivos de trabajo. Verificados el build estricto del portal, el cuaderno 09 completo sin red y las tres pruebas locales de Lab1. Sin cambios en Moodle.
- [ ] **En Lab1, cuando se retome:** registrar el punto alcanzado por cada pareja. No se crea una entrega nueva.

## Sesión de UD3 del 23/11 — CRISP-DM y creación de datasets

- [x] **Vistos**, según el diario del 23/11, los guiones `04-GUION_CRISP_DM_TITANIC.md`, `05-GUION_CRISP_DM_AMES.md` y `06-GUION_CONSTRUIR_DATASET_VUELOS_METEO.md` (180 min previstos con descansos). Se publicó el cuaderno 08 con sus CSV y se presentó Lab1. No consta la ejecución por parejas. El primer clasificador ya se había presentado; no se da por ejecutado por todo el grupo.
- Cuaderno `03-machine-learning/02-ejemplos/02-bloque2-scikitlearn-modelos-basicos.ipynb` actualizado y ejecutado con `ud3`: 05/05a/05b junto al código, Titanic y Ames en recorridos independientes y con CSV locales. Titanic: referencia 61,5 %, logística 77,1 % en la partición de ejemplo. Ames: MAE de 62 576 a 27 508 USD, diferenciando la ausencia de garaje y la medida desconocida de la fachada. GridSearch queda como ampliación. Películas se reserva al Lab1; no cambia la práctica ya distribuida del primer clasificador.
- **Vuelos y meteorología:** cuaderno `03-machine-learning/02-ejemplos/08-construir-dataset-vuelos-meteo.ipynb` ejecutado con `ud3` con los dos CSV reales, sin llamadas de red. Unión validada: 17 111 vuelos, 1 484 observaciones meteorológicas y 30 vuelos sin correspondencia; exporta CSV y manifiesto sin sobrescribir las entradas. Cuaderno, ambos CSV, fuentes y regeneración en el repositorio del alumnado desde `3b974a00`.
- **Moodle UD3:** publicados como recursos, no como tareas evaluables: Lab1 Películas (498926, visible), Lab2 Meteorológico (498927, oculto) y Lab3 Dataset Propio (498929, oculto). Sin cambios de entregas ni calificador. Evidencia privada en `03-machine-learning/99-profesor/moodle-recursos/evidencias-ud3-labs-20261122.json`.
- [x] **Cuestionarios:** importadas y verificadas 32 preguntas de los cuatro GIFT de `03-machine-learning/04-evaluacion/` en las actividades Moodle ya existentes: CRISP-DM y primeros modelos (499029, 8, visible), Construcción de datasets (499030, 6, visible), scikit-learn (499031, 10, oculto) y cuML (499033, 8, oculto). Se crearon con máximo 0 y se cambiaron a 10 el 30/11, sin cambiar preguntas ni visibilidad. Bank Marketing sigue sin actividad publicada y sus dos entradas mal agrupadas en el banco por defecto siguen pendientes de revisión.
- [x] **Publicación en GitHub del alumnado (23/11, `3b974a00`):** cuadernos CRISP-DM (Titanic/Ames) y vuelos/meteorología con sus dos CSV, guía de AWS Academy y panorama de herramientas de ciencia de datos y ML. No incluye guiones, bancos GIFT, entregas ni correcciones. `mkdocs build --strict` superado y ejemplos verificados con `ud3`.
- **Si se vuelve a practicar Ames:** confirmar el acceso del alumnado al `train.csv` de Kaggle (el cuaderno enlaza la fuente; el CSV no se publica).

## Ampliación de UD3 — ingeniería y selección de características

- [x] Preparadas las guías `03-machine-learning/01-teoria/05d-ingenieria-de-caracteristicas.md` y `05e-seleccion-de-variables.md`, enlazadas desde el índice de teoría con sus cuadernos `09-ingenieria-caracteristicas-vuelos.ipynb` y `10-seleccion-variables-ames.ipynb`. Ambos ejecutados de principio a fin en `ud2` con datos locales, y guardados sin salidas.
- En vuelos, el agrupamiento de destinos se ajusta dentro de cada pliegue y se excluyen los datos posteriores a la salida. El caso con meteorología observada y partición aleatoria es retrospectivo, no una validación operativa. En test: F1 0,364 y exactitud equilibrada 0,626. En Ames, los seis enfoques usan los mismos cinco pliegues: Lasso retuvo 110 de 285 columnas y dio el mejor MAE medio (17 968 USD); en test, 17 554 USD frente a 59 568 de la referencia.
- [x] **Cuaderno 10 en Moodle (25/11):** publicado por indicación docente en UD03 → Ejemplos → `02-ejemplos`. Descarga de 21 983 B verificada por SHA-256 (`2074e893…5368b1`). Incluye enlace a Kaggle e instrucciones para colocar `train.csv` junto al cuaderno; no se publicó el CSV. El 13 ya estaba publicado y se verificó sin duplicarlo.
- [ ] **Selección de variables:** comprobar que el alumnado puede descargar `train.csv` tras aceptar las [reglas de House Prices](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/rules). No redistribuir el CSV de la competición. `origin/main` ya incluye una versión de la guía `05e`; su ampliación y la revisión del cuaderno 10 quedan en el repositorio docente hasta confirmar el acceso. El CSV del 13 sí está en Moodle y se volvió a verificar por SHA-256 el 25/11.
- [x] **Selección de variables, explicación teórica:** ampliadas la guía 05e y las secciones 6–7 del cuaderno 10: cálculo e interpretación del filtro lineal `f_regression`, ranking ilustrativo, y qué es regularizar antes de introducir `alpha`, Lasso (L1), Ridge (L2) y selección. Solo texto; el cuaderno en Moodle sigue en la versión anterior.
- [ ] Más adelante: preparar un ejemplo único que recorra construcción del dataset, ingeniería, selección y evaluación final.
- Grafo de código actualizado con `graphify update .`; la verificación de los cuadernos se hizo por ejecución, no mediante el grafo.

## Cursos de AWS Academy para el alumnado — 2026-11-22

- [x] Creado `00-recursos-comunes/CURSOS-AWS-ACADEMY-ALUMNADO.md`: documento para el alumnado con la invitación (Canvas/Instructure, revisar spam, app *Canvas Student*), el Learner Lab como entorno libre y el curso principal del módulo (Machine Learning Foundations), con los opcionales en una línea cada uno.
- Equivalentes: `SBD/00-recursos-comunes/CURSOS-AWS-ACADEMY-ALUMNADO.md` (Data Engineering) y `DWES/00-recursos-comunes/CURSOS-AWS-ACADEMY-ALUMNADO.md` (Cloud Developing).
- Decisión: al alumnado se le apunta al **Learner Lab + un curso troncal por módulo**; el resto solo si lo piden.
- Pendiente: enviar las invitaciones. Recordar que las de cuentas suspendidas se rechazaron y hay que reenviarlas.

## Bóveda del día a día y sincronización — 2026-11-22

- [x] `AGENTS.md` del repositorio: sección «Día a día (bóveda compartida)» que obliga a leer `../00-dia-a-dia/` al empezar la sesión, con el aviso de que esa carpeta va por **Syncthing** (tres equipos, conflictos) y que manda `HORIZONTE.md` si hay contradicción. El mismo bloque está en `SBD/AGENTS.md` y en `DWES/AGENTS.md` (creado ahora: el módulo no tenía).
- [x] `00-dia-a-dia/README.md`: sección «Nota para el agente» con las reglas de escritura en carpeta sincronizada.
- Pendiente: portátil del instituto (`INSTALAR-SYNCTHING-PORTATIL.sh`) y excluir `00-dia-a-dia` de Unison en los dos equipos.

## Guía nube/local y cursos de AWS Academy — 2026-11-21

- [x] Creado `00-planificación/GUIA_NUBE-LOCAL-Y-CURSOS-AWS-ACADEMY.md`: equivalencias entre servicios de AWS y herramientas locales (con enlaces y con lo que se pierde en cada caso), convención de marcado `[NUBE]` / `[AMBOS]` / `[LOCAL]` para guiones y prácticas, y cursos recomendados de AWS Academy para PIA (Machine Learning Foundations como troncal, Generative AI Foundations, NLP) y para SBD (Data Engineering y Cloud Data Pipeline Builder).
- Copia espejo en `SBD/00-planificacion/`: si se modifica una, hay que copiar a la otra.
- [x] **Decisión:** Azure queda descartado para prácticas de aula; no hay equivalente usable a AWS Academy Learner Lab y las licencias por *partner* no se han podido activar en ningún intento.
- [x] Creado `00-planificación/REUTILIZACION_MATERIAL_25-26_UD5.md`: inventario valorado de UD5 (33 ficheros ya copiados en `05-cloud-mlops/`, idénticos a 25-26), con dependencia de nube, recomendación por fichero y los restos de la carpeta antigua `UD5/` (dos cuestionarios `.gift`, notebooks de Hopsworks). Equivalente de SBD: `SBD/00-planificacion/REUTILIZACION_MATERIAL_25-26_UD2.md`.
- **Decisión confirmada:** la convención `[NUBE]`/`[AMBOS]`/`[LOCAL]` se aplica **solo a los guiones nuevos**, no se reescribe lo ya impartido.
- [x] Creado `HORIZONTE.md` en la raíz del módulo (equivalente en `SBD/HORIZONTE.md`): vista rápida de visto / inmediato / más tarde, con enlaces relativos a cada material y a las reformas pendientes de UD5. Es un índice de consulta rápida, no sustituye a esta hoja de ruta.
- Pendiente: al desarrollar UD5, usar el inventario como punto de partida y resolver los duplicados señalados (`chuleta_contenedores.md` es C++, no Docker).

## Consolidación y publicación selectiva — 2026-11-17

- [x] **Lab1 adaptado a entornos propios y publicado (23/11):** `CreacionDataset.md` y el `README` del proyecto dejan de exigir el entorno Pixi `ud3-datasets`; ahora explican cómo crear un entorno con `venv` (o conda/uv) e instalar `pandas`, `requests` y `python-dotenv`, ejecutar con `PYTHONPATH=src python -m mi_dataset_peliculas.build_dataset` y usar `cuDF` solo como ampliación opcional. El ZIP de Moodle se rehízo con la guía, la plantilla de entrega y el proyecto sin `.env` ni CSV generados; subido a «Lab1 – Dataset de Películas» (498926, revisión content/2, 11 585 B, SHA-256 `c63f192f…27f7ad` verificado tras descargarlo). `mi_dataset_peliculas.zip` antiguo queda como histórico local; `Lab2` y `Lab3` siguen con instrucciones de Pixi.

- [x] **Ejemplo de vuelos y meteorología publicado (23/11):** subidos a «Ejemplos» → `02-ejemplos` el cuaderno `08-construir-dataset-vuelos-meteo.ipynb` y la subcarpeta nueva `datos-vuelos-meteo/` con los dos CSV, el `README.md` de procedencia y `extract.R`. Verificados los cinco archivos descargándolos de Moodle y comparando SHA-256 (cuaderno `6b19e0af…`, vuelos `978cee11…`, meteo `29dd07ae…`, README `947aa81d…`, extract `0d6ae788…`). El cuaderno incorpora al principio una tabla con las columnas de las dos fuentes, sus unidades y el aviso de husos horarios: `hour` va en hora local y `time_hour` en UTC, comprobado fila a fila. `02-ejemplos.zip` sigue desactualizado.

- [x] **Medidas de error de UD3 (23/11):** no existía documento propio de la unidad para clasificación y regresión. Se revisó `02-tratamiento-datos/90-archivo/ud3-content/01-UD3-s07-Modelado-Entrenamiento_EvaluacionML.md` (tablas útiles, pero archiva el error de acotar R² a [0,1]) y las guías de `04-deep-learning/01-teoria/03-metricas-evaluacion/` (extensas y orientadas a PyTorch/Keras). Creado `03-machine-learning/01-teoria/05c-medidas-de-error.md`: matriz de confusión, exactitud, precisión, exhaustividad, F1, umbral, MAE/MSE/RMSE/R²/MAPE, código mínimo verificado con scikit-learn 1.9.1 en `ud2` y lista de errores frecuentes. Añadido al índice `01-teoria/README.md`, que tampoco listaba `05b`. **Publicado en Moodle el 23/11:** curso PIA 930, sección UD03, recurso «Documentación de la Unidad 03» (carpeta id=491559), junto a `05b-primeros-clasificadores.md`. Archivo subido con 7323 bytes y SHA-256 `8f41e48e93f98eed901f9743720368eb1391ff6a8a5bf40e96f0e70eb1017f28` verificado. Accesible desde pluginfile.php/856378/mod_folder/content/0/05c-medidas-de-error.md?forcedownload=1. **Ampliación del 23/11 (no publicada aún):** el documento crece a 263 líneas y 12 727 B (SHA-256 `3a8cb267…11bd85`) con nomenclatura accuracy/exactitud frente a precisión, exhaustividad/sensibilidad, especificidad, exactitud equilibrada, promedios macro/micro/weighted, curvas ROC y precisión-exhaustividad con sus áreas (AUC y AP), el compromiso entre precisión y exhaustividad, análisis de residuos y un protocolo de evaluación completo (reserva de test, validación cruzada y variantes GroupKFold/TimeSeriesSplit, validación anidada, comparación con la base, curvas de aprendizaje). Sustituida en Moodle el mismo día: 12 727 B y SHA-256 `3a8cb267…11bd85` verificados tras descargarla.

- [x] **Añadidas celdas markdown explicativas de la API de scikit-learn**: se han insertado 12 nuevas celdas markdown con estructura `### 🔧 Comandos de este bloque` inmediatamente antes de cada celda de código en `03-machine-learning/02-ejemplos/02-bloque2-scikitlearn-modelos-basicos.ipynb`. Cada celda explica las funciones/clases usadas, sus parámetros clave y errores típicos sin modificar el código existente. Se incluyen menciones a equivalencias en cuML en 2-3 bloques. El notebook (36 celdas) valida con `nbformat.validate` y mantiene todas las celdas de código idénticas a `HEAD`.
- [x] **Cierre del 18/11:** publicación Moodle verificada, checklist y guion actualizados; piloto privado documentado con las evidencias de la operación. Los 15 archivos estudiantiles publicados en `d66ec816` siguen idénticos a `origin/main`: no hay novedades públicas en este turno y no se publican scripts/evidencias docentes. Queda registrar ejecución real del alumnado y comprobar sus entornos, no subir otra vez el ZIP.
- [x] Trabajo del instituto y ajustes de guiones/ML consolidados y subidos a `teacher/main` en `bc142669`, preservando archivos ajenos.
- [x] Publicación estudiantil subida a `origin/main` en `d66ec816`: 15 archivos, con FAQ de pandas, enlace Titanic corregido del ejercicio de visualización, documentación inicial de ML/datasets, ejemplo de modelos corregido, primer clasificador y CSV original, versión estudiantil del apéndice de grafos con su ficha y manifiesto/lock de entorno.
- [x] LEEME sin logística docente y ZIP local regenerado con sus cuatro fuentes. Recorrido autónomo reejecutado; estructura/sintaxis de notebooks revisados, enlaces de los recursos seleccionados, build estricto de la copia pública y diff-check correctos. Los 15 archivos coinciden con el docente.
- [x] **Moodle comprobado y actualizado (18/11):** curso PIA 930, tarea existente «Primer clasificador: Titanic» (492248). ZIP actualizado en sus adjuntos conservando la configuración; descarga posterior con SHA-256 idéntico al local y cuatro archivos verificados. FAQ (493228) ya disponible y fuentes coincidentes; manuales Pixi/Conda en «Entornos Python» (455701) idénticos a los locales. Sin duplicar recursos, crear tareas ni operaciones de calificación. Evidencias privadas en `03-machine-learning/99-profesor/moodle-recursos/evidencias-20261118T001842Z/`. Esto no acredita ejecución por el alumnado.
- No se incluyen en alumnado guiones, copias ejecutadas docentes, correcciones individuales, hoja de ruta, grafo ni cambios de la actividad de motores ya finalizada. La skill global vive fuera del repositorio PIA.

## Criterio para futuros guiones — 2026-11-18

- **Decisión docente:** los próximos guiones deben ser más pequeños, centrados en un solo tema, más compactos, dinámicos y ligeros. Un guion largo con varios bloques (FAQ + entornos + práctica + demo + teoría + cierre) dificulta saber qué se ha visto y qué falta.
- **Ventaja buscada:** al ser guiones de un tema, se pueden reordenar si la clase lo requiere. La excepción es cuando uno es continuación directa de otro (por ejemplo, secciones 3–4 de un mismo cuaderno respecto de 1–2); en ese caso el orden se mantiene, pero el control del avance sigue siendo más fino.
- **Implicación práctica:** registrar por guion qué queda hecho y qué no, en lugar de una única entrada de sesión de 2–3 h. Al dividir, repetir solo el mínimo contexto necesario para que cada guion se lea de forma autónoma.
- **Navegación entre guiones en MarkText:** los enlaces se abren con **Ctrl+clic** sobre el texto (el popover de hover falla con enlaces apilados, bug #5313, corregido solo en `develop`). Por eso un `00-COMUN_UD3.md` y un índice con enlaces relativos son viables, pero enlazando solo `.md`; notebooks, ZIP y CSV se dejan como ruta en texto para no salir del editor.
- **Alcance confirmado el 19/11:** aplicar este formato a los guiones nuevos y a los existentes que todavía no se hayan usado. Los ya impartidos se conservan; no dividirlos ni rehacerlos por esta decisión. Confirmar el estado de uso antes de adaptar uno existente.
- [x] **Trabajo traído del instituto (19/11):** FAQ y decisiones de planificación consolidados y subidos al docente en `75d56da6`. El contenido de las celdas del FAQ coincide con lo publicado en `origin/main` (`d66ec816`); sin novedades didácticas que trasladar al alumnado. Se conservan las salidas de clase solo en docente, sin redistribuirlas.

> **Protección de datos:** esta hoja está versionada y no debe contener nombres, correos, identificadores Moodle ni notas individuales de alumnado. Esos datos permanecen exclusivamente en carpetas `99-profesor/` ignoradas por Git. No se publican en GitHub ni en servicios no controlados.
>
> **Decisión 09/11/2026:** se conserva por ahora el historial docente existente con el commit `0eea2ba8`; no se reescribe ni se hace *force-push*. Si se considera necesario, se abordará de forma coordinada. El repo público `origin/main` no contiene identificadores.

## IA para corregir errores en notebooks — 2026-11-09

- [x] Activado el chat en línea con agente para notebooks mediante `inlineChat.enableV2` y `inlineChat.notebookAgent` en `.vscode/settings.json`.
- **Uso:** con el notebook abierto, enfocar la celda y pulsar `Ctrl+I` para pedir que diagnostique o corrija el error; revisar la propuesta antes de aceptarla. También se puede adjuntar la salida de error al Chat.
- **Requisito:** tener habilitadas las extensiones Jupyter y GitHub Copilot e iniciar sesión en Copilot. La IA no ejecuta ni acepta cambios sin la intervención del usuario.

## Entrada a UD3: revisión rápida y frontera con UD2 — 2026-11-09

- [x] Acordado el reparto inmediato: hoy mayormente pandas, Seaborn, Plotly y EDA; solo apertura breve de UD3 con `05a` si da tiempo. Mañana se inicia la práctica de ML en su unidad. Creada `03-machine-learning/99-profesor/00-CHECKLIST_ENTRADA_UD3.md`, con orden, cambios imprescindibles y bloque posterior; guion 04 de UD2 remite expresamente a esa transición.
- [x] Detectada otra corrección prioritaria para preparar el enlace: la teoría `02-tratamiento-datos/01-teoria/05-preparacion-datos-ml.md` deja la partición al final después de escalar/codificar. Usar hoy el orden anti-fuga de la guía 05 de UD3; queda pendiente corregir el documento antiguo, sin confundirlo con material ya saneado.
- [x] **Decisión docente:** si se empieza scikit-learn, se hace dentro de `03-machine-learning`, no como prolongación de UD2. UD2 cierra visualización y EDA; el pipeline/preprocesado con scikit-learn se retoma como entrada de UD3. La parte opcional de sklearn del cuaderno Titanic de UD2 queda como material reutilizable pendiente de encaje, no como otra tarea que activar allí.
- [x] Revisados README, índice/introducción, preparación de datos, CRISP-DM, notebook `02-bloque2-scikitlearn-modelos-basicos.ipynb` y entrada de las prácticas de Titanic. Hay material suficiente para reutilizar, pero la introducción teórica empieza por la comparación con GPU y no es la mejor apertura para quienes empiezan ML; priorizar problema → X/y → split → preprocesado → fit/predict → evaluación, en CPU.
- [x] Detectados puntos concretos antes de ejecutar todo el notebook 02: Titanic usa descarga de Seaborn; Ames descarga de OpenML; `GridSearchCV(RandomForestClassifier())` aparece tras sobrescribir `X_train`/`y_train` con regresión y recibiría precios continuos como clases. El entorno `ud3` declara sklearn/Matplotlib/XGBoost, pero no Seaborn, que el notebook importa. La guía 05 parte de `datos/titanic_limpio.parquet`, un artefacto que no se debe presumir generado.
- [x] Hay CSV Titanic locales con el esquema esperado en `03-machine-learning/05-recursos/datos/`, pero no están versionados actualmente. El material de prácticas incorpora Polars y más pasos: no presentarlo como primer ejercicio sin seleccionar el tramo inicial.
- [x] Entrada corta CPU preparada y ensayada el 16/11 en práctica autónoma con CSV, pipeline y base; GridSearch histórico corregido/ensayado aparte. ZIP disponible y actualizado en Moodle el 18/11. Pendientes reales: comprobar entorno/avance del alumnado y revisar el resto del notebook 02 histórico, no validado completo.
- **Siguiente paso:** abrir CRISP-DM y la guía 05 para contextualizar, preparar el primer recorrido supervisado en UD3 y mantener CuML/GPU, AutoML y búsquedas de hiperparámetros para después.
- **Nota para el trabajo posterior de UD3:** considerar SuperGradients (biblioteca de entrenamiento basada en PyTorch, centrada en visión artificial) cuando se llegue al tema de visión. El profesor quiere revisar a continuación una posible reorganización de la teoría de UD3; falta recoger su propuesta antes de decidir cambios.
- **Auditoría y versión para alumnado (16/11):** `03-machine-learning/01-teoria/apendice-dataset-grafos.md` mezcla explicación y consultas con logística docente; se creó `03-practicas/actividades/grafo-peliculas/apendice-alumnado.md`, centrado en conceptos, uso del fixture, Cypher y la mini-tarea. Esta última ahora enlaza la versión estudiantil. En la misma actividad, `grafo-peliculas/README.md` es un kit docente y `demo-profesor.md` un guion; no distribuir. Paquete estudiantil recomendado: apéndice, `mini-tarea-alumnado.md`, fixture y los cuatro scripts Cypher 00–03; excluir README docente, demo y solución 04. Otros materiales a separar o revisar antes de distribuir: `03-practicas/01-primer-clasificador-LEEME.md` (incluye una sección «Para el profesor: distribución»); `03-practicas/midterm-capstone/Peliculas/00-CapstonePeliculas-Profe.md` (borrador/guion docente, no entregar); `03-practicas/actividades/house-prices-kaggle/README.md` (mixto/histórico). Los documentos `00-CapstonePeliculas.md`, tarea07 y Lab3 sí están redactados para alumnado, aunque hay que comprobar que el paquete/contexto corresponda a la tarea concreta. Pendiente: revisar/limpiar los documentos mixtos y validar el paquete de grafos antes de subirlo a Moodle.
- **Auditoría específica de `03-machine-learning/01-teoria/` (16/11):** no subir la carpeta completa como documentación de estudio. Para el recorrido actual, los documentos más aprovechables para alumnado son `05a-marco-crisp-dm.md` → `05-preparacion-datos-ml.md` → `05b-primeros-clasificadores.md`; `README.md` propone primero `00–04` y deja `05/05a` después, por lo que sirve de índice de materiales, no de secuencia didáctica actual. `00-indice-ml-scikit-cuml.md` es referencia de navegación; `01–04` son capítulos amplios de scikit-learn/CuML/RAPIDS y GPU para referencia avanzada/docente. `06-guia-creacion-datasets-propios.md` se revisó y reescribió como guía estudiantil enfocada en definición, fuentes, procedencia, calidad, esquema y almacenamiento; puede integrarse después del primer recorrido, enlazando 05a/05. `08`, `09` y `11` siguen necesitando edición antes de darlos como teoría; `07` es un catálogo de fuentes fechado y requiere actualización/contexto; `10` depende del repositorio y de manuales/entornos Pixi. El apéndice antiguo de grafos es docente/operativo; la versión de alumnado está en `03-practicas/actividades/grafo-peliculas/apendice-alumnado.md`. Para este curso, seguir el guion; depurar la selección de estudio y corregir el orden del índice para el curso próximo.
- **Diagnóstico docente sobre la secuencia de UD3:** la numeración/orden visual actual no acompaña bien el recorrido didáctico: marco CRISP-DM y preparación de datos → primeros clasificadores mediante la primera tarea → herramientas y contenidos posteriores (scikit-learn/cuML). Para el curso actual se seguirá el guion, que ya ordena razonablemente la sesión y no depende del número de los documentos. **Para el curso que viene es obligatorio revisar y alinear la numeración, el orden de la teoría y el guion**, facilitando encontrar visualmente el punto del itinerario. No renumerar ahora de forma apresurada ni cambiar materiales hasta concretar la propuesta docente.
- **Revisión de `03-machine-learning/02-ejemplos/` para Moodle (16/11):** para la sesión/guion actual, subir solo `02-bloque2-scikitlearn-modelos-basicos.ipynb`; sus ejemplos Titanic/Ames necesitan acceso a red o caché, mientras que la sección GridSearch con Wine es autónoma. No añadir más ejemplos por ahora: `01` necesita `weather.csv` ausente; `03` requiere PyCaret; `04` GPU/CuML; `05` cuenta, credenciales y `dataset_meteo.csv`; `06` y `07` forman una cadena de clima/API no autocontenida (07 además usa el placeholder `uvicorn nombre_modulo:app`); FastAPI/Streamlit necesitan un modelo generado que no se incluye; FLAML es experimental y el ejemplo de grafo requiere Neo4j/Pixi. No se modificaron estos ejemplos.

## Revisión final de la sesión Titanic — 2026-11-09

- [x] **Sincronización solicitada tras la comprobación:** verificados por contenido los ocho recursos públicos esenciales (cuaderno, entrega, Titanic, manifiesto, lock, README de UD2, guía de inicio y guía 10a): ya coinciden exactamente con `origin/main` (`ef0f9163`), sin archivos ausentes ni nueva publicación necesaria. El cierre docente reúne la corrección de la nota de datos del guion, esta hoja de ruta sin identidades individuales y el grafo actualizado. El documento suelto de herramientas sigue pendiente de ubicación, fuera de esta publicación; los datos individuales de corrección permanecen en las carpetas privadas ignoradas.
- [x] **Comprobación de disponibilidad tras la publicación:** fetch de ambos remotos; rama docente sincronizada con `teacher/main` (`a18b5361`) y alumnado en `ef0f9163`. Verificados seis recursos locales, entorno `ud2`, nbformat (19 celdas), Titanic 891×12/714 puntos representables y horario continuo 0–180. Cuaderno, ficha, Titanic y configuración de entorno coinciden con los publicados en `origin/main`. Corregida la nota obsoleta del guion que todavía decía que Titanic no estaba versionado. No se han contactado ni modificado recursos de Moodle en esta comprobación.
- [x] Revisados y alineados guion 04 (renombrado a `04-GUION_SESION_SEABORN_PLOTLY_EDA_3H.md`), `03-practicas/04_sesion_titanic.ipynb`, `entrega-titanic.md` y solución privada. El lunes se usa el horario completo 0–180 del §5b, no la concatenación del horario de 2 h con otra hora: dos demos principales de 18/15 min, prácticas de 37/25, EDA en parejas, dos descansos y ML opcional con encuadre de 7 min. Evitada la acumulación de explicaciones y los cierres duplicados.
- [x] Las demos del profesor reutilizan Penguins local/`11a-penguins-seaborn.ipynb` como referencia y el alumnado aplica las técnicas a Titanic. La base exigida es Seaborn/Plotly/EDA; ML queda como ampliación guiada si se llega. Añadida plantilla para completar columnas en vez de exigir de golpe las APIs de preprocesado; instrucciones de entrega y registro admiten apartados pendientes.
- [x] Corregidos detalles de representación: `errorbar=None` explícito en tasas, mismo `hue_order` para conservar colores entre recuentos y medias, color Plotly categórico, tarifa en libras, 714 puntos Age–Fare disponibles de 891 registros. Se distingue asociación de causalidad y no se afirma un sesgo concreto sin evidencia.
- [x] Carga de datos probada desde raíz, UD2, prácticas y carpeta plana de Moodle; mensaje útil si falta CSV. El HTML se comprueba por contenido/ausencia de scripts externos, no por un umbral de tamaño. Incluido registro real de hover/leyenda/zoom.
- [x] Solución y plantilla ejecutadas con `ud2`: split 712/179, 12 columnas, matrices finitas, objetivos original/duplicado fuera de X, índices disjuntos y medianas aprendidas solo con train. Advertido que el EDA global previo es descriptivo y que una evaluación independiente requeriría reservar test antes de explorar/decidir.
- [x] Paneles Seaborn inspeccionados y colores contrastados. HTML probado en navegador con HTTPS externo bloqueado: 714 puntos, ocultar grupo No (290 visibles), restaurar 714, hover y zoom/restauración. Horarios continuos 0–120/0–180, enlaces locales, nbformat y `mkdocs build --strict` correctos. Grafo actualizado solo AST: 4106 nodos/5399 aristas, backup `graphify-out/2026-11-09/`; sin nueva extracción semántica.
- [ ] **Antes de impartir:** confirmar visibilidad en Moodle de `04_sesion_titanic.ipynb`, `entrega-titanic.md` y **`titanic.csv`** para quien no trabaje con el repositorio completo. Titanic ya está publicado en `origin/main`; Penguins solo se necesita para las demos y está en el docente. Revisar tarea Matplotlib existente sin duplicarla y preparar/verificar tarea Titanic sin nota numérica, permitiendo continuar y un ZIP con HTML de varios MB. La publicación GitHub está hecha; no se confirma Moodle sin consulta o confirmación específica.
- [x] **Publicación:** `teacher/main` en `0eea2ba8` (material docente, entorno `ud2`, notebooks, presentaciones y hoja de ruta) y `origin/main` en `ef0f9163` (13 archivos: cuaderno y ficha Titanic, `titanic.csv`, README, guía de inicio, guía 10a, `pixi.toml`/`pixi.lock` y explicaciones de notebooks 07/08/10/11/12). No se publican guion, soluciones, presentaciones, ESTADO, grafo, `11a-penguins` ni `penguins.csv`.
- **Siguiente paso:** confirmar Moodle, impartir el §5b y registrar el último apartado real; no dar por terminado ML ni saltar automáticamente a alternativas si faltan gráficos o EDA. La preparación está publicada en GitHub; los ajustes documentales de esta comprobación corresponden al cierre autorizado del repositorio docente, sin cambios nuevos en los materiales públicos.

## Corrección de tareas de UD1 — 2026-11-08

- [x] Localizado y consultado el procedimiento privado de automatización de Moodle de DWES; acceso de lectura comprobado a PIA, curso **930**. Las cinco actividades de UD1 son `404688` (Python básico), `404698` (POO), `404707` (NumPy), `404710` (EDA NumPy) y `449359` (comparativa). Las cinco muestran acciones de descarga e importación de hoja offline.
- [x] Leída la skill `/home/jmsa/.codex/skills/correccion-tareas/SKILL.md` y sus cuatro referencias: roles, comprobaciones, formatos y política de puntuación. Es adecuada como base: conservar originales, identificar por IDs, justificar por evidencias, separar propuesta/validación y feedback público/observaciones privadas. No figura en el catálogo de skills de esta sesión de OpenCode; se aplica mediante lectura directa, sin modificar la configuración compartida.
- **Decisión docente:** empezar por las entregas sin corregir de esas cinco actividades; UD2 después. Descargar y comprobar importador y máximo **10**. Si falta importador o el máximo es 100, avisar y esperar el cambio del profesor. Corregir localmente, sin enviar notas, comentarios ni cambios a Moodle.
- [x] Descargadas las cinco hojas offline actuales (`originales/hoja-actual-20261108.csv`), enunciados/adjuntos (`originales/consulta-20261108/`) y capturas independientes de las cinco tareas. Verificados originales: Python básico 26 archivos/20 participantes con archivos; POO 19/19; NumPy 19/19; EDA 25/19; comparativa 19/19. Las descargas fallidas parciales se conservan como tales; usar exclusivamente inventarios `descarga_completada`.
- [x] Python básico y POO ya tienen **19 calificaciones publicadas cada una** y sus notas/feedback coinciden exactamente con los CSV corregidos locales del 25/10. Las otras tres tareas no tienen notas. **Las cinco hojas tienen máximo 10 en sus 20 filas** y permiten consultar el formulario de importación offline.
- [x] Contrastadas y revisadas las dos entregas actualizadas de una misma persona en básico y POO, sin repetir la corrección del resto: propuestas **9,0** y **8,7** frente a 8,4 y 7,4 publicadas. Ejecutadas aisladamente sin red; en POO persisten llamadas obsoletas a `__rep__` en c8/c10, tratadas como una única causa. Propuestas pendientes, notas publicadas intactas. Informes/JSON en `resultados/2026-11-08-revision/` y copias/comandos en `trabajo/revision-2026-11-08/` de ambas tareas.
- [x] En básico, una entrega sigue aportando los mismos cuadernos del 25/10 y falta el cuaderno de prácticas solicitado; conserva ausencia de nota y feedback previo, sin propuesta nueva ni cero. En POO otra persona no tiene entrega. Verificada conservación de 137 archivos previos de básico y 104 de POO.
- [x] Completada la corrección local de **19 entregas de NumPy, 19 de EDA NumPy y 19 de comparativa** siguiendo los roles de la skill: rúbrica/evidencias individuales, inventarios y correspondencias explícitas por correo único exacto, propuestas JSON y CSV de informe local, feedback separado y comprobaciones de integridad. Resultados en `resultados/2026-11-08-r01/` dentro de cada actividad y copias/registros en `trabajo/correccion-2026-11-08/`. **Todas las propuestas siguen pendientes de validación**, sin CSV importable con notas nuevas y sin publicación en Moodle.
- [x] NumPy: 18 ejercicios por entrega (342 valoraciones), ejecución aislada sin red ni instalaciones y revisión de código/salidas; pesos base UD1 40/25/20/15 con concreción provisional. **Alcance confirmado por el profesor:** todo ejercicio no marcado expresamente como opcional es obligatorio. Puede darse por cubierto un ejercicio anterior ausente si una resolución posterior más compleja demuestra las competencias que exigía; registrar la correspondencia concreta y no inferir cobertura por dificultad genérica. Revisar especialmente ejercicios sin fuente, errores propios y salidas guardadas obsoletas. Una ausencia sin cero automático. Integridad de 46 archivos fuente verificada.
- [x] EDA: contrastados los dos adjuntos reales, revisados 28 documentos de 19 entregas y ejecutados con aislamiento; pesos base 40/25/20/15 con concreción provisional. **Decisión docente definitiva:** son obligatorios **los dos cuadernos** (empleados y edificios); el profesor rectificó su primera impresión y no queda nada por identificar. Una ausencia sin cero. Integridad de 53 archivos fuente verificada.
- [x] Recalibradas las 19 propuestas de EDA en `UD1-eda-numpy/resultados/2026-11-08-r02/` (r01 conservada byte a byte): 50 % por contexto con rúbrica 40/25/20/15 dentro de cada uno, reparto provisional pendiente de aprobación. Cálculo exacto sin redondeos intermedios y redondeo final HALF_UP a dos decimales. 9 entregas tienen ambos contextos, 9 carecen de edificios y 1 de empleados; 14 propuestas cambian respecto a r01 y 10 quedan por debajo de 5 (4,49–4,96). El contexto ausente puntúa cero en sus criterios sin convertirse en ausencia completa; los aciertos de un dataset no cubren respuestas del otro. Media r02: 7,06. Generador `recalibrar_r02.py`, comparativa r01→r02, 19 JSON por contexto, feedback actualizado con avisos de cuaderno faltante y verificación de 212 archivos previos intactos. Sin reejecutar entregas; la publicación posterior de feedback se registra en la entrada siguiente.
- [x] Índices globales consolidados con EDA r02 y NumPy r02: la cifra sigue siendo **58 propuestas numéricas** (no se añade lote nuevo); `RESUMEN_CORRECCION_UD1_2026-11-08.md`, `RESUMEN_PROPUESTAS_UD1_2026-11-08.csv` y `VERIFICACION_CONSOLIDACION_UD1_2026-11-08.json` reflejan los informes vigentes r02 de NumPy y EDA.
- [x] **Política de entrega tardía:** el alumnado con un cuaderno pendiente todavía puede entregarlo; fuera de plazo se aplica la penalización gradual de las normas comunes (5 % de la calificación obtenida por cada periodo de 24 h iniciado, máximo 35 %). Las propuestas de esas personas quedan **provisionales** hasta la posible reentrega. Documento `UD1-eda-numpy/resultados/2026-11-08-r02/politica-entrega-tardia-y-feedback.md`.
- [x] **Feedback publicado en Moodle (solo comentarios, sin notas):** tarea `404710`, 09/11/2026. Verificado tras nueva descarga: **0 calificaciones modificadas y 10 comentarios** publicados. Nueve avisos por falta del cuaderno de edificios y uno por falta del de empleados; todos indican que aún pueden entregar y la penalización por retraso. Propuestas numéricas sin publicar ni validar. Evidencias en `UD1-eda-numpy/subidas-moodle/fase-feedback-20261109/subidas-moodle/20261109T011254275680Z/` y registro `publicacion-feedback-moodle-20261109.md`. Se usó `--permitir-fechas-internas` porque la vista previa inicial omitía filas sin registro de calificación, tras comprobar que notas y feedback seguían intactos.
- [ ] Recalcular, cuando el profesor lo indique, las propuestas de quienes reentreguen el cuaderno pendiente, aplicando la penalización por retraso correspondiente; después validar las notas definitivas. No publicar notas automáticamente.
- [x] Comparativa: aplicada la rúbrica publicada de cuatro criterios al 25 %, con lectura individual y contraste visual de PDF cuando la extracción no recoge imágenes/tablas. El notebook R es referencia, no la comparativa pedida. Una entrega contiene solo la práctica R: **sin nota por posible entrega errónea**, por decisión docente del 08/11 (empezó tarde y puede haberse equivocado). Retirado el cero provisional, incluidos los criterios; aviso local preparado y pendiente de aclaración o reentrega. Otra persona no tiene entrega, sin propuesta. Integridad de 47 archivos fuente verificada.
- [x] Consolidación local actualizada tras la decisión sobre esa entrega: **58 propuestas numéricas pendientes** (56 primeras correcciones y dos revisiones puntuales), 20 personas y 100 filas actividad/persona en informe local. Índice con tabla completa y enlaces a los cinco informes: `01-fundamentos-python/99-profesor/00-entregas-y-correcciones/RESUMEN_CORRECCION_UD1_2026-11-08.md`; informe tabular `RESUMEN_PROPUESTAS_UD1_2026-11-08.csv` y comprobación `VERIFICACION_CONSOLIDACION_UD1_2026-11-08.json`, en la misma carpeta. JSON, resumen, feedback, informe y generador de comparativa actualizados para mantener sin nota la posible entrega errónea. Verificados IDs, conteos, rango 0–10, máximos 10 y notas validadas vacías. Este CSV es solo un informe, no una hoja importable. Moodle queda intacto en notas; el feedback de EDA publicado después consta en su entrada.
- [x] Ejecutado `graphify update .` tras los scripts de preparación/corrección y el ajuste del generador para la posible entrega errónea sin nota: 4099 nodos, 5393 aristas y 463 comunidades; actualización AST y copia automática en `graphify-out/2026-11-08/`. Las etiquetas de comunidades necesitan actualización si se desea regeneración semántica; no afecta a las evidencias de corrección.
- [x] Resuelta la duda de obligatoriedad de NumPy: todos los ejercicios sin marca opcional son obligatorios, con posible cobertura por evidencias posteriores más complejas.
- [x] Revisadas las siete entregas de NumPy con huecos/respuestas ajenas aplicando la cobertura posterior. Nueva revisión vigente `UD1-ejercicios-numpy/resultados/2026-11-08-r02/`, con r01 conservada íntegra: una entrega pasa de **7,45 a propuesta 8,40**; E3 se acredita por E16 (cuadrado vectorizado) y E5 por E11/E15 (creación/asignación por subregiones y damero). Se dispensa repetir los datos/dimensiones de E5, sin afirmar que entregó su borde literal. E1/E2/E4 de esa entrega siguen sin acreditar diagonal/desviación/z-score. Las otras 18 propuestas no cambian. Auditoría completa en `revision-cobertura-docente.md`, evidencias posteriores con celdas/hashes en los JSON; verificación de 342 valoraciones, 46 fuentes intactas y notas pendientes superada.
- [x] Recalibradas las 19 propuestas de EDA exigiendo ambos cuadernos, conservando r01 como histórico e indicando por alumno cuáles se entregaron y qué evidencia falta. (Detalle en las entradas anteriores de este bloque; la tabla completa está en `UD1-eda-numpy/resultados/2026-11-08-r02/comparativa-r01-r02.md`.)
- [ ] Resolver con el profesor la concreción de rúbrica de NumPy/EDA (40/25/20/15 y reparto 50/50 de EDA, ambos provisionales) y validar sus propuestas tras los ajustes r02. Resolver incidencias y validar o ajustar también las dos propuestas de revisión; solicitar a la persona con el cuaderno incorrecto la reentrega correcta. No publicar automáticamente.
- **Rutas:** `01-fundamentos-python/99-profesor/00-entregas-y-correcciones/` (resumen y cinco actividades), `graphify-out/` y esta hoja de ruta. Siguiente paso: revisar el resumen con el profesor y confirmar rúbrica/alcance de NumPy y EDA antes de validar propuestas. La corrección solicitada queda local y Moodle intacto; UD2 se abordará después.

## PDF de las presentaciones del piloto — 2026-11-03

- [x] Generados localmente `02-tratamiento-datos/99-profesor/presentaciones/01-elegir-grafico.pdf` y `02-construir-comunicar.pdf` desde sus fuentes Markdown mediante Marp CLI 4.5.1. Los PDF están ignorados por Git y quedan solo en este equipo; se conservaron los archivos preexistentes.
- [x] Validados ambos PDF con `pdfinfo` (10 páginas cada uno), extracción de texto con `pdftotext` y comprobación de apertura/renderizado con `qpdf --check`/`pdftoppm`.
- Siguiente paso: ninguno para esta generación; la activación o distribución en Moodle sigue siendo una decisión docente aparte.

## Horario semanal confirmado — 2026-11-08

- [x] **Lunes: sesiones de 3 h. Martes y miércoles: 2 h.**
- [x] Los guiones de 2 h encajan martes/miércoles. El guion 04 conserva una alternativa reducida de 120 min y un horario completo de 180 min para el lunes, que se sigue por separado.
- [x] Sesión del lunes: Seaborn/Plotly/EDA con recordatorio de Matplotlib; ML como ampliación condicionada al avance. Se usa el §5b revisado el 09/11, sin añadir otra hora al cierre del horario corto.

## Piloto de formato práctico — Matplotlib 2 h (2026-10-28)

- [x] Diseñado el piloto con caso conductor **«informe de personal»** (240 empleados sintéticos + tabla mensual), **demo del profesor con datos distintos** (librería, 8–10 min, un solo gráfico de principio a fin), dos presentaciones cortas, práctica por situaciones y galería final.
- [x] Creado `02-tratamiento-datos/99-profesor/03-GUION_PILOTO_MATPLOTLIB_2H.md`: orden de sesión 0–120, checkpoints, entregables, evaluación, contingencias y métricas del piloto. El guion anterior `02-GUION_DECIMA_CLASE_PIA_MATPLOTLIB.md` queda como referencia detallada de celdas y precauciones.
- [x] Creado `02-tratamiento-datos/03-practicas/caso-informe-personal.md`: contexto, decisión, diccionario de datos, orden de las cinco situaciones (cuatro gráficos + panel), entregables, checklist y reglas de entrega.
- [x] **Reutilización decidida:** teoría 06/07/08 y notebooks 07/08/09/10 se mantienen como referencia; 08/09 se usan solo como fuente de celdas; `02_matplotlib_hazlo_tu.ipynb` ya está adaptado al caso; el material avanzado queda fuera del piloto. No se tira nada.
- [x] **Cuaderno adaptado:** `03-practicas/02_matplotlib_hazlo_tu.ipynb` pasa a 22 celdas con 240 empleados, 12 meses, cinco situaciones, checkpoints con `assert`, panel `panel_personal.png/.svg`, interpretación, reto y ticket. Las soluciones docentes se actualizaron y los cinco checkpoints se validaron contra ellas.
- [x] **Presentaciones cortas creadas:** `99-profesor/presentaciones/01-elegir-grafico.md` y `02-construir-comunicar.md` (10 diapositivas cada una, incluida portada), más un README de uso. La teoría 06/07/08 permanece como referencia.
- [x] `entrega-graficas.md` redirige la entrega estática a `caso-informe-personal.md`; la parte de Plotly se conserva para otra clase.
- [x] **Publicación:** `teacher/main` en `525b43ca` (guion, presentaciones, soluciones y hoja de ruta) y `origin/main` en `2b76c84c` (solo ficha, cuaderno, `entrega-graficas.md` y README). Validación: JSON del cuaderno, cinco checkpoints contra las soluciones, PNG/SVG y `mkdocs build --strict`; publicación selectiva verificada sin material docente.
- [ ] **Pendiente:** publicar/activar ficha, cuaderno y tarea en Moodle; ensayar tiempos.
- **Métricas:** minutos reales de explicación, parejas que terminan la práctica base y parejas que llegan al panel o al reto.

## Guion 3 h — Seaborn, Plotly y EDA — 2026-10-28

- [x] Creado `02-tratamiento-datos/99-profesor/04-GUION_SESION_SEABORN_PLOTLY_EDA_3H.md`, con horario principal de 180 min (§5b, lunes) y alternativa reducida de 120 min (§5); §5b reorganizado en la revisión final del 09/11 para ampliar práctica y condicionar ML al avance real.
- [x] **Decisión de alcance:** una sola sesión con esos bloques; **pandas avanzado** queda como lectura previa/clínica y **Polars, DuckDB, cuDF y Altair** para otra clase. No se intenta meter todo.
- [x] **Dataset único local:** `05-recursos/datasets/titanic.csv` (891 filas). No se usan Kaggle, `sns.load_dataset` ni descargas en clase. `12/13/14` quedan como referencia, no como sesión completa.
- [x] Revisado el uso de scikit-learn: los ejemplos `12/13/14` incluyen entrenamiento y evaluación de modelos; el puente de esta sesión usa sklearn **solo para preprocesado** (split, imputación, one-hot y escalado), sin entrenar ni evaluar. El modelado sigue siendo contenido posterior de UD3.
- [x] **Entorno `ud2` creado y verificado:** `pixi.toml`/`pixi.lock` con Python 3.12.16, Matplotlib 3.11.2, Seaborn 0.13.2, Plotly 6.9.0, scikit-learn 1.9.1, PyArrow 21.0.0, pandas 2.3.3 y NumPy 2.5.4. `pixi install --environment ud2` completado. El `pixi.lock` crece unas 10,5k líneas por los paquetes multiplataforma de `ud2`; no se eliminan paquetes existentes, solo cambian metadatos de tamaño/timestamp.
- [x] **Cuaderno y solución creados/validados:** `03-practicas/04_sesion_titanic.ipynb` (19 celdas, checkpoints y sección ML), `03-practicas/entrega-titanic.md` y `99-profesor/practicas/04_sesion_titanic_SOLUCIONES.py`. Validado con `ud2`: 712/179 filas, 12 columnas, cero NaN y HTML de 4,9 MB.
- [x] **Documentación pública actualizada:** `docs/guia-inicio.md` incluye el entorno `ud2`; el README de UD2 y `10a-guia-proyecto-python-pixi.md` indican `pixi run --environment ud2` y sus dependencias.
- [ ] **Pendiente:** publicar tarea de Matplotlib, cuaderno/ficha/tarea de Titanic y materiales en Moodle; registrar el avance real tras la clase.
- **Continuidad:** retomar primero lo que quede de gráficos/EDA/ML; después clínica pandas y alternativas ligeras. cuDF/Altair como demo opcional o autoestudio. UD3 retoma modelado y evaluación independiente.

## Revisión de pandas avanzado y Polars — 2026-11-09

- [x] Revisado y corregido `02-tratamiento-datos/02-ejemplos/06_pandas_avanzado_con_graficos.ipynb`: se sustituyó la comparativa Polars por una integración autocontenida de pandas avanzado con gráficos, sin reenumerar archivos.
- [x] Identificados como materiales de pandas avanzado sin Polars `04_pandas_avanzado_demo.ipynb` y `05_pandas_avanzado_extendido.ipynb`; ambos importan pandas/NumPy y no contienen referencias a Polars.
- [x] Antes de la transformación se detectó además `27_pandas_vs_polars.ipynb`, ya enlazado desde `18-guia-polars-duckdb.md`: era prácticamente un duplicado del 06 Polars (50 celdas y 30 menciones); 27 corregía con comillas triples el literal multilínea mal delimitado en la versión antigua de 06.
- [x] Verificado que `16-guia-pandas-visualizacion.md` puede seguir enlazando el 06: ahora el notebook sí corresponde a pandas avanzado con visualización integrada; 27 permanece como comparativa Polars–Pandas.
- [x] Ejecutadas las nueve celdas de código con el Python directo del entorno `ud2`: dataset reproducible de 180 filas, gráficos sin red, `Axes` comprobado y guardado temporal eliminado. `nbformat` válido y sin menciones/importaciones de Polars o Seaborn.
- **Siguiente paso:** mantener 04, 05 y 06 como secuencia de pandas avanzado; usar 27 para la comparativa Polars–Pandas.

## Revisión de cuadernos Polars — 2026-11-09

- [x] Comprobado que la comparación Pandas–Polars corresponde a `27_pandas_vs_polars.ipynb`; no hace falta mezclarla en la introducción ni en la práctica de Polars.
- [x] Estado inicial auditado: 24 solo construía datos con pandas sin ejecutar operaciones Polars; 25 solo importaba librerías sin ejemplos operativos; 26 mezclaba pandas/NumPy/sklearn con Polars; 28 era un ejemplo pandas incompleto.
- [x] Confirmado que Polars puede crear y leer sus propios `DataFrame`/`Series` sin pandas (`pl.DataFrame`, `pl.Series`, `pl.read_csv`/`pl.scan_csv`). Los imports pandas de 24/25 son una elección del material actual, no un requisito de Polars; la configuración Pixi sí incluye pandas en `base` y Polars como dependencia global.
- [x] Rehecho `24_polars_intro.ipynb` como introducción progresiva con `Series`, `DataFrame`, esquema, selección, filtros, expresiones, nulos, ordenación y agregación; sin pandas/NumPy. Ejecutadas sus ocho celdas con Polars 2.1.0.
- [x] Rehecho `25_polars_operaciones.ipynb` como práctica intermedia con expresiones, limpieza, agrupaciones, joins validados y consulta lazy; sin pandas/NumPy. El autor verificó las ocho celdas; IDs añadidos a todas las celdas.
- [x] Rehechos `26_polars_avanzado_con_graficos.ipynb` y `28_transformaciones_avanzadas.ipynb` como cuadernos autónomos de Polars; 26 usa gráficos Matplotlib con listas nativas y 28 cubre LazyFrame, ventanas, `join_asof` y agregaciones temporales.
- [x] Alineadas las guías 12 y 18 con la progresión 24–26 Polars, 27 comparación y 28 avanzado; la interoperabilidad Pandas queda en 27.
- [x] Corregidos los fallos de integración: cast categórico de 26 compatible con Polars 2.1.0 y etiqueta ajustada para identificar el dataset como sintético; comprensión temporal de 28 corregida y ordenación/`join_asof` explícitos sin warnings.
- [x] Ejecutadas secuencialmente todas las celdas de 24 (8), 25 (8), 26 (14) y 28 (6) con Polars 2.1.0. JSON/nbformat validado sin warnings; los imports de código son Polars, biblioteca estándar y Matplotlib solo para los gráficos de 26; sin pandas, NumPy ni sklearn.
- [x] Validación final: `mkdocs build --strict` correcto (73,17 s), `git diff --check` correcto y `graphify update .` correcto (4139 nodos/5467 aristas). Guías enlazan la progresión; 27 permanece como comparación bilateral.
- **Siguiente paso:** ninguno para esta revisión. Los cuadernos Polars usan exclusivamente sus APIs sin importar pandas; el entorno general Pixi conserva pandas en `base`, por lo que un entorno aislado sin pandas quedaría como decisión opcional futura.

## Propuesta acordada: actividad cooperativa de EDA con motores alternativos — 2026-11-09

- [x] **Guiones estandarizados:** creada skill global `guiones-clase` en `/home/jmsa/.agents/skills/guiones-clase/`, con plantilla y reglas de orden, tipos de bloque, rutas visibles, demos contextualizadas y seguimiento real. Instrucción de uso añadida al AGENTS global de OpenCode para cualquier módulo; no se modifican tareas ni evaluación por este cambio.
- [x] **Avance real confirmado por el profesor:** actividad de motores terminada y presentaciones realizadas; CRISP-DM y preparación para ML trabajados. Práctica del primer clasificador presentada, pendiente de ejecución por el alumnado en la siguiente clase. No volver a planificar mezcla/exposiciones como pendientes.
- [ ] **Evidencias:** cuando se descarguen las entregas, el profesor incorporará en su carpeta de descarga las presentaciones recibidas por correo. Aún no descargadas/archivadas ni corregidas en este turno.
- [x] **Guion siguiente ordenado:** `03-machine-learning/99-profesor/03-GUION_SIGUIENTE_CLASE_PRIMER_CLASIFICADOR_2H.md`, 120 min con rutas visibles, archivo/sección/acción por tramo y un solo notebook principal (01 de prácticas UD3). El 04 de prácticas UD2 es antecedente, no tarea posterior; preparación/inspección integrada en 01. Teoría 05b como apoyo, modelos básicos/GridSearch después. Demo antifuga ampliada con contexto, comparación correcta/incorrecta (200/250) y alcance de la demostración. Guion lunes marcado histórico.
- [x] **Último repaso para la clase del 16/11:** ZIP de ML verificado contra sus cuatro fuentes, extraído y ejecutado con kernel nuevo `ud2`; CSV intacto, 712/179 filas y resultados coherentes. Retirado de la guía el enlace a un capítulo ausente del paquete. Guion ampliado con arranque rápido del equipo docente, comprobación de kernel/CSV y recordatorio de usar la práctica corta, no GridSearch. Confirmado kernelspec `ud2` con ruta existente, horario continuo de 180 min y enlaces del guion correctos. No se modifica ni redistribuye la tarea activa de motores. Sigue pendiente facilitar ZIP de ML al alumnado por el canal autorizado y comprobar sus entornos.
- [x] **Primer recorrido CPU de UD3 preparado el 16/11:** `03-machine-learning/03-practicas/01-primer-clasificador-titanic.ipynb`, README y CSV original de UD2; ZIP autónomo local `01-primer-clasificador-titanic-moodle.zip` con los tres. Practica X/y, split estratificado, pipeline sin fuga, base `DummyClassifier`, regresión logística, matriz y checkpoints; reconoce que el EDA previo de todo el conjunto limita la independencia de la evaluación. Sin nueva entrega ni porcentajes. Guía 05 adaptada al CSV; microdemo con datos distintos y copia ejecutada en `03-machine-learning/99-profesor/`. ZIP extraído y ejecutado con kernels nuevos de `ud2` y `ud3`; microdemo ejecutada, enlaces y horario del guion preservados. Exactitud demostrativa base 0,615/modelo 0,804 en `ud2`, no garantía de calidad.
- [x] **Distribución del primer recorrido verificada (18/11):** ZIP de cuatro archivos disponible y actualizado en Moodle, tarea existente 492248; descarga verificada contra el local. Solo se sustituyó el LEEME sin logística docente dentro del ZIP; notebook, CSV y teoría ya coincidían. El ejemplo de modelos básicos es posterior y no se añade ahora. Publicación GitHub previa en `d66ec816`; Moodle confirmado en este turno.
- [x] **Alternativa por caída de Moodle (18/11):** publicado y luego actualizado en el tablón de Classroom del curso `Programacion_IA-26_27` el anuncio «Práctica de hoy: primer clasificador con Titanic». Adjunta `01-primer-clasificador-titanic-moodle.zip` (notebook, CSV, LEEME y 05b) y `Moodle/02-UD2/03-practicas/00-FAQ-Repaso-pandas-classroom.zip` (FAQ, instrucciones y los ocho datasets usados). El ZIP del FAQ pesa 9,47 MB y pasó CRC. Se verificaron anuncio y ambos adjuntos en el tablón; las instrucciones explican extraer cada paquete, mantener `datasets/` para el FAQ y ejecutar el cuaderno desde la carpeta extraída. El aula no requiere descargar datos ni instalar paquetes si ya está configurado el entorno.
- [ ] **Continuación:** comprobar entorno/avance del alumnado. El kernelspec local `ud3` apunta a ruta antigua; el ensayo empleó uno temporal correcto. El cuaderno histórico 02 conserva pendientes fuera de GridSearch.
- [x] **Handoff de teoría UD3 (16/11):** `06-guia-creacion-datasets-propios.md` revisada y reescrita para alumnado; subirla junto a `05a` y `05` para conservar los enlaces relativos. Las revisiones de `08`, `09` y `11` quedan para continuación, en ese orden y de una en una; después se abordará `10`, que depende del repositorio/Pixi. No se ha subido todavía ninguna de estas guías a Moodle.
- [x] **Handoff a otro ordenador:** el árbol local de la rama `teacher` contiene cambios sin consolidar, incluido el ZIP de primera clasificación (ignorado por Git). El profesor trasladará el árbol completo con Unison y hará los commits desde el otro ordenador. **No alternar commits entre ambos equipos**: mantener un único ordenador como autoridad para commit evita divergencias/conflictos al sincronizar el árbol. No se ha hecho commit/push en este equipo ni se ha publicado el ZIP en Moodle; esto es independiente de `origin/main`.
- [x] **Teoría y GridSearch (16/11):** añadido `01-teoria/05b-primeros-clasificadores.md` y resumen al notebook inicial: Dummy, regresión logística, probabilidades, preparación y errores. ZIP local actualizado con guía y reejecutado; copia docente actualizada. GridSearch del cuaderno 02 sustituido por ejemplo independiente `wine`, pipeline y CV estratificada de entrenamiento, test reservado; ejecutado aisladamente. El resto del cuaderno histórico sigue sin validarse íntegramente (carga Titanic/Seaborn, Ames/OpenML). No adelantar GridSearch a la primera sesión.
- [x] **Titanic histórico sin fuga de codificación (16/11):** `02-ejemplos/02-bloque2-scikitlearn-modelos-basicos.ipynb` separa X/y y train/test antes de imputar/codificar; pipeline con mediana/moda/OneHotEncoder y RandomForest ajustado solo con entrenamiento. El propio cuaderno explica la fuga y categorías no vistas. Ensayado el bloque aislado sin red con CSV original y nombres equivalentes; verificados mediana de entrenamiento y categoría desconocida. Se conserva la carga Seaborn sin comprobar acceso real y no se valida Ames.
- [x] Actualizado el grafo AST con `graphify update .` (4172 nodos y 5476 aristas; copia `graphify-out/2026-11-16/`); `git diff --check` correcto. No se ha hecho extracción semántica.
- [x] **Guion del lunes 16/11 preparado:** `03-machine-learning/99-profesor/01-GUION_LUNES_CIERRE_MOTORES_ENTRADA_ML_3H.md`: primera hora de grupos mixtos, puesta en común de baja presión desde el sitio y entrada práctica a ML. Incluye horario de 180 min, preguntas/checkpoints, alternativa con exposiciones completas y plan sin ejecución si el recorrido técnico no está preparado. No cambia la tarea distribuida ni cancela su presentación prevista. La adaptación/validación del primer recorrido CPU sigue pendiente; el guion no equivale a un notebook probado.
- **Avance actualizado tras la clase:** motores y presentaciones terminados; CRISP-DM y preparación trabajados. Recorrido CPU preparado y presentado; alumnado pendiente de ejecutar 01 y su cierre en la siguiente sesión. El plan del 15/11 queda superado por este estado real.
- [x] **Revisión tras lo comunicado por el profesor (10/11):** la actividad se ha planteado en clase como trabajo por herramientas sobre el mismo problema y posterior exposición de conclusiones. Leídos el enunciado `actividad-comparativa-motores-titanic.md` y los tres cuadernos; se confirma el diseño equipos expertos → grupos mixtos → presentación, CSV/preguntas comunes y exclusión explícita de benchmarks/causalidad. No se presuponen terminadas las entregas o exposiciones ni iniciado todavía el modelado de UD3.
- [x] **Contrato de resultados unificado (10/11):** los tres cuadernos producen claves comunes y `total` (del grupo), `supervivientes` y `tasa`; retiradas las columnas `n`/totales globales repetidos. Fijado el orden de sexo, clase/cruce y edad (`<18`, `>=18`); se imprime SHA-256 del CSV. Polars y DuckDB reejecutados con nbconvert en `ud2`; las cinco tablas coinciden en claves, orden, conteos y tasas, con denominadores 314/577 por sexo y 113/601 por edad; original intacto.
- [x] **Entregas y exposición concretadas (10/11):** creado `03-practicas/entrega-comparativa-motores-titanic.md`, con un ZIP experto (cuaderno + ficha) y un ZIP mixto (informe + PDF), códigos/nombres de archivo, plantillas y checklists. Exposición de 5 min + 2 de preguntas, máximo cinco diapositivas y aportación de todos; horario de 180 min y alternativa de 2 h con exposición posterior. Grupos mixtos de 3–4 con los tres motores representados. Enunciado y README enlazan la entrega.
- [x] **Pregunta propia incorporada:** cada cuaderno incluye enunciado/celda de trabajo adicional, filtro y población/denominador explícitos, interpretación y limitación. Los resultados propios no se confunden con la paridad del núcleo común; sin GPU se entrega código/pregunta cuDF pendiente sin cifras inventadas. No se añaden porcentajes ni benchmarks a la valoración.
- [x] **Decisión docente:** añadir DuckDB junto a Polars y cuDF en una actividad práctica comparativa, sin impartir una clase expositiva separada por herramienta. El alumnado aprenderá cada API resolviendo una parte común del EDA de Titanic.
- [x] **Estructura prevista:** equipos expertos por motor (Polars, cuDF/RAPIDS en Colab y DuckDB/SQL); después, grupos mixtos de tres con una persona experta de cada equipo que comparte resultados y limitaciones. Cada estudiante profundiza en una herramienta, no tiene que completar las tres.
- [x] **Cierre previsto:** una persona de Polars, una de DuckDB y una de cuDF presentan el trabajo del grupo mixto al resto de la clase. Se puede plantear como reto amistoso entre equipos, puntuando calidad de evidencia, claridad de explicación y criterio para elegir herramienta. **No se puntúan rapidez, tiempo de ejecución ni un “motor ganador”.**
- [x] **Pregunta guía:** explorar qué variables del Titanic se asocian con la supervivencia y cómo cambia la tasa observada entre grupos; describir asociación, no causalidad.
- [x] **Continuidad con ML:** reutilizar el dataset y las hipótesis en los primeros pasos de modelado. `Survived` será el objetivo `y`, nunca una característica `X`; reservar split antes de ajustar/preprocesar y evitar fuga de información.
- [x] **Decisión de entorno:** cuDF se trabajará en Colab con comprobación inicial de GPU/import; no exigir instalación local de RAPIDS. DuckDB se presentará como paradigma SQL, no como API DataFrame directamente intercambiable.
- [x] Verificados el CSV local (891 × 12; `Age` 177 nulos, `Cabin` 687, `Embarked` 2) y el entorno `ud2` (Python 3.12, pandas 2.3.3, Polars 2.1.0, DuckDB 2.0.0). Los ejemplos existentes de Polars/DuckDB son sintéticos; el notebook `04_sesion_titanic.ipynb` es la referencia real.
- [x] Revisado el plan por @oracle: aprobación condicionada a limitar el núcleo a carga, esquema/nulos, supervivencia por sexo/clase/cruce y edad; fijar contrato exacto, resultados de referencia, fallback etiquetado como “no ejecución de cuDF”, citas NVIDIA y asserts de paridad.
- [x] Crear `03-practicas/actividad-comparativa-motores-titanic.md` con consigna jigsaw, tiempos, criterios, plantilla de informe y puente a ML; enlazarla desde la guía de unidad y la ficha Titanic existente.
- [x] Crear y ejecutar `03-practicas/eda_titanic_polars.ipynb` en Pixi `ud2`: shape, columnas/nulos y resultados sexo/clase/cruce/edad verificados por asserts; salida correcta.
- [x] Crear `03-practicas/eda_titanic_cudf_colab.ipynb` con carga local/Drive, detección de dispositivo CUDA, estados separados y assertions. JSON/nbformat válidos; no se pudo ejecutar cuDF aquí porque `nvidia-smi` devuelve 127 y no hay GPU.
- [x] Crear y ejecutar completamente `03-practicas/eda_titanic_duckdb.ipynb` en Pixi `ud2`. Se corrigieron dos gotchas de DuckDB 2.0: `DuckDBPyRelation` no ofrece `fetchone()` y los resultados parciales bloquean nuevas consultas hasta consumirlos.
- [x] Validar notebooks Polars y DuckDB en Pixi `ud2` con `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=120`; ambos finalizaron con exit status 0 y sus asserts de recuentos/tasas superaron.
- [x] Validar los tres notebooks con nbformat y parseo de celdas Python; Colab cuDF tiene rutas separadas de GPU/no GPU/error, comprobación `nvidia-smi`/CuPy, columnas/nulos/recuentos y fallback **NO EJECUCIÓN DE CUDF**. Se ejecutó el preflight y la celda de referencia en el entorno sin GPU: estado explícito y tabla disponible.
- [x] `mkdocs build --strict`, `git diff --check` y `graphify update .` superados; grafo actualizado (4151 nodos/5481 aristas).
- [x] **Guarda cuDF corregida (10/11):** comprobar dispositivo y asignación CUDA antes de permitir la carga; distinguir `LISTO PARA EJECUTAR CUDF` de lectura realmente realizada, no solicitar archivo ni llamar a `read_csv` si el estado no es válido. Fallos de carga dejan el error explícito y los siguientes cálculos se saltan; referencias precomputadas y pregunta propia pendiente claramente etiquetadas. Agregación cuDF con `size`/`sum`, salida ordenada y el mismo contrato de columnas que los otros motores.
- [x] **Validación de los cuatro arreglos:** Polars y DuckDB ejecutados en `ud2` (2.1.0/2.0.0), comprobadas sus cinco tablas y paridad exacta de conteos/orden y tasas con tolerancia 1e-6; misma huella CSV y carga también desde carpeta plana. Tres notebooks válidos/sintaxis correcta, preguntas propias presentes, enlaces y horario 0–180 continuos; `mkdocs build --strict` y `git diff --check` correctos. Siete escenarios cuDF simulados verifican solo el control de flujo (sin GPU, import sin GPU, CUDA no utilizable, cuDF ausente, error de lectura, archivo incorrecto y transición de carga correcta); **no acreditan cálculos reales en GPU**. Preflight local real: `ERROR DE INSTALACIÓN`; sin ejecutar el análisis cuDF.
- [x] **Bloqueo de entorno resuelto:** Pixi rechazaba `environments.ud2.dependencies` y `environments.ud2.target...`; movidas DuckDB y su CLI Linux a las tablas de `feature.ud2`. `pixi install --locked --environment ud2` acepta el manifiesto y lock actuales. Se conservan las otras dependencias y cambios previos del profesor; no se instala RAPIDS localmente.
- [x] **Corrección de distribución:** como el alumnado no dispone del árbol del repositorio, no se dependerá de `pixi.toml`/`pixi.lock` ni de GitHub Pages. El entorno Pixi queda como herramienta de validación docente; el alumnado recibe archivos autónomos por Moodle.
- [x] Creado `03-practicas/requirements-titanic-multimotor.txt` con versiones fijadas de Python 3.12: DuckDB 2.0.0, Polars 2.1.0, pandas 2.3.3 (conversión `.df()`), JupyterLab 4.6.6 e ipykernel 6.31.0. La consigna incluye venv/instalación para Windows y macOS/Linux.
- [x] Creado localmente `03-practicas/actividad-titanic-multimotor-moodle.zip` para entrega directa: consigna, requirements, los tres notebooks y el CSV original; verificados los seis miembros y su contenido contra los archivos fuente. El `.zip` coincide con la regla global de exclusión y no se versiona.
- [ ] Subir manualmente ese ZIP a Moodle y comprobar que el alumnado puede descargarlo y extraerlo; no se ha realizado ninguna acción en Moodle.
- [x] Confirmado por el profesor: cuDF/cuML funcionan en Colab si se ejecuta el runtime sin instalación adicional; los errores aparecen después de que el alumnado instala RAPIDS manualmente. El instalador no forma parte del flujo normal.
- [x] Retirada la celda ejecutable del instalador del notebook para que `Run all` no sobrescriba ni mezcle el RAPIDS preinstalado. Retiradas también las recetas de instalación en texto (15/11); el flujo habitual es GPU → preflight → continuar si cuDF está listo.
- [x] Corregida la celda 6 de assertions para evitar pandas: las filas se buscan con máscaras booleanas cuDF por clave, incluso en agrupaciones compuestas int/string; agregados y validaciones siguen en cuDF.
- [x] Validado `pixi install --locked --environment ud2` (exit 0), `nbformat.validate` del notebook Colab (17 celdas, IDs únicos tras retirar el instalador ejecutable) y `mkdocs build --strict` (exit 0; solo aviso general del tema sobre MkDocs 2.0).
- [x] Grafo actualizado tras los cambios: `graphify update .`, solo AST, 4157 nodos/5461 aristas y copia `graphify-out/2026-11-10/`; sin extracción semántica nueva.
- [x] **Confirmación docente (15/11):** cuDF funciona en Colab y no bloquea la actividad. Las incidencias de clase aparecieron al instalar RAPIDS sobre el entorno disponible. Retirados del notebook del alumnado los comandos/enlaces de instalación y la recuperación mediante instalador; la consigna solo permite GPU → comprobación → ejecución. Si falla, parar y consultar al profesor; si se alteró el entorno, volver a un runtime limpio, sin nuevas instalaciones.
- [x] Tras el reporte de errores de bibliotecas en Colab, corregido un ID duplicado entre celdas del notebook. Esto era un defecto de estructura y no se asume como causa de la carga de bibliotecas nativas.
- [x] Documentado el workaround operacional: ejecutar cuDF preinstalado, no reinstalar. El error exacto de `libcudf.so` no se recogió; no se afirma una causa nativa concreta.
- [x] **Consolidación y publicación autorizadas:** material docente y revisiones de UD2 subidos a `teacher/main` en `362da5ff`. Publicación selectiva al alumnado en `origin/main`, `9d18483a`: 19 archivos (actividad, tres cuadernos y entrega cooperativa; guías de unidad/Polars/DuckDB; ejemplos pandas avanzado 04–06 y Polars 24–26/28; enlace desde entrega Titanic, README y manifiesto/lock corregidos). Build estricto en la copia pública, estructura/sintaxis de 10 notebooks y `git diff --check` correctos; no se incluyen guiones/soluciones/checklist privado de UD3, hoja de ruta ni grafo docente.
- **Siguiente paso:** seguir el guion de 2 h del primer clasificador y registrar su ejecución real; descargar entregas de motores cuando se solicite, incorporando después las presentaciones recibidas por correo. No redistribuir la tarea de motores ya terminada: los cambios sin instaladores quedan para futuros cursos.

## Auditoría de transformaciones avanzadas — 2026-11-09

- [x] Auditado `02-tratamiento-datos/02-ejemplos/28_transformaciones_avanzadas.ipynb`: solo contiene un `groupby().sum()`, usa `pd` sin `import pandas as pd` y no aporta una transformación exclusiva frente a 04/05/06.
- [x] No se encontraron referencias documentales activas a 28; no es necesario conservarlo para mantener la numeración de los notebooks.
- [x] El archivo original `28_transformaciones_avanzadas.ipynb` se retiró por ser incompleto y duplicado de pandas; a petición del profesor se recreó en la misma ruta como contenido avanzado nativo Polars, manteniendo la numeración.

## Revisión tras la sesión con charla — 2026-10-28

- [x] El profesor indica que la charla redujo el trabajo de clase; no se da por completado el guion de la décima clase ni los notebooks 08/09. Falta concretar el último apartado realmente trabajado para ajustar la continuación.
- [x] Revisados los commits desde `94f6bb97`: ampliaciones de Markdown en los notebooks 01, 02, 03, 09, 10, 11 y 12 de UD2 con propósito, parámetros y ejemplos. Comparadas las celdas: código ejecutable y salidas conservados en los siete notebooks; no se trata de nuevas ejecuciones ni de correcciones funcionales. El dataset local `drinks.csv` y sus referencias ya figuran en el bloque específico de esta hoja de ruta.
- [x] Leído el nuevo `herramientas-ciencia-datos-ml-empresas-investigacion.md`: panorama de herramientas empresariales/académicas, itinerario de aprendizaje, reproducibilidad y fuentes. Permanece sin seguimiento en Git, en la raíz y sin integración en el itinerario; no se mueve ni publica en esta revisión. Sus fuentes fechadas son principalmente de 2024/2025: es un mapa cualitativo, no una medición actual de cuota de mercado.
- [x] Comprobada la sincronización con `git fetch origin` y `git fetch teacher`: rama docente local `3ba4ccb6`, seis commits por delante de `teacher/main` (`94f6bb97`) y ninguno por detrás; `origin/main` sigue en `b3071990`. No se han realizado commits ni pushes en esta comprobación.
- [x] Subidos los seis commits docentes a `teacher/main` (hasta `3ba4ccb6`). Publicadas selectivamente las ampliaciones de los siete notebooks y el dataset local con sus referencias en `origin/main`, commit `01c8d19d` (10 archivos). Para los notebooks se aplicaron solo los cambios explicativos recientes: código y salidas públicos previos conservados, sin incorporar el bloque Arrow pendiente de revisión. Validados los JSON, las celdas de código/salidas, la procedencia de los nuevos textos, la sintaxis del generador y el CSV (193 registros/seis columnas); `git diff --check` correcto.
- El documento nuevo de herramientas profesionales permanece local, sin seguimiento: no formaba parte de esta publicación autorizada. Siguiente paso docente: concretar el punto desde el que continuar Matplotlib y preparar Moodle si procede.

## Continuidad confirmada y siguiente clase — 2026-10-28

- [x] El profesor confirma que ya se impartió la clase de entornos, después de trabajar el guion de la octava clase. También están vistos EDA, EDA visual y fundamentos de Matplotlib. No se vuelven a programar esos bloques completos.
- [x] El siguiente punto es `08_matplotlib_parte1.ipynb` y después `09_matplotlib_parte2.ipynb`, en una sesión de 120 min con recordatorio breve de entornos y de lo último visto.
- [x] Creado `02-tratamiento-datos/99-profesor/02-GUION_DECIMA_CLASE_PIA_MATPLOTLIB.md`: 120 min continuos con recordatorio de entorno/EDA, selección de ejemplos de 08, panel y entrada condicional en 09. El guion distingue las partes internas de 08 del segundo fichero 09 y registra el punto real para continuar sin forzar el cierre.
- [x] Creados `03-practicas/02_matplotlib_hazlo_tu.ipynb` y `03-practicas/03_plotly_hazlo_tu.ipynb` dentro de UD2: mismo conjunto de datos sintéticos, sin descarga; cierre estático (PNG/SVG) y cierre Plotly para otra clase (HTML autónomo). Seguimiento individual hecho/no hecho, sin nota de acierto.
- [x] Añadido `03-practicas/entrega-graficas.md` con dos tareas y ZIP separados, listas de archivos, registro de completitud y declaración de ayuda. Soluciones privadas en `99-profesor/practicas/02_matplotlib_hazlo_tu_SOLUCIONES.py` y `03_plotly_hazlo_tu_SOLUCIONES.py`. Enlazados los cierres desde el README de UD2.
- [x] Validación: dos notebooks conformes a nbformat y plantillas ejecutables; soluciones contrastadas con datos idénticos en ambos cuadernos; medias 2600/2850/2450 €, mediana 2450 €, máximo id 12. PNG/SVG generados y panel inspeccionado; HTML probado en navegador con recursos HTTPS externos bloqueados: hover id 12, ocultar Web (12→8 puntos), restaurar (12), zoom y restablecer rangos. Horario continuo 0–120, 17 enlaces locales y `mkdocs build --strict` correctos.
- [x] Validación aislada con Python 3.12, pandas 2.3.3, Matplotlib 3.11.2 y Plotly 6.9.0; estáticas también ejecutadas con Matplotlib 3.9.2. El Python local tiene un Plotly antiguo incompatible con NumPy 2 (`np.bool8`): no se modifica esa instalación; verificar Plotly en el entorno elegido al preparar la clase interactiva.
- [x] Reestructurado `02-tratamiento-datos/02-ejemplos/09_matplotlib_parte2.ipynb` para que cada bloque siga el patrón de 08: qué es y para qué se usa, parámetros principales y ejemplo, aplicado a personalización, anotaciones, leyendas, cuadrículas, exportación y estilos.
- [x] Reestructurado `02-tratamiento-datos/02-ejemplos/10_matplotlib_avanzado.ipynb` con el mismo patrón en sus cinco bloques: dataset sintético, histograma, boxplot, dispersión con ajuste y anotaciones/guardado.
- [x] Reestructurados `11_seaborn_spotify.ipynb` (7 bloques) y `12_eda_guiado.ipynb` (5 bloques EDA/visualización pertinente) con explicaciones de propósito, parámetros y ejemplos; se mantienen intactos código, salidas, carga, preparación, modelos, evaluación y ejercicios.
- [x] Revisados los notebooks de pandas: adaptados `01_pandas_fundamentos.ipynb` (6 bloques), `02_eda_pandas.ipynb` (10 tareas) y `03_pandas_eda_visualizacion.ipynb` (5 secciones). `04_pandas_avanzado_demo.ipynb`, `05_pandas_avanzado_extendido.ipynb` y `06_pandas_avanzado_con_graficos.ipynb` ya contienen explicaciones, propósitos y firmas/parámetros suficientes, por lo que no se modifican.
- [x] Ejecutado `graphify update .` tras añadir las soluciones: actualización AST, 4007 nodos/5285 aristas; sin regeneración semántica de documentos. El comando conserva copia de seguridad fechada del grafo.
- [x] **Publicación alumnado autorizada y realizada:** `origin/main` en `b3071990`, con los dos cierres de gráficas, `entrega-graficas.md`, README de UD2, corrección de estilo en fundamentos Matplotlib, manuales/taller de entornos vigentes, `entrega-entornos.md`, guía de proyecto UD2, guía de novedades pandas 3 y enlaces relacionados. Los notebooks 08/09 ya estaban en el repositorio público. Publicación selectiva sobre el historial público; sin guiones, soluciones, hoja de ruta ni grafo docente. `mkdocs build --strict` y comprobación de rutas publicadas superados.
- [ ] Preparar/confirmar en Moodle los recursos 08/09 y activar el cierre estático al terminar el bloque. El cierre interactivo está disponible en el repositorio, pero se reserva para otra clase y no se activa como tarea hoy. No se regenera el paquete PDF aplazado.
- **Siguiente paso recomendado:** impartir el guion de la décima clase, anotar el último encabezado realmente trabajado y terminar 08/09 antes de activar el cierre estático. Mantener la elección del entorno/feature Matplotlib como decisión aparte.
- **Cierre docente:** preparación y grafo consolidados en `45a4c7c7` y subidos a `teacher/main`; publicación posterior del alumnado en `b3071990`. Solo queda confirmar/activar Moodle y registrar el avance real de la clase. La revisión Arrow del notebook de fundamentos pandas permanece pendiente y no se incluye en esta publicación.
- La clase de entornos está impartida; eso no confirma que todos los equipos hayan completado los cuatro gestores ni que se haya publicado su nuevo paquete Moodle. Esas comprobaciones se conservan aparte.

## Equipo del profesorado: instalación de uv — 2026-10-27

- [x] **uv (0.13.6) está instalado vía pipx, no con el instalador oficial (curl/astral.sh).** Ruta: `~/.local/bin/uv` es un symlink a `~/.local/pipx/venvs/uv/bin/uv`. El paquete vive en un venv aislado de pipx y usa Python 3.12.3, sin depender de librerías de conda base.
- [x] **Reparada la instalación el 2026-10-27:** el venv anterior había perdido `pip` y `pipx upgrade uv` fallaba; `pipx reinstall uv` lo recreó correctamente. `pipx upgrade uv` queda verificado.
- [x] Decisión: **se mantiene vía pipx**, independiente de conda/Pixi. Si algún día se quisiera migrar a la instalación oficial: `pipx uninstall uv` y después `curl -LsSf https://astral.sh/uv/install.sh | sh`.
- Siguiente paso: ninguno. Anotación únicamente para recordar cómo se instaló (el equipo del alumnado usará la vía oficial del taller `00-entornos-hazlo-tu.md`).

## Dataset local de ejercicios seleccionados de pandas — 2026-10-28

- [x] Añadido y versionado `02-tratamiento-datos/03-practicas/ejercicios_seleccionados/datasets/Alcohol_Consumption/drinks.csv`, que faltaba pese a usarse en `03_Grouping.ipynb`.
- [x] Actualizados `03_Grouping.ipynb` y `generar_todos.py` para indicar la ruta local, sin depender de GitHub durante la práctica.
- [x] Verificado el CSV: 193 registros de países más la cabecera, seis columnas y lectura con pandas.

## FAQ de pandas para el alumnado — 2026-11-17

- [x] Creado y ampliado `02-tratamiento-datos/03-practicas/ejercicios_seleccionados/00-FAQ-Repaso-pandas.ipynb`: 35 consultas representativas de los 10 cuadernos, con pregunta → razonamiento → pasos ejecutables → uso real → parámetros → trampa. Incluye las dudas centrales de slicing/indexado, alineación de índices, asignación encadenada y casos prácticos de cada grupo de operaciones.
- [x] Repaso global contra los ejercicios de los 10 notebooks: cobertura y consultas representativas revisadas; se añadieron `sum`/`nunique`, `assign`, GroupBy (`agg`/`transform`/`size`/`count`), `map`/`apply`, `concat`/`merge`, estadística, visualización/correlación numérica y series temporales. Se anotan distinciones y trampas relevantes dentro de cada sección.
- [x] APIs comprobadas para 2.x/3.x: sin `inplace`, `applymap`, `DataFrame.append` ni `fillna(method=...)`; `append` se sustituye por `concat`, `applymap` por `DataFrame.map`, las mutaciones usan `.loc` en un único paso y los métodos que devuelven copia se reasignan. En series temporales se usa `resample("MS")`; se explica el alias `ME` y se evita el antiguo `M`.
- [x] Validación de 108 celdas de código: ejecutadas sin errores ni warnings con pandas 2.3.3 (entorno Pixi `ud2`) y pandas 3.1.1 (venv Python 3.12), con warnings tratados como error. El notebook quedó ejecutado y guardado con salidas de pandas 2.3.3. La auditoría de APIs detectó y documentó el cambio `M`→`ME` y `BM`→`BME`; se usa `MS` en el ejemplo ejecutable para evitar un warning interno NumPy/pandas del entorno 2.x.
- [x] Enlazado desde `02-tratamiento-datos/README.md` y desde el cuaderno a `01-teoria/20-pandas-3-novedades.md`. Añadida al principio una nota para clase sobre `applymap` en el ejercicio 04 y el título “Append” del 05; se aclaran las alternativas vigentes sin modificar los notebooks ya entregados.
- [x] **Trabajado en clase (17/11):** el profesor confirma que se llegó casi al final del FAQ, sin precisar el último apartado. El tramo restante queda para trabajo autónomo del alumnado; no se da por completado por todos.
- [ ] **Pendiente separado del FAQ:** `04_Apply.ipynb` aún tiene una pista que propone `applymap` (deprecado desde pandas 2.1) y un ejercicio titulado “Apply inplace”; `05_Merge.ipynb` conserva el título “Append”, aunque su pista ya usa `pd.concat`. El FAQ muestra las alternativas vigentes; revisar esos materiales fuente antes de recomendarlos sin contexto para pandas 3.
- [x] **Cambio de planificación aplicado (17/11):** se trabajó el FAQ en lugar del primer clasificador. Se llegó casi al final; el resto se deja como trabajo autónomo. **No se llegó al repaso de Pixi/Conda.** El guion del primer clasificador queda aplazado, no cancelado.
- [x] **Avance recogido al retomar en casa:** registrado el punto aproximado del FAQ y que no se repasaron los entornos. No se inventan apartados concretos ni dudas no comunicadas.
- [x] **Siguiente sesión reprogramada:** actualizado el último guion `03-machine-learning/99-profesor/03-GUION_SIGUIENTE_CLASE_PRIMER_CLASIFICADOR_2H.md`: 0–7 cierre breve de FAQ (resto autónomo), 7–30 repaso práctico Pixi/Conda con entornos existentes, 30–120 primer clasificador con demo antifuga, descanso y cierre. Tipos de bloque y rutas visibles; no se crean dos entornos por estudiante ni se repite el taller completo.
- [ ] **Después de la próxima clase:** registrar avance real del 01 y del trabajo autónomo del FAQ, así como incidencias de entornos. Aún no consta ejecución de la práctica ML por el alumnado.
- [x] **Handoff consolidado en casa (17/11):** FAQ incluido en el commit docente `bc142669` y publicado selectivamente al alumnado en `d66ec816`. Conservar la sincronización del árbol completo con Unison y no repetir commits en otro equipo.

## Documento de pandas 3 para el alumnado — 2026-10-27

- [x] Creado `02-tratamiento-datos/01-teoria/20-pandas-3-novedades.md` (material público) explicando pandas 3.0/3.1: dtype `str` por defecto, Copy-on-Write y deprecado de `inplace=True`, con ejemplos adaptados al material del módulo, receta de migración en 4 pasos y enlaces a las guías oficiales de pandas (Migration Guides, string migration, PDEP-7/8/14).
- [x] Añadida la entrada `20` al índice de `02-tratamiento-datos/01-teoria/README.md`.
- [ ] **No migrar el material todavía:** el módulo sigue con pandas 2.3.x. Queda pendiente decidir cuándo (y en qué entornos) se sube a pandas 3 y aplicar la receta del documento a los notebooks con `inplace=`/filtros mutables (`01_pandas_fundamentos`, prácticas 04_Apply, notebooks EDA de UD3, chuletas).

## Decisión docente: AutoML en UD3 — añadir AutoGluon y scikit-learn+Optuna — 2026-10-27

- [x] Se **añadirán** **AutoGluon** y **scikit-learn+Optuna** como alternativas de AutoML/prueba-y-mejora de modelos en UD3. **No se elimina nada de lo existente**: PyCaret (entorno aislado `ud3-pycaret`, Python 3.11) y FLAML (`ud3-flaml`) se conservan.
- [x] PyCaret era el cuello de botella por quedar atrasado en versiones de Python (3.11, NumPy <1.27). Motivo de las nuevas opciones: tener herramientas al día con Python 3.12+ sin depender de un solo camino.
- [x] Reparto previsto: **en clase** se verá una parte (a concretar cuando se prepare el bloque; los candidatos más alineados con el flujo manual de scikit-learn se enseñan en clase; el resto queda como **autoaprendizaje optativo**). La comparación automático vs manual (pipelines de scikit-learn) sigue siendo el eje docente.
- [ ] Añadir al `pixi.toml` un entorno con AutoGluon (soporta Python 3.10–3.13) y la dependencia Optuna para el flujo manual, cuando se prepare el bloque de AutoML de UD3. Revisar tamaños/dependencias antes de componer el entorno.
- [x] **Comprobación del 29/11:** existe el entorno Pixi aislado `ud3-pycaret` en este equipo: Python 3.11.15, PyCaret 3.3.2, NumPy 1.26.4, pandas 2.1.4 y scikit-learn 1.4.2. Probados `setup` y `compare_models` (regresión lineal y Ridge, tres pliegues, MAE) sin red con `load_diabetes`; no se probó todavía la descarga `diamond` del cuaderno 03 ni el equipo de aula. No hay que definir otro entorno ni instalar PyCaret en `ud3`. AutoGluon y scikit-learn+Optuna siguen pendientes de preparar como alternativas, no como sustitución aprobada. FLAML conserva el carácter experimental.
- [x] **Sesión posterior, sin fecha:** guion docente `03-machine-learning/99-profesor/12-GUION_COMPARAR_APIS_AUTOML.md`. Compara el flujo de PyCaret, FLAML, scikit-learn + Optuna y AutoGluon con el mismo `load_diabetes` del respaldo de PyCaret, particiones comunes y MAE. Distingue API y coste de uso de un benchmark; sin cambiar P2 ni el plan semanal.
- [x] **Ejemplo común escrito:** `03-machine-learning/02-ejemplos/automl-comparativa/automl_comun.py` y `README.md`. Referencia trivial y cuatro ramas por separado; `load_diabetes` sin escalado global, validación para elegir y test reservado hasta `--test-final`. README con comandos y matriz de decisión. Publicado en GitHub del alumnado sin cambios de dependencias ni de Moodle.
- [x] **Validación parcial de la comparativa:** comprobada la revisión final sin red de la referencia (`ud3`), PyCaret (`ud3-pycaret`) y FLAML (`ud3-flaml`, búsqueda de 4 s). Las tres ramas produjeron MAE de validación y de test con `--test-final` (264/89/89 filas); no se interpretan las cifras como ranking.
- [ ] **Pendiente para impartir:** disponer de entornos adecuados y ensayar Optuna y AutoGluon. No están instalados en los entornos comprobados.

## Convención: entregables con «entrega.md» — 2026-10-27

- [x] **Convención establecida:** toda tarea/actividad del curso que requiera una entrega llevará un documento de entrega **«al estilo de años anteriores»**, que defina **con pelos y señales** lo que se entrega: lista de control y, si procede, plantilla a rellenar. Objetivo: evitar que cada alumno entregue cosas distintas.
- [x] **Primera aplicación — taller de entornos:** creado `02-tratamiento-datos/03-practicas/entrega-entornos.md` (lista de control + plantilla del registro + reglas rápidas) y enlazado desde `00-entornos-hazlo-tu.md`. Estamos **tarde** para esta tarea (pendiente publicar en Moodle), pero el documento queda listo.
- [ ] **Pendiente:** garantizar que **todas** las tareas con entregable tengan su `entrega.md` antes de proponerse al alumnado. Al preparar cada tarea: revisar si ya hay un documento de entrega/criterios y, si no, crear el `entrega.md` (lista o plantilla). Aplicar al resto de tareas del curso.

## Equipo del profesorado: Pixi instalado y uv al día — 2026-10-27

- [x] **Pixi instalado en este equipo** con el instalador oficial (`~/.pixi/bin/pixi`, versión **0.83.0**, `PATH` añadido a `~/.zshrc`). Se instala global a nivel de usuario, no dentro de un entorno conda. Antes de este paso, pixi no estaba presente en esta máquina (las pruebas/doc originales del taller se hicieron en el equipo del instituto).
- [x] **uv actualizado a 0.13.6** vía pipx. La salida intermedia "No module named pip" de `pipx upgrade uv` es ruido de un paso interno; el upgrade completa correctamente (verificado con `pixi`/`uv --version`).
- Siguiente paso: ninguno. Anotación de estado del equipo por si se retoma el taller en esta máquina.

## Decisión docente: R/Titanic como ampliación voluntaria — 2026-10-27

- [x] El profesor deja `02-tratamiento-datos/03-practicas/r_exercises_titanic_with_tests/` fuera del itinerario ordinario por ahora. Se conserva como material guiado de autoaprendizaje para quien quiera aprender más R: código prácticamente resuelto para ejecutar, comprender y modificar, sin entrega obligatoria ni evaluación; actualizado su README.
- [x] `07_entrega_itinerario_R.md` es una propuesta disponible, no una tarea activada. Esta decisión no amplía el bloque breve de R base ni altera el eje pandas de UD2.
- Siguiente paso: ofrecerlo como ampliación voluntaria cuando el profesor lo publique; no incorporarlo a las tareas obligatorias del grupo.

## Cierre de preparación de clase — 2026-10-27

- [x] El profesor da por resuelta la preparación de la próxima clase. Taller de entornos vigente en `02-tratamiento-datos/03-practicas/00-entornos-hazlo-tu.md`; R/Titanic queda como autoaprendizaje voluntario.
- [x] Revisados los cambios pendientes para consolidar esta decisión en la rama `teacher` y sincronizar el repositorio docente. Se mantienen separados los historiales docente y público.
- Se conserva aplazada la reorganización de PDF y material Moodle dentro de cada unidad. La generación del PDF actualizado y la publicación pública/Moodle no se dan por realizadas sin comprobación o confirmación específica.
- Taller ya impartido según confirmación del 2026-10-28. Falta concretar, si procede, los bloques completados por cada equipo; la continuación docente pasa a Matplotlib. La reorganización sigue aplazada.

## Pendiente acordado: todo el material dentro de su unidad — 2026-10-26

- [x] Decisión del profesor: todo el material de una unidad debe localizarse dentro de su carpeta, incluidos fuentes, PDF y archivos destinados a Moodle. La carpeta externa `Moodle/` dispersa el material y dificulta identificar la versión vigente. Buscar coherencia con la organización de los otros módulos.
- [ ] Proponer y acordar una estructura interna sencilla para las versiones publicables de cada unidad; concretar la ubicación de los PDF y cómo mantenerlos sincronizados con su fuente, sin copias divergentes ni necesidad de salir de la unidad.
- [ ] Tras aprobar esa estructura, trasladar el contenido útil de `Moodle/01-UD1/` y `Moodle/02-UD2/` a sus unidades, comprobar versiones y actualizar referencias. Conservar los materiales existentes hasta revisarlos.
- [ ] Revisar en particular `Moodle/02-UD2/03-practicas/00_Entornos_Python_Hazlo_Tu.pdf`: es anterior al taller práctico vigente y necesita regeneración desde `02-tratamiento-datos/03-practicas/00-entornos-hazlo-tu.md`. No dar por publicada la nueva versión en Moodle sin confirmación.
- **Aplazado por indicación del profesor:** ahora solo se registra el pendiente; la reorganización y la generación de PDF se abordarán en otro momento.
- Siguiente paso de este bloque: presentar una propuesta breve de organización dentro de las unidades antes de mover o eliminar archivos.

## Decisión docente: entornos como taller práctico — 2026-10-26

- [x] Sustituido el enfoque anterior por trabajo del alumnado **una herramienta cada vez: instalar/comprobar → configurar → ejecutar ejemplo → probar → modificar y volver a probar**. Se empieza trabajando; las ventajas, inconvenientes y criterios de elección se comparan después de probar.
- [x] Rehechos `02-tratamiento-datos/03-practicas/00-entornos-hazlo-tu.md` y el guion `02-tratamiento-datos/99-profesor/00-GUION_SESION_NOVENA_CLASE_ENTORNOS_PYTHON.md`: **venv + pip → uv → conda → Pixi**, instalación por sistema operativo, carpetas independientes fuera del repositorio, mismo análisis pandas con salidas esperadas y modificación por bloque. Conda deja de ser lectura/simulación; uv deja de ser solo una mención.
- [x] Mantenidos 120 min orientativos, incluidos 10 de descanso; si las instalaciones no caben, se registra el punto real y se continúa la siguiente sesión. No sustituir un bloque pendiente por una demo del profesor. Poetry/pipx/Docker quedan para consulta y uso posterior.
- [x] Entrega: registro de instalación/configuración, intérprete, comandos, salidas y cambios, con bloques completos/en curso/pendientes; valoración binaria de seguimiento, sin penalizar una incidencia como un error de examen.
- [x] Alineados mapa de entornos, manuales Pixi/conda, guía y README de UD2 y README local del paquete Moodle. Los ejemplos pequeños no dependen de ampliar el `pixi.toml` raíz ni de un entorno `ud2` todavía inexistente.
- [x] Validada la nueva versión: ejemplo común ejecutado con total 60 y modificación con total 70, resumen por grupos y `PRUEBA OK`; 46 enlaces locales comprobados; horario continuo 0–120 min verificado; `mkdocs build --strict` y `git diff --check` superados. Esta validación no instala los gestores ni sustituye el ensayo en los equipos del aula.
- [ ] Probar las instalaciones y comandos desde la red/equipos del aula (Windows/macOS/Linux según el grupo), preparar instaladores necesarios y publicar el nuevo enunciado. El paquete Moodle anterior debe regenerarse o sustituirse; no distribuirlo como si ya incluyera este taller.
- Siguiente paso: ensayar la instalación desde los equipos/red del aula, actualizar Moodle desde el nuevo enunciado y recoger qué bloques llegan a completarse realmente en clase.

## Consolidación del trabajo del instituto — 2026-10-26

- [x] Incorporado el traslado del guion de la octava clase a `02-tratamiento-datos/99-profesor/01-GUION_OCTAVA_CLASE_PIA_PANDAS.md`; no se ha eliminado el material.
- [x] Revisados y conservados los cambios importados en los cuatro notebooks pandas: fundamentos incluye nuevas celdas Arrow; EDA sin gráficas y EDA visual conservan las fuentes y añaden salidas; demo avanzada limpia salidas. También se conserva el índice graphify importado.
- [ ] Revisar las nuevas celdas Arrow de `01_pandas_fundamentos.ipynb` antes de usarlas: opción `mode.data_manager` obsoleta, selección de `df`/`df1`, argumento `dtype_backend` y lectura del CSV. Esta consolidación no corrige el trabajo del profesor.
- [x] Consolidado el trabajo importado en `55852a7`, con el traslado del guion reconocido como renombrado.
- Siguiente paso: revisar las celdas Arrow cuando se retome el notebook de fundamentos; la reorganización de entornos se recoge en el bloque siguiente.

## Documentación de entornos centralizada en UD2 — 2026-10-26

- [x] Trasladado `docs/entornos-python.md` a `02-tratamiento-datos/01-teoria/00a-entornos-python.md` y `docs/manual-pixi-pia.md` a `02-tratamiento-datos/01-teoria/00b-manual-pixi-pia.md`. Las rutas antiguas que aparecen en anotaciones de publicación describen el estado histórico, no las fuentes actuales.
- [x] Creado `02-tratamiento-datos/01-teoria/00c-manual-conda-pia.md`: instalación por plataforma, entornos nombrados, canales, YAML, actualización, exportación frente a lockfile, Jupyter/VS Code, pip y resolución de problemas.
- [x] Decisión docente: entornos/Pixi/conda se explican inicialmente en UD2 y se retoman según las necesidades de las unidades posteriores. Pixi sigue siendo la ruta principal; conda es alternativa. La guía específica de ML permanece en UD3 y enlaza a esta base.
- [x] Actualizados los enlaces en README del módulo, inicio web y guía de inicio, README/guía de UD2, guía de proyecto, práctica «hazlo tú», guion de la novena clase y laboratorio de UD3. Actualizado localmente `Moodle/02-UD2/README.md` con las fuentes canónicas; el paquete temporal Moodle permanece ignorado.
- [x] `mkdocs build --strict` superado. Comprobados 22 enlaces locales de los tres manuales, sus tres páginas generadas y presencia en la navegación de UD2. Sin referencias activas a las rutas antiguas en los Markdown versionados (excepto historial de la hoja de ruta e índice graphify).
- [x] Validados los JSON de los cuatro notebooks importados. Ejecutado `graphify update .` (solo AST, sin llamadas LLM): 3961 nodos y 5241 aristas; la extracción semántica de los documentos no se ha regenerado.
- [x] Publicadas las nuevas rutas y manual de conda en el repositorio del alumnado (`origin/main`, `b3071990`), con índices/enlaces actualizados; build estricto validado antes de subir.
- [ ] Actualizar/confirmar los enlaces de Moodle y regenerar el paquete PDF si se reutiliza. Los PDF de `Moodle/02-UD2/` todavía corresponden a la preparación anterior.
- Siguiente paso: decidir la dependencia Matplotlib y confirmar la preparación de Moodle. La publicación pública de las nuevas rutas ya está realizada; no repetirla como pendiente.

## Separación de guías de entornos UD2/UD3 — 2026-10-26

- [x] Separadas las rutas: creada `02-tratamiento-datos/01-teoria/10a-guia-proyecto-python-pixi.md` como guía práctica de proyecto UD2, incluyendo la ruta alternativa conda y su entorno mínimo.
- [x] La guía existente `03-machine-learning/01-teoria/10-guia-proyecto-python-pixi.md` queda identificada como guía específica de ML/UD3; navegación y guion de la novena clase actualizados.
- [ ] Decidir si se declara Matplotlib en `base` o en un entorno/feature específico de UD2 en `pixi.toml`; si se hace, regenerar `pixi.lock`.

## Preparación de Moodle — sesión de entornos UD2 — 2026-10-26

- [x] Alineado el ejercicio con UD2; **actualizado después a taller práctico con proyectos mínimos propios** (venv/pip, uv, conda y Pixi), sin depender de los entornos del repositorio ni de paquetes de ML. La versión anterior basada en preguntas ya está sustituida en la fuente.
- [x] Revisadas la actividad y la documentación de la sesión de entornos UD2 para Linux, macOS y Windows; la ruta `venv` usa activación específica por shell, `python -m pip` y comprobación multiplataforma del intérprete.
- [x] Definido el paquete temporal `Moodle/02-UD2/`: documentación de consulta, guía de proyecto y notebook opcional de ampliación. **Sus PDF/copia de la práctica son anteriores al taller nuevo**: regenerarlos desde las fuentes actuales antes de distribuirlos.
- [ ] Publicar en Moodle el **taller actualizado** y configurar «Entornos Python — hazlo tú» como tarea binaria de registro (hecho/no hecho), permitiendo completar los bloques después de clase. Añadir documentación como consulta y comparación posterior.

## Compatibilidad de estilos Matplotlib — 2026-10-26

- [x] Sustituido el estilo obsoleto `seaborn` por `seaborn-v0_8` en la teoría y el notebook de fundamentos de Matplotlib.

## Revisión de guía de ejemplos pandas — 2026-10-26

- [x] Revisada `02-tratamiento-datos/01-teoria/02-pandas-ejemplos-guia.md`: añadidas explicaciones breves para los bloques de operaciones y advertencias sobre archivos externos, formatos variables y dependencias opcionales.
- [x] Corregido el primer `assign` para conservar `ingresos` en `df` y corregido el cálculo de `crecimiento` para ordenar cronológicamente antes de aplicar `diff()`.

## Ajuste de orden EDA — 2026-10-26

- [x] Corregido el EDA comparativo sin gráficas: Generator reproducible, selección sin repetición de ausentes/extremos, copia original, winsorización bilateral, etiquetas de edad y `observed` explícito, explicación de NumPy y tipos anulables/Arrow sin opciones inexistentes. Salidas antiguas eliminadas.
- [x] Numeración intercambiada: `02_eda_pandas.ipynb` antes de `03_pandas_eda_visualizacion.ipynb`; referencias locales actualizadas. Secuencia: fundamentos → EDA sin gráficas → introducción Matplotlib → EDA visual.
- [x] Moodle: tarea «Hazlo tú — pandas» 454552 publicada con cuaderno, sin nota numérica, entrega el 26-10 a las 18:30 y reentrega. Notebook principal ya disponible. Comparativa visible, fecha 23-10, sin bloqueo de entregas.
- [x] Moodle: ambas copias corregidas y renumeradas publicadas en la carpeta Notebooks (431047); retiradas las versiones anteriores y el ZIP temporal.
- [x] EDA ejecutado completo con pandas 2.3.3 / NumPy 2.2.6, sin FutureWarning: 15 ausentes iniciales, cero tras imputar y todas las edades clasificadas. PyArrow ausente: rama opcional comprobada sin error.
- [x] Cambios públicos consolidados en commit docente `c441d2a`; copia pública limpia preparada en `74a2413d` (worktree `/tmp/pia-public-eda`). Índice graphify actualizado sin llamadas LLM.
- [x] Publicado `74a2413d` en `origin/main` con autorización explícita del profesor; push confirmado (26-10-2026). Solo notebooks y referencias del alumnado.
- Siguiente paso: seguir fundamentos → EDA sin gráficas → Matplotlib → EDA visual. Comprobar el bloque Arrow cuando se disponga de la dependencia.

## Plan inmediato acordado (2026-10-25)

- [x] **Cierre y sincronización:** guion de pandas con R reducido a 10 min, checklist Moodle y sesión de entornos UD2 consolidados en `2f507ebb` y subidos a `teacher/main`. Material público publicado en `origin/main` (`fa74575e`): `docs/entornos-python.md` y `02-tratamiento-datos/03-practicas/00-entornos-hazlo-tu.md`. Los cuadernos «hazlo tú» de pandas y R ya estaban publicados (`79bba3ce`). `mkdocs build --strict` superado. Los guiones y la hoja de ruta permanecen en el repositorio docente.
- [x] **Revisión previa a publicación:** corregida la consulta de versión de Rich con `importlib.metadata`, mantenida la exclusión de dependencias de desarrollo al arrancar el ejemplo Docker y aclarado que manifiestos y lockfiles pueden usarse tanto para experimentar como para desplegar.
- [x] **Clase de pandas / guion de la octava clase:** ya trabajada según confirmación del profesor (2026-10-28); están vistos además EDA, EDA visual y fundamentos de Matplotlib. Las comprobaciones Moodle no se dan por hechas salvo confirmación específica.
- [x] **Taller de entornos / novena clase:** ya impartido según confirmación del profesor (2026-10-28). Conservar el registro individual para concretar qué herramientas completó cada equipo; no repetir la sesión entera como siguiente clase.
- [x] Decidido: el bloque final de R del lunes queda en **10 min** (recordatorio + tabla de correspondencias + filtro/`groupby` en vivo + recordatorio de entrega de la comparativa). **R no es herramienta principal:** se ve para comparar y, más adelante, para gráficas. Los 11 min liberados pasan a ausentes (128–148) y mini-práctica (158–180).

## Resultado real de la sexta clase y preparación de la siguiente (2 h) — 2026-10-21

### Cierre y publicación — 2026-10-21

- [x] Creado el guion de 2 h `01-fundamentos-python/99-profesor/07-GUION_SEPTIMA_CLASE_PIA_R_COMPARATIVA_PANDAS.md`; material consolidado en `359f1924` y subido a `teacher/main`.
- [x] Publicada la guía de instalación R/VS Code y sus enlaces en `origin/main` (`1bfdfd91`). Build estricto de MkDocs superado.
- [x] **Incidencia de publicación resuelta (rama):** se ejecutó por error `git push origin teacher`, subiendo material docente a la rama `teacher` del repositorio público (`359f1924`). Se ha **borrado la referencia `origin/teacher`** (`git push origin --delete teacher`); `origin` queda solo con `main`. El commit `359f1924` sigue recuperable por hash en el almacén de GitHub (no purgado), decisión de purgado de historial quedaría aparte y requiere coordinación. La rama local `teacher` y `teacher/main` (docente) no se han tocado e intactas.

**Siguiente paso de mantenimiento:** revisar si procede una purga mayor del historial de la rama `origin/teacher` borrada (el commit `359f1924` sigue recuperable por hash). El trabajo docente para la próxima clase está preparado; Moodle conserva los pendientes indicados abajo.

### Sesión 6 (20-10) — lo realmente impartido

- [x] **EDA con NumPy visto en su totalidad** usando el recorrido del guion (estructura, ausentes, filtros, IQR y conclusión), sobre el dataset de empleados.
- [x] **Creado un nuevo notebook para que el EDA lo hagan los alumnos:** `01-fundamentos-python/03-practicas/16-eda_numpy_edificios.ipynb`, con dataset sintético de edificios y ejercicios sin soluciones (indexado, máscaras, faltantes, IQR, `np.where`, grupos, escalado, correlaciones, resumen y exportación `.npz`). Está enlazado en el README de prácticas. **Pendiente: decidir su publicación/distribución en Moodle.**
- [~] **R no llegó a verse con las herramientas previstas.** Los alumnos intentaron instalar **RStudio**, pero la página de descarga devolvía un XML en lugar de comenzar la descarga. Como alternativa se pasó a **instalar R directamente desde CRAN** y a **instalar los plugins de VS Code para R**. La introducción a R en sí (sintaxis, `data.frame`, resumen) quedó para esta próxima sesión.
- [x] Pandas: la parte tratada previamente (Series, DataFrame, inicio de indexación) aún no se ha ampliado; sigue pendiente el repaso y la continuación planificada.

### Decisión: R local (RStudio o VS Code) si está listo; si no, Google Colab

- [x] **Estado del alumnado heterogéneo:** algunos ya tienen R instalado y también RStudio; otros eligieron VS Code y siguen con **plugins, kernels y dependencias de R no satisfechas**.
- [x] **Decisión para el lunes:** si el grupo tiene el entorno local resuelto, **tiramos por local** (RStudio para unos, VS Code+IRkernel para otros). Si una parte relevante sigue sin dependencias de R, **no se dedica la clase a instalar**: se usa **Google Colab con kernel R** (`https://colab.research.google.com/notebook#create=true&language=r`) desde el navegador, subiendo el notebook `06_introduccion_R_fundamentos.ipynb`.
- [x] Añadida la vía Colab al guion `99-profesor/07-GUION_SEPTIMA_CLASE_PIA_R_COMPARATIVA_PANDAS.md` (plan local vs. Colab, comprobación con `R.version.string`, pérdida de paquetes/archivos al reiniciar el entorno) y como material respaldo antes de clase.

### Decisión metodológica: notebook en directo con predicción antes de ejecutar (2026-10-21)

- [x] **Problema detectado:** el alumnado se desconecta durante la teoría y los ejemplos; la secuencia actual (explicar teoría → ejemplos → tareas) favorece la atención pasiva.
- [x] **Opción elegida (4): notebook en directo compartido y predicción antes de ejecutar.** Cada alumno ejecuta las celdas a la vez en su equipo; antes de cada celda se formula un «chequeo de predicción» («¿qué salida esperas aquí?») y se ejecuta después, para comparar lo esperado con lo real. La teoría se convierte en una secuencia de pequeños pasos ejecutables.
- [x] **Opción 3 en la recámara:** celdas de código vacías que el alumnado rellena durante la explicación (ya usada en `16-eda_numpy_edificios.ipynb`). Disponible como refuerzo si la opción 4 se agota.
- [x] **Opción 5 descartada por ahora:** reorganizar cada unidad por mini-proyectos. No da tiempo a modificar todo el material preparado en los últimos meses; se valoraría otro curso u otra unidad.
- [x] Aplicar la opción 4 a los guiones de clase (empezando por el de la séptima) anotando los chequeos de predicción en los bloques R, comparativa y pandas.

**Siguiente paso:** ajustar `99-profesor/07-GUION_SEPTIMA_CLASE_PIA_R_COMPARATIVA_PANDAS.md` con los chequeos de predicción; extender el patrón a los próximos guiones sin rehacer el material ya preparado.

## Decisión previa: instalar R y usar notebooks R en VS Code, sin RStudio

- [x] Documentada la ruta de arranque (instalar R desde CRAN, conectar kernel R en VS Code mediante Jupyter/IRkernel) en `01-fundamentos-python/05-recursos/guia-instalacion-r-vscode.md`. Incluye pasos, comprobación, uso de notebooks con kernel R y problemas frecuentes (página de RStudio con XML, `R` sin `PATH`, kernel no visible, `IRkernel::installspec` sin jupyter).
- [x] Enlazada la guía desde `01-fundamentos-python/01-teoria/09-guia-r-complementario.md`, desde la tabla de teoría (`README.md`, fila 15) y desde el README de la unidad.
- [x] **Comprobado el kernel R en VS Code:** el notebook `06_introduccion_R_fundamentos.ipynb` se ejecutó con el kernel `R (r-env)` (`ir-r-env`, versión R 4.3.3) y celdas con `languageId: r`; las de la introducción (variables, operadores, control, funciones, estructuras) quedan con salidas. **Quedan por ejecutar** solo las dos celdas del bloque ampliado: `r-ausentes-codigo` y `r-vectorizadas-codigo`. Añadida la progresión guiada (12 celdas Markdown) y comprobada la versión R Markdown `.Rmd`.
- [ ] **Antes de la próxima clase:** el alumnado debe instalar R y registrar el kernel (la guía va al comienzo de la clase para hacerlo). Quien siga sin resuelto usa Colab.
- [x] Creada la versión `01-fundamentos-python/02-ejemplos/06_introduccion_R_fundamentos.Rmd`, compatible con RStudio/`knitr`, con el contenido ampliado de R base. Se conserva y sigue enlazado el notebook `.ipynb` para VS Code. La guía de instalación explica ahora ambas rutas; el renderizado HTML completo con RStudio/`rmarkdown` queda pendiente porque `rmarkdown` no está instalado en este entorno.

### Próxima clase (2 h) — plan

El tiempo de la sesión previa queda muy repartido: lo que no se llegó a hacer (R, comparativa, repaso inicial de pandas) pasa a esta sesión de **2 horas**, más corta que la de 3 horas planeada.

1. **Arranque (instalar R + VS Code):** seguir `05-recursos/guia-instalacion-r-vscode.md` para instalar R, los plugins de VS Code (R y Jupyter) y registrar IRkernel. Un primer notebook R con kernel seleccionado. Todo el ritmo de esta sesión está en `99-profesor/07-GUION_SEPTIMA_CLASE_PIA_R_COMPARATIVA_PANDAS.md`.
2. **Introducción breve a R** con `01-teoria/09-guia-r-complementario.md` y `02-ejemplos/06_introduccion_R_fundamentos.ipynb`: vectores, `data.frame`, resumen (sin bucles/funciones completas ni paquetes nuevos).
3. **Comparativa de lenguajes y formatos** (entregable): `04-evaluacion/comparativa-lenguajes-formatos-ia.md` (subir/habilitar tarea en Moodle) usando el R recién visto como referencia frente a Python.
4. **Repaso de lo primero de pandas:** Series, DataFrame como conjunto de columnas/Series e inicio de indexación, antes de continuar con `loc`/`iloc`, filtros y transformaciones.

**Siguiente paso:** la comparativa **ya está encargada** al alumnado. El notebook 16 ya está publicado en el repositorio del alumnado; confirmar su distribución en Moodle. Guion corto de 2 h en `01-fundamentos-python/99-profesor/07-GUION_SEPTIMA_CLASE_PIA_R_COMPARATIVA_PANDAS.md` y guion de la octava clase (3 h, pandas + comparación R al final) en `02-tratamiento-datos/99-profesor/01-GUION_OCTAVA_CLASE_PIA_PANDAS.md`.

### Decisión: carpeta de entregas y correcciones (2026-10-21)

- [x] Las entregas del alumnado y su corrección se guardan en `01-fundamentos-python/99-profesor/00-entregas-y-correcciones/`, separadas de los instrumentos de `04-evaluacion/` (cuestionarios GIFT, rúbricas, checklist).
- [x] Se descarta renombrar `04-evaluacion/` y se descarta guardar entregas ahí: mezclaría instrumentos con trabajo interno y esa ruta se usa en preparación/publicación.
- [x] Por estar bajo `99-profesor/`, la carpeta queda fuera del repositorio público (`.gitignore`) y solo vive en `teacher`.
- [x] Estructura: subcarpeta por actividad/entrega (p. ej. `UD1-comparativa/`, `UD1-ejercicios-numpy/`) con `registro-correccion.md` cuando proceda. Documentada en un `README.md` dentro de la carpeta.

### Decisión: guion de la octava clase (3 h) y ubicación de R (2026-10-25)

- [x] Creado el guion de **180 min**, actualmente en `02-tratamiento-datos/99-profesor/01-GUION_OCTAVA_CLASE_PIA_PANDAS.md`: pandas desde cero (Series/DataFrame, selección y `.loc`/`.iloc`, transformaciones, `groupby`, ausentes e I/O) y, **al final**, comparación R ↔ pandas sobre los mismos datos y operaciones.
- [x] **Decisión: R va al final, no al principio.** Pandas es el contenido nuevo y necesita la atención fresca inicial; R se acaba de ver y un recordatorio aislado no tiene referencia con la que compararse; al final, con pandas ya trabajado, la comparación lado a lado tiene sentido y prepara la comparación de gráficas Python/R prevista para UD2.
- [x] **Ajuste 2026-10-25: R no es herramienta principal y el bloque final baja a 10 min.** Se limita a recordar la comparativa, proyectar la tabla de correspondencias y ejecutar filtro y `groupby` en R frente a pandas. El código completo queda como referencia y en `06_R_hazlo_tu.ipynb`; no se recorre el temario de R. R vuelve cuando se vean gráficas.
- [x] Si el grupo llega sin R resuelto, el bloque final se hace como **demostración proyectada o con Colab**, sin dedicar la clase a instalaciones.
- [x] **La comparativa ya está encargada al alumnado y en curso:** en la octava clase no se reabre ni se le dedica tiempo; se recogerá y corregirá después en `00-entregas-y-correcciones/`.
- [x] Se mantiene el método de **notebook en directo con chequeo de predicción** antes de ejecutar; el guion incluye chequeos en los cinco bloques de pandas y en la comparación con R.
- [x] **Teoría breve engarzada:** cada bloque de pandas sigue el patrón **teoría mínima (3–5 min) → notebook en directo (10–15 min) → «hazlo tú» (5 min)**. La teoría es un encuadre corto, no clase magistral.
- [x] **Un cuaderno «hazlo tú» por notebook, preparados de antemano:** `02-tratamiento-datos/03-practicas/01_pandas_hazlo_tu.ipynb` (5 bloques + ticket) y `01-fundamentos-python/03-practicas/06_R_hazlo_tu.ipynb` (R base + comparación). Se usan los que correspondan a los notebooks que se impartan.
- [x] **Valoración del cuaderno: binaria (hecho / no hecho).** Entregarlo en Moodle al final de clase **acredita asistencia**; que esté completo acredita **atención/seguimiento**. No se corrige acierto ni se usa como prueba; sirve para decidir si procede subir nota por participación. Soluciones docentes en `02-tratamiento-datos/99-profesor/01_pandas_hazlo_tu_SOLUCIONES.ipynb` y `01-fundamentos-python/99-profesor/03-practicas-soluciones/06_R_hazlo_tu_SOLUCIONES.ipynb`.
- [ ] **Comprobaciones docentes:** confirmar el punto real alcanzado en la séptima clase respecto a R y ajustar los casos previstos en el guion; comprobar `pyarrow` si se va a enseñar Parquet. La tarea «Hazlo tú — pandas» ya está publicada en Moodle (454552), como consta en el bloque de ajuste EDA; no queda pendiente volver a subirla.

### Decisión: sesión de entornos de Python en UD2 (2026-10-25)

- [x] Creado y después **rehecho como taller práctico** el guion de la novena clase, de **120 min orientativos**: instalar/configurar/ejecutar/probar/modificar venv+pip, uv, conda y Pixi; comparación al final. El reparto anterior con teoría inicial y demos ya no es el vigente.
- [x] Creado el documento público de entornos, actualmente `02-tratamiento-datos/01-teoria/00a-entornos-python.md`, como base de la sesión. **No duplica los manuales:** enlaza al manual de Pixi `00b-manual-pixi-pia.md`, al manual de conda `00c-manual-conda-pia.md`, a la guía de inicio y a las guías específicas de proyecto UD2 y ML/UD3.
- [x] Creado y después sustituido por el taller entregable `02-tratamiento-datos/03-practicas/00-entornos-hazlo-tu.md`: instalación y pruebas de las cuatro opciones, registro de evidencias y comparación posterior. Conserva **valoración binaria (hecho/no hecho)**, como los cuadernos «hazlo tú».
- [x] **Ubicación decidida: UD2, no UD3.** En UD1 el alumnado aún está aprendiendo las herramientas; en UD2 ya ha usado NumPy y pandas y puede ver el conflicto real (NumPy 2/pandas 2.2 del curso frente a NumPy <1.27/pandas <2.2 de PyCaret), además de herramientas distintas para tareas parecidas.
- [x] Decisión de alcance: se conserva el manual general de Pixi y se crea una guía breve específica de proyecto UD2, sin duplicarlo; la guía existente queda para ML/UD3.
- [x] Añadido el eje **experimentar / desplegar** al documento de consulta: las herramientas pueden participar en ambos según su uso. En el guion práctico vigente solo se sitúan Poetry/pipx/Docker brevemente al cerrar; el antiguo bloque expositivo de despliegue se ha retirado para dar tiempo a ejecutar.
- [x] Aclarado en el material que `poetry export` es plugin desde Poetry 2.0 y que `pip freeze` de un entorno de clase no es un lock de producción.
- [x] Actualizada la explicación de conda/mamba: conda 23.10+ usa `conda-libmamba-solver` por defecto; `mamba` y `micromamba` se mantienen como interfaces alternativas, sin exigir su instalación al alumnado.
- [x] Fecha prevista para la sesión de entornos: martes 2026-10-27, en UD2, después de la clase de pandas.
- [ ] **Antes de impartirla:** comprobar instaladores, conectividad y permisos del aula, ensayar los cuatro proyectos mínimos y publicar el taller actualizado en Moodle; registrar incidencias y continuación real tras la clase.

## RETOMAR EN EL ORDENADOR DEL INSTITUTO — antes de clase del 20-10-2026

La preparación está terminada y publicada en GitHub; **la importación/publicación en Moodle aún no está hecha**. Este es el orden de trabajo pendiente:

1. [ ] **Comprobar sincronización en el instituto.** Esperar a que Unison termine y revisar `git status --short`. Trabajar en la rama docente `teacher` y comprobar que contiene la ampliación de cuestionarios y el guion actualizado (material en `f0032c94`, cierre en `808a97ca` o posteriores). Si hay cambios locales, revisarlos antes de actualizar desde GitHub. No mezclar el historial docente en `main` del alumnado.
2. [x] **Importar en Moodle los tres bancos actualizados** (ya subidos por el profesor), desde `01-fundamentos-python/04-evaluacion/`:
   - `cuestionario-numpy.gift`: **25 preguntas**.
   - `cuestionario-eda-numpy.gift`: **20 preguntas**.
   - `cuestionario-numpy-completo.gift`: **18 preguntas**; 15 de práctica de código y 3 en **Álgebra consulta UD3**.
   - Comprobar categorías, recuentos, respuestas cortas/variantes y retroalimentación. Evitar duplicados si se reimportan bancos previos. Crear/actualizar los recursos de cuestionario, ajustar acceso y visibilidad, y probar con rol de estudiante. Mantener álgebra fuera del repaso obligatorio y activar EDA después de su ejemplo. No publicar los GIFT como archivos descargables.

   **Recursos de cuestionario creados en Moodle (uno por GIFT):**
   - [x] **Cuestionario NumPy** (desde `cuestionario-numpy.gift`, 25): conocimientos base, disponible desde el momento en que se haya visto NumPy.
   - [x] **Cuestionario EDA NumPy** (desde `cuestionario-eda-numpy.gift`, 20): activar **después** del ejemplo guiado de EDA; lo acompaña como recurso el notebook `03-practicas/16-eda_numpy_edificios.ipynb`.
   - [x] **Cuestionario NumPy completo** (desde `cuestionario-numpy-completo.gift`, 18): 15 de código en el mismo orden que `03-practicas/15-ejercicios_numpy_completo.ipynb` + 3 de álgebra en categoría consulta UD3, separadas del repaso obligatorio. Las respuestas cortas comparan texto, no ejecutan Python.
   - [x] El profesor confirma que los **tres recursos de cuestionario ya están subidos** y que en la **explicación de cada cuestionario** se ha anotado que las preguntas **versan sobre los notebooks correspondientes**.

   **Materiales de apoyo a colocar como recursos junto a cada cuestionario** (opcional, no son el cuestionario en sí): `15-ejercicios_numpy_completo.ipynb` (acompaña al completo), `16-eda_numpy_edificios.ipynb` (acompaña al EDA), `09_eda_numpy.ipynb` (referencia del EDA de empleados). **[x] El profesor confirma que los notebooks correspondientes ya están descargados/publicados en Moodle.**
3. [x] **Publicar la comparativa y habilitar su entrega para hacerla en clase** (el profesor confirma que **ya la encargó**; el alumnado la está haciendo). PDF preparado: `Moodle/01-UD1/03-practicas/comparativa-lenguajes-formatos-ia.pdf`. Fuente entregable, sin observación docente: `01-fundamentos-python/04-evaluacion/comparativa-lenguajes-formatos-ia.md`. Mostrar plazo, formatos admitidos y lugar de entrega. **`Moodle/` está ignorada por Git: comprobar que el PDF haya llegado con Unison; si falta, recuperarlo/regenerarlo desde la fuente, no asumir que vendrá de un pull.**
4. [ ] **Preparar el inicio de R y abrir el guion docente:** `01-fundamentos-python/99-profesor/06-GUION_SEXTA_CLASE_PIA_EDA_NUMPY_PANDAS.md`. Comprobar R en el equipo del profesor; si falta en los equipos del alumnado, usar demostración sin instalar durante la clase. Plan: R breve → comparativa entregable → EDA NumPy → pandas. Confirmar acceso a los notebooks EDA y pandas.
5. [ ] **Después de clase:** marcar aquí lo importado/publicado realmente, registrar entrega de la comparativa y punto alcanzado en pandas, y actualizar `NOTAS_PROXIMA_SESION.md`. No marcar Moodle como completado solo por tener archivos locales o por estar en GitHub.

**Recordatorio posterior:** cuando se impartan gráficas en Python (UD2), hacer ejemplos equivalentes en R y comparar código y resultados sobre los mismos datos. No corresponde a la introducción breve de mañana.

## Preparación para mañana: cuestionarios, R y actividad entregable — 2026-10-19

- [x] Ampliado `01-fundamentos-python/04-evaluacion/cuestionario-numpy.gift`: de 10 a **25 preguntas**. Añadidas interpretación de tipos/memoria, cortes 2D, ejes, `keepdims`/`newaxis`, máscaras compuestas, selección, límites, vistas/copias, índices de ordenación, concatenación/apilado, ufuncs, redondeo e I/O básico.
- [x] Ampliado `cuestionario-eda-numpy.gift`: de 10 a **20 preguntas**. Añadidas media/mediana, escalado/estandarización, histograma, frecuencias, correlación/covarianza, distribuciones, muestreo y correspondencia fila-etiqueta. Actualizada la semilla al `Generator` moderno y aclarado el feedback de `np.where(x)`.
- [x] Mantenidas las **18 preguntas** del banco de código, con variantes habituales de respuesta para reducir rechazos por espacios o sintaxis equivalente. Separadas mediante categorías GIFT las preguntas 13–15 de álgebra para consulta/UD3; las otras 15 pertenecen al núcleo actual. No se garantiza aceptación de toda expresión Python equivalente: Moodle compara texto.
- [x] Total de los tres bancos: **63 preguntas**, incluidas **25 nuevas**. Verificados identificadores únicos, delimitadores, alternativas, feedback y categorías; contrastados numéricamente los resultados/propiedades de las 25 nuevas. Falta validar la importación en Moodle.
- [x] Preparado para alumnado el enunciado canónico `04-evaluacion/comparativa-lenguajes-formatos-ia.md`, conservando su ruta: retirado el apartado «Observación docente» y añadidos caso concreto, instrucciones/plantilla de entrega, fuentes/declaración de IA y ejemplo XML/HTML para RA1.f. La observación docente pasa al guion privado. Actualizado el README de evaluación.
- [x] Generado el PDF entregable `Moodle/01-UD1/03-practicas/comparativa-lenguajes-formatos-ia.pdf` (paquete local ignorado), comprobado texto y ajuste de tablas a la página.
- [x] Ajustado el guion `99-profesor/06-GUION_SEXTA_CLASE_PIA_EDA_NUMPY_PANDAS.md`: R base 5–20 min, comparativa en clase 20–55, EDA NumPy 55–85 y pandas después, con pausa y mini-práctica. Ausentes/agrupaciones pasan a ampliación para que las tres horas sean viables. Ejecutados ocho bloques Python y un ejemplo R; comprobadas las rutas.
- [ ] **Mañana, 20-10, antes de clase: subir/importar los tres cuestionarios NumPy actualizados a Moodle**, comprobar categorías/recuentos/feedback y publicar los recursos que procedan. No subir el GIFT fuente como archivo visible. Excluir álgebra de UD3 del repaso obligatorio y activar EDA tras el ejemplo.
- [ ] **Mañana, 20-10: subir el PDF de la comparativa y habilitar su tarea de entrega** para realizarla en clase después de la introducción a R; comprobar plazo y acceso del alumnado.
- [x] Registrada también la decisión de comparar gráficas Python/R al impartir visualización en UD2. Ese trabajo queda pendiente para ese bloque, no para mañana.

- [x] Consolidado el material completo en `teacher/main` (`f0032c94`). Publicados solo el enunciado del alumnado y el README de evaluación en `origin/main` (`0e13064a`); bancos GIFT y guion permanecen privados. MkDocs `--strict`, comprobación de navegación pública y `git diff --check` superados.

**Siguiente paso:** mañana, importar/probar los bancos y publicar la comparativa/tarea en Moodle antes de clase. La preparación y publicación en GitHub ya están completadas; Moodle sigue pendiente.

## Decisión docente — visualización comparada Python/R (2026-10-19)

- [x] Acordado con el profesor que, cuando se trabajen las gráficas en Python, también se harán ejemplos equivalentes en R y se compararán código y resultados con los mismos datos y preguntas de análisis.
- [ ] Al preparar el bloque de visualización de UD2, incorporar la comparación Python/R: tipos de gráfico, sintaxis, etiquetas, tratamiento de datos y lectura del resultado. Elegir las herramientas concretas de R al preparar ese bloque; no se presupone hoy un paquete nuevo.
- [x] La introducción breve de R de mañana se limita a vectores, operaciones, `data.frame` y un resumen. La comparación gráfica queda para el bloque de visualización, no para la sesión del 20 de octubre.

**Siguiente paso:** recuperar esta decisión al preparar las clases de gráficas de UD2.

## Revisión de cobertura de cuestionarios NumPy — 2026-10-19 (diagnóstico previo a la ampliación)

- [x] Contrastados los tres bancos específicos con los ejemplos NumPy 05–13 y el avance comunicado: `04-evaluacion/cuestionario-numpy.gift` (10 preguntas conceptuales), `cuestionario-eda-numpy.gift` (10 preguntas) y `cuestionario-numpy-completo.gift` (18 respuestas cortas). Total: **38 preguntas específicas**. El cuestionario base de Python añade una pregunta general sobre el propósito de NumPy, pero no cubre los huecos avanzados.
- [x] **Diagnóstico: cobertura parcial, no completa respecto a los materiales trabajados.** El banco «completo» acompaña los 18 ejercicios, pero solo pregunta una operación por ejercicio. Una función mencionada en feedback o como distractor no se considera evaluada directamente. Ejemplo: la pregunta 17 pide solo el percentil 25, no histograma, covarianza, correlación ni valores únicos del ejercicio 17.
- [x] Bien cubiertos: concepto de `ndarray`, creación y conversión de tipos, `shape`/`reshape`, suma/media por eje 0, vectorización básica, reglas de broadcasting, máscaras simples, semilla/Generator y normal, permutación/split y detección elemental de NaN/IQR.
- [x] Huecos esenciales detectados: cortes y selección 2D más allá de una columna; ejes 0/1, `keepdims` y `newaxis`; condiciones compuestas con `&`/`|` y paréntesis; `where`/`select`/`clip`; efecto de modificar vistas frente a copias; `sort`/`argsort`/`argmax`; concatenación/apilado; resultados de `reduce`/`accumulate`/`outer`; redondeo, histogramas/`bincount`/`unique`; correlación/covarianza e interpretación; comparación media/mediana/desviación y escalado. No hace falta una pregunta por función, pero sí cubrir estas capacidades con situaciones representativas.
- [x] Cobertura parcial de bloques secundarios: aleatoriedad pregunta generador, normal y permutación, pero no `choice` con probabilidades, distinción `shuffle`/`permutation` ni interpretación de distribuciones. I/O pregunta solo `save`; faltan recuperación y diferencias básicas `.npy`/`.npz`/CSV. Las ampliaciones de distribuciones y formatos se ajustarán a lo efectivamente impartido, no a toda la biblioteca.
- [x] Separado el alcance temporal: preguntas 13–15 del banco completo (producto matricial, norma y `solve`) corresponden al material de consulta/UD3. El EDA previsto para el 20 de octubre todavía no consta como impartido: sus preguntas se activarán tras trabajarlo, sin contabilizarlo como hueco de una clase ya dada.
- [x] Comprobación estática: 10 + 10 + 18 identificadores y bloques de respuesta. Sin nuevos errores graves de respuesta detectados en esta lectura. Sigue pendiente la importación real en Moodle; las respuestas cortas literales no ejecutan Python ni admiten automáticamente todas las expresiones equivalentes.
- [x] Mejora de redacción localizada para una futura edición: en EDA 06, `np.where(x)` sí es una llamada válida que devuelve índices de elementos no nulos; no selecciona los valores mayores de 4. EDA 05 usa la semilla global antigua, válida pero menos alineada con el `Generator` moderno trabajado. No se han modificado los bancos durante esta revisión.
- [x] Ampliación encargada y realizada en este turno: 25 preguntas nuevas en los dos bancos existentes; álgebra separada por categoría y EDA asociado a su momento de clase. El diagnóstico de 38 preguntas anterior es la situación previa, sustituida por los recuentos 25+20+18 de la preparación actual.

**Siguiente paso recomendado:** importar y validar los tres bancos actualizados en Moodle, tal como figura en los pendientes de mañana. La ampliación de cobertura está completada.

## Próxima clase — EDA NumPy y pandas (preparada el 2026-10-19)

- [x] Registrado el avance real comunicado por el profesor: NumPy está prácticamente terminado. Pandas ya se había iniciado con Series, DataFrame e inicio de indexación.
- [x] Creado `01-fundamentos-python/99-profesor/06-GUION_SEXTA_CLASE_PIA_EDA_NUMPY_PANDAS.md` para el 2026-10-20. Plan actualizado: 3 horas con R breve, comparativa entregable, EDA NumPy de cierre (30 minutos) y transición usando los mismos datos a pandas. Prioridad en pandas: `loc`/`iloc`, filtros y columnas calculadas; ausentes/agrupación solo si hay margen.
- [x] Revisado el EDA existente: el guion aclara nombres y tipos en arrays homogéneos, selección aleatoria sin reemplazo, interpretación de valores fuera de escala y atípicos, y conservación de originales. Incluye un recorrido ejecutable sin la celda de conversión Jupytext del cuaderno antiguo.
- [x] Verificación inicial: siete bloques Python y seis rutas; tras añadir R se ejecutaron ocho bloques Python y un ejemplo R. Los notebooks públicos existentes se mantienen; el enunciado entregable sí se actualiza en la preparación posterior.
- [x] Actualizado `NOTAS_PROXIMA_SESION.md` para sustituir la antigua preparación NumPy/JAX por el estado real y el guion de mañana. Guion y continuidad quedan solo en el repositorio docente.

**Siguiente paso:** comprobar disponibilidad de los recursos antes de clase e impartir el EDA de cierre y pandas. Registrar después el punto real alcanzado en UD2; no volver a planificar un repaso completo de NumPy.

## Revisión tras Unison — 2026-10-19

- [x] Revisados los tres commits incorporados desde el instituto (`2952f991`, `4e89ea72`, `59cf253c`) y las modificaciones locales de los notebooks 10, 12 y 13. Se conservan las explicaciones y las salidas de clase.
- [x] Corregido `03-practicas/15-ejercicios_numpy_completo.ipynb`: saltos de línea Markdown, variable `a` explícita, instrucciones de indexado/correlación, demostración efectiva de vista y copia (99 y −1), `int64` para la suma de cuadrados y test de tiempos sin exigir aceleración mínima. Los ejercicios 13–15 quedan identificados como consulta para UD3.
- [x] Corregidos en `02-ejemplos/13_numpy_ufuncs_estadistica_avanzado.ipynb` dos encabezados que se renderizaban como código y una descripción que prometía una normalización inexistente. En el notebook 12 se usan archivos temporales aislados y se cierra el `.npz` con `with`.
- [x] Reparado `04-evaluacion/cuestionario-numpy-completo.gift`: retroalimentación general dentro de las llaves y caracteres de sintaxis escapados. El README remite al cuestionario de Moodle, sin enlazar la fuente docente.
- [x] Ejecutados con `nbclient` los ejemplos 10–13; los 18 ejercicios y sus tests pasan con soluciones inyectadas solo en memoria. Comprobada la estructura de las 18 preguntas GIFT; sigue pendiente su importación real en Moodle.
- [x] Retirada del seguimiento la caché restante de `graphify-out/cache/`, conservada en disco e ignorada; el grafo permanece en el repositorio docente.

- [x] Revisión consolidada y subida al remoto docente en `10050fbe`. Publicado en `origin/main` el subconjunto del alumnado en `9e346eef`: renumeración, teoría, ejemplos 10–14, gráficas de aleatoriedad, cuaderno integral de ejercicios e índices. GIFT, guiones, soluciones y grafo permanecen en el remoto docente.
- [x] `mkdocs build --strict` y `scripts/check_public_unit_links.py` superados en la rama pública: 12 unidades, 60 secciones y cero enlaces internos rotos. `git diff --check` sin incidencias.

**Siguiente paso:** importar y probar el cuestionario corregido en Moodle; actualizar allí los notebooks si se distribuyen mediante el paquete temporal. La preparación local o la publicación en GitHub no acredita su actualización en Moodle.

## Cuaderno integral de ejercicios y cuestionario NumPy — 2026-10-19

## Cuaderno alternativo de ejercicios NumPy — 2026-10-20

- [x] Creado y renombrado `01-fundamentos-python/03-practicas/16-eda_numpy_edificios.ipynb` para el alumnado: EDA con dataset sintético reproducible de consumo energético de edificios, con columnas y contexto distintos del cuaderno de empleados.
- [x] Incluidos ejercicios sin soluciones sobre indexado, máscaras, faltantes, IQR, `np.where`, agregaciones por grupos, escalado, correlaciones, resumen estadístico y exportación `.npz`, con comprobaciones `assert`.
- [x] Añadido el nuevo notebook al índice de `01-fundamentos-python/03-practicas/README.md`.
- [x] Validado localmente el JSON y la sintaxis de las celdas de código; queda pendiente decidir su publicación/importación en Moodle si se distribuye como material adicional.

- [x] Creado `01-fundamentos-python/03-practicas/15-ejercicios_numpy_completo.ipynb` con **18 ejercicios** que recorren fundamentos y contenidos avanzados de NumPy. Cada uno incluye enunciado Markdown, datos iniciales cuando hacen falta, celda de respuesta vacía y tests con `assert`; los ejercicios de broadcasting, vistas/copias, aleatoriedad, distancias, ufuncs e I/O incluyen pistas.
- [x] Creado `01-fundamentos-python/04-evaluacion/cuestionario-numpy-completo.gift` con **18 preguntas de código**, una por ejercicio y en el mismo orden. Cada opción incluye retroalimentación para que el cuestionario acompañe al trabajo en el notebook.
- [x] Enlazado el notebook desde prácticas y descrito el cuestionario de Moodle desde evaluación, sin enlace público al GIFT docente. Las soluciones del notebook se probaron junto con los tests: los 18 conjuntos pasan; la revisión posterior corrige presentación e instrucciones y vuelve a verificarlos.
- [x] Actualizado el grafo Graphify tras añadir los materiales: 3.793 nodos, 5.099 enlaces, 430 comunidades y 61 hiperconexiones; comprobado que no hay extremos de enlace ausentes. MkDocs `--strict` terminó con código 0.
- [x] El GIFT contiene respuestas y retroalimentación con soluciones de referencia; se conserva en el remoto docente privado y no se publica como archivo fuente en `origin/main`. La entrega del cuestionario al alumnado se hará mediante Moodle.

**Siguiente paso:** importar el GIFT en Moodle para validar el formato de la plataforma y probar la secuencia con una cuenta de estudiante; el alumnado debe tener disponibles ambos recursos.

## Renumerado de los materiales avanzados de NumPy — 2026-10-19

Para que cada documento de teoría `.md` y su notebook guiado compartan el mismo número de archivo, se renumeró el bloque avanzado de NumPy:

- **Casos prácticos**: `07c-casos-practicos-numpy.md` → `10-numpy-casos-practicos.md` (emparejado con el notebook `10_numpy_casos_practicos.ipynb`, ya numerado 10).
- **Aleatoriedad**: el notebook `12_numpy_aleatoriedad_avanzado.ipynb` → `11_numpy_aleatoriedad_avanzado.ipynb` (el `.md` ya era `11-numpy-aleatoriedad-avanzado.md`).
- **Entrada/salida**: el notebook `13_numpy_io_archivos_avanzado.ipynb` → `12_numpy_io_archivos_avanzado.ipynb` (el `.md` ya era `12-numpy-io-archivos-avanzado.md`).
- **Ufuncs/estadística**: el notebook `14_numpy_ufuncs_estadistica_avanzado.ipynb` → `13_numpy_ufuncs_estadistica_avanzado.ipynb` (el `.md` ya era `13-numpy-ufuncs-estadistica-avanzado.md`).
- **Álgebra lineal avanzada**: tanto el `.md` `10-numpy-algebra-lineal-avanzado.md` como el notebook `11_numpy_algebra_lineal_avanzado.ipynb` pasan a **14** (`14-numpy-algebra-lineal-avanzado.md` y `14_numpy_algebra_lineal_avanzado.ipynb`), quedando como material de consulta/UD3 tras la serie.

Resultado final (pares alineados): casos=10, aleatoriedad=11, io=12, ufuncs=13, álgebra=14. Se actualizaron las referencias en `01-teoria/README.md`, `docs/unidades/ud01.md`, `NOTAS_PROXIMA_SESION.md`, guiones 04/05 de clase, README del paquete Moodle y los enlaces internos de los propios `.md`. Los notebooks renombrados son JSON válidos (renombrados con `git mv`).

**Siguiente paso:** regenerar los PDF del paquete Moodle de UD1 con los nuevos nombres de origen si se publica el material en Moodle.

## Mejoras al notebook avanzado de aleatoriedad — 2026-10-19

- [x] Añadidas a `01-fundamentos-python/02-ejemplos/11_numpy_aleatoriedad_avanzado.ipynb` las **gráficas de las distribuciones**: una figura 2×3 (15×8) con histogramas de las continuas (Uniforme, Normal, Exponencial) y barras de frecuencias de las discretas (Binomial, Poisson, enteros uniformes), todo con `default_rng(0)` y 10 000 muestras.
- [x] Añadida la sección **"Dataset 2D: barajar bien vs. mal"** con ejemplo didáctico: muestra el fallo de permutar `X` y `y` por separado (se rompe la correspondencia fila-etiqueta) frente a la forma correcta de permutar los índices una sola vez y aplicarlos a ambas (`idx = rng.permutation(n); X[idx]; y[idx]`), con verificación de que cada fila conserva su etiqueta.
- [x] Notebook validado: JSON correcto (28 celdas) y todas las celdas de código compilan con `ast`.

**Validación completada el 2026-10-19:** notebook ejecutado correctamente con `nbclient`. Queda actualizar el paquete Moodle si procede.

## Revisión de sincronización y libros NumPy — 2026-10-18

- [x] Revisado el estado local de PIA: hay cambios sin consolidar en cuatro notebooks (`01_introduccion_entorno_python.ipynb`, `02_variables_tipos_operadores.ipynb`, `10_numpy_casos_practicos.ipynb` y `01_pandas_fundamentos.ipynb`), además de `.codex/` y `.opencode/origin` locales. Se conservan como trabajo local.
- [x] El intento del 2026-10-18 quedó bloqueado por el volumen EVO no montado; el 2026-10-19 el usuario confirma que los cambios del instituto ya están incorporados mediante Unison. Revisados en esta sesión, sin repetir la sincronización.
- [x] Localizado el archivo histórico `01-fundamentos-python/90-archivo/NumPy-20251016.zip` (7,8 MB), que contiene el EPUB de referencia según `DECISIONES_MATERIAL_ARCHIVADO.md`; el material activo está en `01-fundamentos-python/01-teoria/` y `02-ejemplos/`.

**Siguiente paso:** mantener la sincronización entre equipos; la revisión del EPUB histórico sigue siendo opcional.

## Catálogo de bibliografía NumPy — 2026-10-18

- [x] Buscados los mejores libros sobre NumPy (solo o con DS/ML) y comprobado qué tenemos en el equipo. Todo lo relevante está en `/datos/RafaelAlberti` (mayoritariamente en `RafaelAlberti26_27/Libros/`, con duplicados históricos en 23_24/24_25/25_26); `/datos/Biblioteca` es de ficción y `/datos/libros` está sin descomprimir; `/datos/descargas` no existe.
- [x] Extraídos los TOC de los manuales con sección NumPy: **Python Data Science Handbook** (VanderPlas 2023, Parte II C4-C12), **Python for Data Analysis** (McKinney 2022, C4), **Python NumPy For Beginners** (2022, 6 caps), **Machine Learning for Beginners** (2020, C3), **Essential Math for Data Science** (C4 álgebra lineal), **Python for Data Science** (Vasiliev 2022, C3), **Python 4 DS For Dummies**, **Hands-On Data Analysis with Pandas**.
- [x] Determinado que **PDSH (VanderPlas) es el manual de NumPy más completo**; McK aporta álgebra lineal + I/O de arrays + generación aleatoria; NBeg aporta práctica aplicada (CSV, estadística, red neuronal) y EM4DS el fundamento matemático.
- [x] Creado el índice combinado `01-fundamentos-python/05-recursos/INDICE_NUMPY_LIBROS.md` con 7 bloques (antes de NumPy, fundamentos de arrays, indexado/rebanado, operaciones/ufuncs, ordenación/estructuras, aleatorios e I/O, aplicaciones) y tabla por libro; enlazado desde `01-fundamentos-python/README.md` (sección Recursos).
- [ ] Revisar si `90-archivo/NumPy-20251016.zip` (EPUB histórico de NumPy) merece incorporarse al catálogo de la biblioteca. Sin decisión tomada; pendiente de valoración.

**Siguiente paso sugerido:** revisar el EPUB histórico si aporta valor y contrastar el material en clase. Los notebooks avanzados ya se validaron en ejecución; la revisión del 2026-10-19 vuelve a comprobar los ejemplos 10–13.

## Guion de la quinta clase (3 h) — 2026-10-18

- [x] Creado `01-fundamentos-python/99-profesor/GUION_QUINTA_CLASE_PIA_UD1.md` (3 h): retoma NumPy donde quedó en la cuarta (se saltó la parte final y se pasó antes de tiempo a pandas), cierra ufuncs/estadística (13) como esencial, aleatoriedad (11) esencial en parte, I/O (12) como apunte, y deja **álgebra lineal (10) para UD3** (kNN/clustering/PCA) y **JAX** como ampliación; luego EDA con NumPy (repaso de `09_eda_numpy`, ya completo), ejercicios NumPy agrupados (ya hay 18) y **transición suave a pandas** (Series → DataFrame por Series → arranque de indexación con `loc`/`iloc` simples). No se ha creado teoría nueva de EDA ni ejercicios: ya están hechos.

## Expansión NumPy avanzada — 2026-10-18

- [x] Diagnóstico de cobertura: el material NumPy de UD1 cubre bien fundamentos, ufuncs, broadcasting, máscaras y vistas/copias, pero es superficial en **álgebra lineal**, **números aleatorios**, **entrada/salida de archivos** y **funciones universales/estadística avanzadas**.
- [x] Creados **4 documentos de teoría nuevos** (sin modificar los existentes):
  - `01-fundamentos-python/01-teoria/14-numpy-algebra-lineal-avanzado.md`
  - `01-fundamentos-python/01-teoria/11-numpy-aleatoriedad-avanzado.md`
  - `01-fundamentos-python/01-teoria/12-numpy-io-archivos-avanzado.md`
  - `01-fundamentos-python/01-teoria/13-numpy-ufuncs-estadistica-avanzado.md`
- [x] Creados **4 notebooks guiados equivalentes** en `02-ejemplos/` (numerados 11-14, cada uno con celdas markdown explicativas y código ejecutable). Validados con `nbclient` sin errores.
- [x] Enlazados los nuevos documentos en: `01-teoria/README.md` (tabla de ruta), `01-fundamentos-python/README.md` (teoría), `docs/unidades/ud01.md` (enlaces directos a los 4 avanzados).
- [x] `mkdocs build --strict` superado sin errores.
- [x] Regenerados los PDF de NumPy avanzado con Pandoc + XeLaTeX en `Moodle/01-UD1/01-documentacion/`; comprobados existencia y tamaño no vacío. La tabla del README de documentación queda actualizada para los PDF 16–20.
- [x] Saneado `11-numpy-aleatoriedad-avanzado.md`: convertidas las secuencias literales `\n` en saltos de línea reales y regenerado su PDF con Pandoc + XeLaTeX; Markdown y PDF verificados.
- [x] Saneados los nombres de los cuatro PDF avanzados para que coincidan con el nombre base de sus fuentes Markdown (`10-numpy...pdf` a `13-numpy...pdf`), eliminando los nombres antiguos `17_...`–`20_...` sin duplicados.
- [ ] Revisar los notebooks con el dossier de nuevo contenido previo a mostrar en clase.

«Semicerrado» significa que el repositorio está listo para uso docente y no tiene bloqueos operativos, pero seguirá admitiendo mejoras cuando una revisión en profundidad o el uso real en aula revele cambios convenientes.

El repositorio reorganizado es utilizable como base docente para el curso 2026-2027. Los pendientes restantes no impiden compartirlo ni utilizarlo: dependen de Moodle, del comienzo real del curso o de futuras mejoras opcionales.

## Estado operativo actual

- [x] Ampliado y publicado en `origin/main` el material de NumPy: guía avanzada `06-numpy-avanzado.md`, broadcasting con ejemplos aplicados, casos prácticos `10-numpy-casos-practicos.md`, notebook canónico `09_numpy_avanzado.ipynb` y taller `10_numpy_casos_practicos.ipynb` (commit `8a81bb4c`); corrección de errata en broadcasting publicada en `d65f9959`. El notebook JAX usa un benchmark moderado para el aula.
- [x] Creada, enlazada desde la portada y publicada la ficha `docs/accesos-rapidos.md` con las direcciones de GitHub Pages y del repositorio del alumnado (commit `8a81bb4c`).
- [x] Preparada la cuarta clase de PIA (NumPy ampliado y JAX). Revisada la teoría y los ejemplos de pandas de UD2: hay material suficiente (`01-pandas-introduccion.md`, `02-pandas-ejemplos-guia.md` y opcionalmente `05-preparacion-datos-ml.md`), así que solo se enlaza como bloque opcional de preparación de datos en el guion si sobra tiempo tras NumPy/JAX, sin crear teoría nueva.

- [x] Actualizado `NOTAS_PROXIMA_SESION.md` como handoff portable para reanudar PIA desde otro ordenador, con el avance real de clase, el plan de mañana, rutas Moodle y decisiones pendientes.
- [x] Cerrada la preparación de la tercera clase de PIA: guion de estructuras adicionales con POO opcional, materiales listos en `Moodle/01-UD1/` y validación de notebooks/build completada. Antes de entrar al aula solo falta confirmar que el notebook de estructuras adicionales está visible en Moodle; los recursos de POO se mantienen ocultos si no se alcanza ese bloque.
- [x] Registrado el resultado real de la segunda clase: cuestionario y ejercicios básicos, hasta estructuras de datos fundamentales. Preparado el guion de la tercera clase, que prioriza `Counter`, `defaultdict` y `deque`, con POO opcional.
- [x] Incorporados al paquete temporal Moodle de UD1 los notebooks de estructuras adicionales, POO y ejercicios de POO; el bloque POO se publica solo si se alcanza en clase.
- [x] Reorientadas las páginas públicas de prácticas y evaluación de UD1 al alumnado; retiradas las rutas internas a material docente y las instrucciones para importar GIFT.
- [x] Incorporada la guía activa de orientación a objetos de Python en UD1, enlazada entre estructuras de datos y NumPy, y referenciada desde UD4 como preparación para PyTorch. Actualizados objetivos, contenidos, actividades, propósito y materiales asociados; añadidos un notebook guiado y un cuaderno de ejercicios, sin modificar código de PyTorch ni materiales sensibles. Publicación selectiva en `origin/main`: `9e921dac`.

- [x] Añadida a la guía de Python de UD1 la trampa práctica de listas y otros valores mutables como parámetros por defecto, con el patrón recomendado de `None`; enlazada desde la ampliación del guion de segunda clase. La corrección de redacción se sincronizó en el repo docente `f9edfd54` y en el público `179592f4`; el PDF regenerado permanece en el paquete Moodle local.
- [x] Preparados tres bancos GIFT adicionales de UD1 (POO, NumPy y EDA, diez preguntas cada uno). Permanecen como fuentes docentes con respuesta correcta; queda pendiente validarlos e importarlos a Moodle cuando se decida activarlos.
- [x] Preparado el guion de la segunda clase de PIA según el avance real: revisión de control de flujo, funciones con parámetros y `return`, y aplicación a listas con una ruta alternativa de refuerzo.
- [x] Ampliada la secuencia de NumPy en UD1: `06-numpy-avanzado.md`, guía de casos `10-numpy-casos-practicos.md`, broadcasting extendido y notebook de casos con muchos ejemplos. El guion de cuarta clase prioriza NumPy/JAX; pandas y R quedan como enganches optativos.
- [x] Preparado y publicado el apéndice optativo de IA clásica en UD11: guía de búsqueda y juegos, ejemplos Python autocontenidos de DFS/BFS/A* y minimax/alfa-beta. Commit privado `be2b1a6d`, publicación en `origin/main` `703f3aa8`; no añade evaluación ordinaria.
- [x] Corregida la estructura de las tres tablas Markdown del guion docente y revisadas las tildes y la ortografía del documento.
- [x] Corregido el separador de tres columnas en la tabla de ritmo principal del guion docente de primera clase.
- [x] Sincronizado el remoto privado `teacher/main` (commit `5582bfca`) y publicada en `origin/main` la presentación del curso y la limpieza de textos docentes en el portal (commit `daca527c`). Se retiraron del árbol público dos notebooks de soluciones y un GIFT con respuestas (commit `5d4b3f29`); los ficheros permanecen en el repositorio privado.
- [x] Ampliado y ubicado en `01-fundamentos-python/99-profesor/GUION_PRIMERA_CLASE_PIA_2026_09_29.md` el guion docente de la primera clase: presentacion del modulo, ritmo principal de dos horas, alternativa si la presentacion llega a 30 minutos, diagnostico inicial, notebook guiado y mini-reto.
- [x] Importado en Moodle el GIFT de diagnostico tecnico inicial de PIA; queda como cuestionario no evaluable y separado del calificador.
- [x] Adaptado el diagnostico inicial de PIA desde el formulario historico: Feedback anonimo para circunstancias y experiencia, GIFT tecnico no evaluable de 20 preguntas sobre Python, IA, ML, DL, LLM, RAG, agentes y modelos locales, y separacion del bloque de Big Data para SBD.
- [x] Reorganizado el paquete temporal de Moodle por unidad en `Moodle/00-UD0/` y `Moodle/01-UD1/`, con documentación de UD1 en PDF y los notebooks en carpetas separadas; `Moodle/` permanece excluida de Git y se regenera desde las fuentes tras borrarla o subirla.
- [x] Regenerado localmente el paquete de documentación de UD1 con 15 PDF mediante Pandoc + XeLaTeX en `Moodle/01-UD1/01-documentacion/`; queda pendiente publicar y comprobar estos recursos en Moodle.
- [x] Revisada la orientacion publica del portal: portada y manual Pixi reescritos para el alumnado; eliminadas referencias a planificacion interna, recursos del profesorado, flujo docente y un portal futuro.
- [x] Preparada la primera clase del 2026-09-29: guion de presentacion de 15-20 minutos y checklist de publicacion inicial de Moodle para UD1 en `00-planificación/`.
- [x] Añadida `docs/presentacion-curso.md` y enlazada desde la portada y la navegación pública; resume ruta, evaluación, entregas, uso de IA y proyecto integrado sin sustituir las normas ni rúbricas detalladas.
- [x] Definida la evaluacion operativa 2026-2027: ponderacion de RA para Seneca, arbol e instrumentos del calificador Moodle y matriz individual RA/CE en `00-planificación/`.
- [x] Las notas de continuidad técnica se separan del estado docente en `NOTAS_PROXIMA_SESION.md`; el fichero recoge la exploración pendiente del grafo Graphify y no sustituye esta hoja de ruta.
- [x] Cerrada la sesión del 2026-08-19 dejando en `NOTAS_PROXIMA_SESION.md` el orden de trabajo recomendado para la siguiente sesión.
- [x] Grafo de conocimiento Graphify generado para el corpus completo de PIA: 2.655 nodos, 3.508 aristas, 332 comunidades y salidas `graphify-out/graph.html`, `graphify-out/graph.json` y `graphify-out/GRAPH_REPORT.md`; el diagnóstico histórico registraba 423 aristas con extremos ausentes; la revisión del JSON actual del 2026-09-30 encuentra cero extremos ausentes en aristas e hiperconexiones. El grafo sigue siendo parcial para los materiales recientes de Moodle y no acredita publicación externa.
- [x] Regenerado desde cero el chunk 03 de Graphify: `graphify-out/.graphify_chunk_03.json` contiene JSON válido y fue parseado tras la escritura (22 nodos, 20 aristas y 3 hiperconexiones; `DEEP_MODE=false`).
- [x] Regenerado desde cero el chunk 04 de Graphify: `graphify-out/.graphify_chunk_04.json` contiene JSON válido y fue parseado tras la escritura (35 nodos, 27 aristas y 3 hiperconexiones; `DEEP_MODE=false`; 22/22 archivos representados).
- [x] Regenerado desde cero el chunk 02 de Graphify: `graphify-out/.graphify_chunk_02.json` contiene JSON válido y fue parseado tras la escritura (41 nodos, 37 aristas y 3 hiperconexiones; `DEEP_MODE=false`).
- [x] Regenerado desde cero el chunk 12 de Graphify: `graphify-out/.graphify_chunk_12.json` contiene JSON válido y fue parseado tras la escritura (55 nodos, 47 aristas y 3 hiperconexiones; `DEEP_MODE=false`).
- [x] Regenerado desde cero el chunk 11 de Graphify: `graphify-out/.graphify_chunk_11.json` contiene JSON válido y fue parseado tras la escritura (54 nodos, 34 aristas y 3 hiperconexiones; `DEEP_MODE=false`).
- [x] Reorganización curricular y documental completada.
- [x] Evaluación transversal normalizada en las unidades activas.
- [x] Material archivado revisado con decisiones explícitas.
- [x] Nomenclatura basada en semanas eliminada de rutas, ficheros y textos activos.
- [x] Verificación final de que no quedan referencias `semana`/`Semana` en materiales activos, excluyendo datos reales, archivos históricos, `99-sensible/` y `site/` generado.
- [x] Rotación de claves API completada.
- [x] UD3 y su capstone quedan utilizables para el curso: dataset reproducible, P2/P3 ejecutados con datos reales y resultados suficientes como evidencia docente, sin continuar optimizando estas prácticas.
- [x] Navegación pública P0 corregida: las 12 páginas de unidad ofrecen destinos reales o estados explícitos para sus 60 secciones, una ruta común de puesta en marcha y una comprobación automática posterior al build.
- [x] Rutas canónicas del alumnado aclaradas y normas comunes de entrega y uso de IA enlazadas desde las actividades evaluables activas de UD1–UD10 y UD12; UD11 queda fuera por ser anexo opcional sin evaluación ordinaria.
- [x] Apéndice de dataset como grafo (Neo4j/Cypher) preparado para aula: apéndice versionado, kit de aula con mini-tarea del alumnado, fixture y bloques Cypher; demo y soluciones como material docente local.
- [ ] Validar los cuestionarios base GIFT de UD1 y UD2 en Moodle; el diagnóstico inicial ya consta como importado. El mantenimiento histórico no se considera un bloqueo actual sin una nueva comprobación.
- [x] Creados y validados sintácticamente los tres cuestionarios GIFT específicos de UD1 (`cuestionario-poo-python.gift`, `cuestionario-numpy.gift` y `cuestionario-eda-numpy.gift`), con 10 preguntas cada uno y contenidos limitados a los materiales activos.
- [ ] Pendiente validar e importar en Moodle los tres cuestionarios GIFT específicos de UD1.
- [x] Ampliado NumPy en UD1 con teoría, broadcasting, ejemplos prácticos y guion docente de cuarta clase. Rutas: `06-numpy-avanzado.md`, `07-broadcasting-numpy.md`, `10-numpy-casos-practicos.md`, notebooks `09_numpy_avanzado.ipynb` y `10_numpy_casos_practicos.ipynb`, más `GUION_CUARTA_CLASE_PIA_UD1.md`. Build y ejecución de notebooks validados; queda pendiente confirmar su publicación en Moodle y la sincronización selectiva a GitHub Pages.
- [x] Cerrado el hueco documental de rendimiento y vectorización de NumPy con `01-fundamentos-python/01-teoria/07-numpy-rendimiento.md`, enlazado como material principal al notebook `06_numpy_rendimiento.ipynb`. Queda pendiente únicamente validar y publicar el material en Moodle.

## Revisión de `00-planificación` — 2026-08-20

- [x] Examinados `README.md`, inventarios, comparativa multicurso, plantillas y radar de avances de IA.
- [x] Confirmado que los pendientes de los inventarios y de la sección «Pendientes antes de reorganizar» son registros históricos de la fase previa; no describen tareas abiertas del árbol reorganizado.
- [x] Contrastadas las decisiones que allí figuraban como pendientes: estructura final de 12 unidades, archivo de material antiguo, MCP, Lab3, evaluación, proyecto integrado y eliminación de la nomenclatura por semanas ya están resueltos en el repositorio activo.
- [x] No se detecta ninguna modificación adicional necesaria para cerrar la reorganización.
- [x] `mkdocs build --strict` supera la comprobación actual.

La carpeta `00-planificación` se conserva como archivo de trazabilidad y material de planificación. El radar de avances y las plantillas siguen siendo instrumentos vivos, pero su mantenimiento no constituye deuda de reorganización.

## Completado

- Estructura general reorganizada en 12 unidades:
  1. `01-fundamentos-python/`
  2. `02-tratamiento-datos/`
  3. `03-machine-learning/`
  4. `04-deep-learning/`
  5. `05-cloud-mlops/`
  6. `06-llm-agentes/`
  7. `07-convergencia-herramientas/`
  8. `08-vision-xai/`
  9. `09-gpu-avanzado/`
  10. `10-series-temporales/`
  11. `11-anexos/`
  12. `12-proyecto-integrado/`
- UD7 completada, verificada y archivada vía OpenSpec.
- Documentación del proyecto integrado completada:
  - guía del proyecto final;
  - evaluación;
  - mapa de mini-proyectos;
  - checkpoints;
  - banco de ejemplos;
  - FAQ.
- Proyecto integrado reorientado a mini-proyectos progresivos y proyecto final libre con al menos dos fuentes de datos.
- Plantillas transversales añadidas:
  - declaración de uso de IA;
  - normas de trabajo en equipo, coevaluación y entregas.
- Publicadas en el portal las normas comunes para todas las actividades con entrega: penalización gradual por retraso, fecha de cierre, excepciones, evidencias del proceso con IA, verificación independiente y responsabilidad sobre el resultado.
- Ficheros sensibles movidos a `99-sensible/`, sustitución de claves reales por placeholders en materiales revisados y exclusión activa en `.gitignore`.
- Verificado que no quedan claves reales fuera de `99-sensible/` en la revisión realizada.
- Creada la estructura base de evaluación para UD1 y UD2 en `04-evaluacion/`.

## Rotación de claves API

- [x] **OpenAI** — marcada como rotada por el usuario el 2026-07-02.
  - Origen documentado: `99-sensible/openAI-API-Key.txt`
  - Origen documentado: `99-sensible/OPENAI_API_KEY_desde_notebook.txt`
- [x] **Hopsworks** — marcada como rotada por el usuario el 2026-07-02.
  - Origen documentado: `99-sensible/hopsWorks-API-KEY.txt`
- [x] **PageIndex** — marcada como rotada por el usuario el 2026-07-02.
  - Origen documentado: `99-sensible/PageIndex-ApiKey.txt`

## Pendientes críticos

- [x] **Rotar claves API extraídas.** OpenAI, Hopsworks y PageIndex quedan marcadas como rotadas.

## Pendientes importantes

- [x] **Reabrir UD4 (Deep Learning) para saneamiento estructural.** Cerrado operativamente el 2026-07-06: teoría separada, visión movida a UD8, NLP/Transformers a UD6, series temporales a UD10, proyectos tabulares decididos, recursos revisados, evaluación alineada y `mkdocs build --strict` validado.
- [ ] Validar en Moodle los cuestionarios base GIFT de UD1 y UD2; no confundirlos con el diagnóstico inicial ya importado.
- [x] Revisar ZIPs archivados reales con decisión explícita: conservar, mover, documentar o descartar (completado 2026-06-28).
- [x] MCP queda incorporado a UD6 como contenido activo integrado en prácticas, documentación y evaluación. El refuerzo MCP de `06-llm-agentes/05-recursos/mcp-refuerzo/` se mantiene como material opcional condicionado al test inicial; el material antiguo de `06-llm-agentes/90-archivo/MCP-24-25/` queda como histórico.
- [x] Revisar materiales de archivo (`90-archivo/` y `90-archivo-historico/`) antes de distribuirlos al alumnado (completado 2026-06-28).
- [x] Convertir el pendiente genérico de legacy disperso en decisiones por ruta concreta antes de mover o eliminar material (completado 2026-06-28).
- [x] Confirmar si conviene desarrollar el Lab3 de dataset propio en UD3 para igualarlo a Lab1/Lab2 (Lab3 ya existe y está completo).

## Mejoras opcionales

- [x] Revisar H5P históricos solo si se recupera material externo: no quedan ficheros `.h5p` en el repositorio.
- [x] UD6 (LLM/Agentes): crear rúbricas e instrucciones de entrega (completado 2026-06-29)
- [x] UD8 (Visión/XAI): crear evaluación y rúbricas (completado 2026-07-01)
- [x] UD10 (Series Temporales): crear enunciados, rúbricas e instrucciones de entrega (completado 2026-07-01)
- [x] UD4 (DL): extraer rúbricas a 04-evaluacion/ + crear GIFT (completado 2026-07-01)
- [x] Añadir 04-evaluacion/README.md a unidades que faltan (completado 2026-07-01)
- [x] Unificar checklists de entrega en unidades distribuidas (completado 2026-07-01)
- [x] Eliminar nomenclatura de semanas en materiales activos y sustituirla por bloques, temas o fases (completado 2026-07-02).

## Próximas acciones sugeridas

1. En la próxima sesión, abrir en `teacher` y revisar el contenido de los tres archivos retirados de `origin/main`: `03-machine-learning/03-practicas/midterm-capstone/Peliculas/Practica_Peliculas_OK/notebooks/profesor/P2_PyCaret_sol.ipynb`, `03-machine-learning/03-practicas/midterm-capstone/Peliculas/Practica_Peliculas_OK/notebooks/profesor/P3_Modelo_sol.ipynb` y `06-llm-agentes/02-ejemplos/nlp-transformers-ud4/tareas/Transformers_Test_Moodle.gift`; después decidir si se solicita la purga del historial público. Los archivos siguen recuperables en commits anteriores y purgarlos requiere reescribir historial y coordinar clones.
2. Confirmar qué recursos iniciales están realmente visibles en Moodle y decidir si se suben los 15 PDF de UD1 preparados, incluidos POO y NumPy/JAX; comprobar también qué notebooks de UD1 están publicados y probar el acceso con una cuenta de estudiante. No marcar como publicados los archivos que solo estén preparados.
3. Configurar y verificar en Seneca los pesos RA/CE de `00-planificación/PONDERACION_RA_SENECA_2026_2027.md`.
4. Montar y comprobar con una cuenta de prueba el curso plantilla Moodle según `00-planificación/CONFIGURACION_CALIFICADOR_MOODLE_2026_2027.md`; validar los GIFT base de UD1/UD2 y decidir cuándo importar los cuestionarios adicionales de POO, NumPy y EDA. El diagnóstico inicial ya está registrado como importado.
5. Antes de evaluar al primer grupo, duplicar `00-planificación/plantilla_seguimiento_ra_ce.csv` por alumno y realizar una prueba con dos evidencias ficticias.
6. Realizar las comprobaciones Windows/macOS de Pixi y de los ejemplos que se vayan a usar cuando haya equipos disponibles.
7. El día que se imparta el apéndice de grafos: arrancar el contenedor Neo4j, cargar el fixture y repasar los resultados esperados de `demo-profesor.md`.
8. Profundizar o adaptar prácticas concretas solo si el uso durante el curso revela una necesidad docente real.

## Agenda de la próxima sesión — NumPy/JAX

1. Antes de clase, confirmar que los notebooks `09_numpy_avanzado.ipynb`, `10_numpy_casos_practicos.ipynb` y `08_introduccion_jax_comparativa.ipynb` están accesibles en Moodle.
2. Comprobar si está disponible el entorno `pia-ud1` con JAX. Si no, no instalar dependencias durante la sesión: completar NumPy y dejar JAX para otra ocasión.
3. Priorizar ejes, máscaras, broadcasting aplicado y los ejemplos de distancia/normalización del taller. JAX después; si sobra tiempo, elegir solo un enganche entre pandas y R.
4. Tras la clase, anotar lo realmente trabajado y ajustar el paquete Moodle. Confirmar aparte visibilidad de los 15 PDF y estado del cuestionario base.

## Pendiente de seguridad del repositorio público

Decidir, tras revisar su contenido, si se solicita la purga del historial de los tres archivos docentes retirados de `origin/main`; hacerlo reescribe el historial y requiere coordinación de clones. No purgar sin decisión expresa.
5. Preparar el inicio de SBD con el método de PIA: primero revisar el estado del repo, la presentación y los guiones existentes; después ajustar la clase de dos horas y organizar los materiales Moodle por unidad, conservando el paquete como preparación temporal excluida de Git.


## Continuación — 2026-07-21 (normas comunes de entrega y uso de IA)

### Hecho

- Creado `docs/normas-entregas-y-uso-de-ia.md` como norma transversal, pública y versionada para todas las actividades con entrega.
- Definida una penalización calculable del 5 % de la calificación obtenida por cada periodo de 24 horas iniciado, hasta el cierre ordinario a los siete días.
- Reguladas las excepciones justificadas y las condiciones especiales de cierre.
- Diferenciada la evidencia del proceso cuando se utiliza SDD de la selección representativa de prompts cuando no se utiliza, sin exigir conversaciones completas.
- Exigida verificación independiente mediante pruebas, casos límite, fuentes, métricas, seguridad, privacidad, licencias y declaración de limitaciones, según corresponda.
- Enlazadas las normas desde la portada pública `docs/index.md`.

### Estado

- [x] Enlazadas las normas desde los enunciados o instrucciones canónicas de todas las unidades con evaluación ordinaria activa (UD1–UD10 y UD12). UD11 se excluye deliberadamente: su única actividad evaluable es opcional y permanece archivada.

### Siguiente paso recomendado

Mantener un único recordatorio enlazado en cada ruta evaluable canónica y evitar duplicar la política completa.

## Continuación — 2026-07-22 (auditoría de `environment.yml`)

### Resultado

- Auditado `environment.yml` frente a los imports y dependencias de los materiales activos.
- Se confirma que contiene un núcleo útil, pero **no es todavía un entorno único completo y reproducible para todo el curso**.
- Faltan dependencias de varias unidades (`fastapi`, `uvicorn`, `streamlit`, `flask`, `xgboost`, `scikeras`, `opencv`, `pillow`, `pyarrow`, `pandera`, `mlflow`, `shap`, `python-dotenv`, entre otras).
- `pytorch-cuda=13.0` se considera demasiado específico para el entorno común y `pandas>=3.0` requiere revisar compatibilidad con proyectos concretos.

### Siguiente paso recomendado

Reestructurar el entorno en una base común reproducible y extras por unidad/GPU antes de incorporarlo como receta completa del curso.

## Continuación — 2026-07-22 (piloto Pixi)

### Resultado

- Instalado Pixi `0.73.0` y creado un prototipo aislado fuera del repositorio.
- Comprobada la composición de un entorno base (`default`) y otro con una feature adicional (`ud3`), usando `pixi.toml`, `pixi.lock` y `pixi run --environment`.
- El modelo de features funciona correctamente, pero cada entorno instalado mantiene su propio prefijo: en el piloto `default` ocupó aproximadamente 279 MB y `ud3` 210 MB, con unos 99 MB adicionales de caché compartida.

### Decisión provisional

Pixi mejora la organización y reproducibilidad de variantes, pero **no garantiza por sí solo un ahorro grande de disco** si se instalan muchos entornos simultáneamente. Esta hipótesis quedó contrastada con el piloto de `uv` documentado a continuación.

### Siguiente paso recomendado

Comparación con `uv` realizada; la decisión provisional actualizada queda documentada en el bloque siguiente.

## Continuación — 2026-07-22 (piloto uv)

### Resultado

- Probado `uv 0.5.20` en un proyecto aislado con Python 3.12, NumPy y el grupo `ud3` con scikit-learn.
- `uv sync --no-group ud3` y `uv sync --group ud3` reutilizan el mismo `.venv`; no crean un entorno adicional.
- El entorno pasó de aproximadamente 62 MB con la base a 208 MB con `ud3`, y volvió a 62 MB al retirar el grupo.
- El mismo intérprete se mantuvo durante los cambios de grupos.

### Decisión provisional

El usuario confirma que unos cientos de megabytes no son un problema; por tanto, el criterio principal pasa a ser el aislamiento y la compatibilidad con paquetes Conda/nativos y variantes CPU/GPU. Con ese criterio, Pixi queda como candidato preferente, aunque falta probar una estructura más próxima al curso real.

### Siguiente paso recomendado

Diseñar un prototipo PIA con `pixi.toml` y features `default`, `ud3`, `ud4` y `gpu`, y preparar un manual breve de Pixi si la prueba resulta satisfactoria. Mantener `uv` documentado como alternativa evaluada.

## Continuación — 2026-07-23 (manual inicial de Pixi)

### Hecho

- Creado `docs/manual-pixi-pia.md` como guía docente para personas que no han usado Pixi.
- Documentados instalación, conceptos, comandos, features, entornos, CPU/GPU, VS Code/Jupyter, resolución de problemas y buenas prácticas de versionado.
- Añadido un diseño piloto PIA con `default`, `ud3`, `ud4` y `gpu`, dejando explícito que todavía no es una migración real.
- Enlazado el manual desde `docs/index.md`.

### Siguiente paso recomendado

Probar el diseño del manual con las dependencias reales del curso y verificar un clon limpio antes de decidir si se sustituye `environment.yml`.

## Continuación — 2026-07-25 (prototipo Pixi del repositorio)

### Hecho

- Creado `pixi.toml` como prototipo versionable del entorno PIA.
- Definida una base común `default` con Python 3.12, NumPy, pandas, SciPy, JupyterLab e IPykernel.
- Añadidas las features `ud3` (scikit-learn y XGBoost), `ud4` (PyTorch y TorchVision) y `gpu` como marcador sin paquetes de hardware obligatorios.
- Definidos los entornos combinables `default`, `ud3`, `ud4` y `ud4-gpu`.
- Excluidos `.pixi/` y cachés locales de Pixi en `.gitignore`; `pixi.toml` y `pixi.lock` quedan versionables.
- Resueltos e instalados en Linux los entornos `default`, `ud3`, `ud4` y `ud4-gpu` con Pixi 0.73.0; las comprobaciones de imports básicos, ML clásico y PyTorch/TorchVision funcionan.
- Generado `pixi.lock` y verificado que está actualizado.

### Queda pendiente

- Probar el mismo lockfile en un clon limpio y en las plataformas objetivo.
- Comprobar la disponibilidad y compatibilidad de PyTorch/TorchVision en CPU y de la variante GPU por plataforma.
- Comparar las dependencias del prototipo con todos los imports activos del curso y añadir extras por unidad que falten.
- Decidir, después de esas pruebas, si `pixi.toml` sustituye oficialmente a `environment.yml`.

### Siguiente paso recomendado

Validar el lockfile en un clon limpio y revisar si conviene mantener `ud4-gpu` separado: con la feature GPU todavía vacía, ese entorno reproduce el prefijo de `ud4` sin aportar una variante real.

## Continuación — 2026-07-25 (auditoría de documentación Poetry)

### Resultado

- Confirmada documentación activa de Poetry en UD3, no solo restos históricos:
  - `03-machine-learning/01-teoria/10-guia-proyecto-python-poetry.md`;
  - sección extensa sobre Poetry en `03-machine-learning/01-teoria/06-guia-creacion-datasets-propios.md`;
  - guías de FastAPI y Streamlit;
  - laboratorios de creación de datasets con `pyproject.toml` y `poetry.lock`;
  - rúbrica de datasets que evalúa el uso de Poetry.
- También hay referencias opcionales a Poetry en UD9 y en varios checklists/propuestas de entornos reproducibles.

### Estado posterior

La decisión ya está tomada: Pixi es el gestor operativo del módulo y Poetry queda solo como contexto mínimo de empaquetado. Lab1 validó la migración; la tarea pendiente es sustituir gradualmente las restantes guías operativas que aún presenten Poetry como flujo práctico.

## Continuación — 2026-07-25 (decisión Poetry/Pixi)

### Decisión provisional

- Pixi será el gestor operativo principal de entornos y dependencias del módulo.
- Poetry se reducirá a una referencia mínima sobre empaquetado/proyectos Python; no será el flujo recomendado para las prácticas.
- No se mezclarán dos gestores de dependencias dentro del mismo proyecto: primero se migrará y probará un laboratorio real de UD3 antes de retirar sus instrucciones de Poetry.

### Pendiente real

- Sustituir progresivamente las demás guías y rúbricas operativas que aún presenten Poetry como flujo de trabajo.

### Siguiente paso recomendado

Validar el piloto de Lab1 con claves reales en Linux/WSL2 y, cuando sea posible, en Windows y macOS.

## Continuación — 2026-07-25 (auditoría Lab1 Poetry)

### Resultado

- El laboratorio `03-machine-learning/03-practicas/laboratorios/Lab1/mi_dataset_peliculas/` usa realmente `requests`, `pandas` y `python-dotenv`.
- Su `pyproject.toml` declara erróneamente también `dotenv` y exige Python `>=3.14`, mientras el entorno PIA objetivo es Python 3.12.
- Las dos guías `CreacionDataset.md` y `CreacionDataset (1).md` duplican contenido y contienen instrucciones Poetry divergentes; una usa ejemplos con Polars que no coinciden con el código real.
- El laboratorio no necesita publicar un paquete para ser evaluable; el problema principal es ejecutar el código de forma reproducible desde `src/`.

### Estado

El piloto ya se migró y consolidó en `ded163ba` (`docs(ud3): migrate dataset lab to Pixi`). La retirada de sus metadatos Poetry se ha decidido tras validar el flujo reproducible de Pixi; quedan las pruebas funcionales con las API y en las plataformas objetivo.

## Continuación — 2026-07-25 (migración inicial de Lab1 a Pixi)

### Hecho

- Añadida la feature Pixi `ud3-datasets`, combinada en el entorno `ud3-datasets` con `default` y `ud3`.
- Añadidas `requests` y `python-dotenv` y una tarea `lab1-dataset` que ejecuta el módulo desde el directorio correcto, conservando los imports relativos.
- Unificadas las guías `CreacionDataset.md` y `CreacionDataset (1).md`; la segunda queda como redirección de compatibilidad.
- Eliminadas de estas guías las instrucciones operativas de Poetry y sustituidas por comandos Pixi reproducibles.
- Generado y validado `pixi.lock`; el entorno `ud3-datasets` instala e importa `requests`, `python-dotenv` y `pandas` correctamente en Linux.
- Consolidado y sincronizado en `ded163ba` (`docs(ud3): migrate dataset lab to Pixi`).

### Pendiente real

- Validar la tarea en Windows y macOS, incluida la activación de `PYTHONPATH`; Linux nativo ya ejecutó la tarea completa con las API reales.

### Siguiente paso recomendado

Cuando haya acceso a Windows o macOS, ejecutar `pixi install` y `pixi run --environment ud3-datasets lab1-dataset` con claves propias, comprobando el CSV resultante.

## Continuación — 2026-07-25 (retirada de Poetry en Lab1)

### Hecho

- Retirados `pyproject.toml` y `poetry.lock` de `Lab1/mi_dataset_peliculas/`: el laboratorio no se publica como paquete y Pixi ya aporta dependencias, lockfile y tarea de ejecución reproducible.
- Actualizadas la guía, el README y la rúbrica de datasets para usar Pixi como única ruta operativa y evaluar reproducibilidad, no una herramienta concreta de empaquetado.
- Comprobado `pixi lock --check` y eliminadas las referencias documentales activas a Poetry en Lab1 y su rúbrica.
- Ejecutada la tarea completa con claves reales de TMDB y OMDb en Linux: `pixi run --environment ud3-datasets lab1-dataset` finalizó correctamente y generó el dataset.

### Pendiente real

- Repetir la validación cuando haya equipos Windows y macOS disponibles; Linux nativo ya está comprobado con las API reales.

### Siguiente paso recomendado

Cuando haya acceso a Windows o macOS, ejecutar `pixi install` y `pixi run --environment ud3-datasets lab1-dataset` con claves propias, comprobando la activación de `PYTHONPATH` y el CSV resultante.

## Continuación — 2026-07-28 (P3 capstone: flujo anti-fuga)

### Hecho

- Reforzadas la guía y las plantillas de P3 para separar entrenamiento y test antes de todo transformador aprendido.
- Establecido `train_test_split(..., test_size=0.20, random_state=42, stratify=y)`, `ColumnTransformer` y `Pipeline` con imputación, codificación y escalado.
- Limitado `GridSearchCV(cv=5)` a `X_train` e `y_train`, reservando `X_test` para una única evaluación final con métricas y análisis de errores.
- Actualizadas las plantillas de alumnado y profesorado sin inventar resultados de ejecución.

### Pendiente real

- Ejecutar P3 con el dataset concreto antes de su uso en aula para comprobar que la selección de columnas, la variable objetivo y las versiones de dependencias encajan con los datos finales.

### Siguiente paso recomendado

Validar la plantilla P3 en ejecución con un dataset de películas disponible, sin alterar la regla de reservar el test hasta el final.

## Continuación — 2026-07-25 (matriz de plataformas Pixi)

### Decisión de diseño

- El prototipo Pixi debe contemplar cuatro familias de plataforma:
  - `linux-64`: Linux nativo y WSL2;
  - `win-64`: Windows nativo;
  - `osx-64`: macOS Intel;
  - `osx-arm64`: macOS Apple Silicon.
- WSL2 se tratará como Linux para Pixi, no como una quinta plataforma.
- Las dependencias GPU se mantendrán en features/targets específicos; no se instalarán en la base común.
- macOS y equipos Windows/Linux sin GPU deben conservar una ruta CPU funcional.

### Siguiente paso recomendado

Añadir al piloto de UD3 la matriz de plataformas y probar primero el laboratorio en Linux/WSL2 y Windows; después revisar macOS y la variante GPU por separado.


## Continuación — 2026-07-06 (seguimiento de curso)

### Hecho

- Creado `SEGUIMIENTO_CURSO_PIA.xlsx` como libro operativo de aula con hojas para:
  - seguimiento de impartición por unidad, bloque, estado, fechas, sesiones y observaciones;
  - catálogo de actividades detectadas en `03-practicas/` y `04-evaluacion/`;
  - registro de entregas, corrección, notas, pesos y nota ponderada por alumno;
  - resumen de medias y pendientes de corrección por alumno.
- Creada la guía `SEGUIMIENTO_CURSO_PIA.md` con el criterio de uso y mantenimiento.
- Añadida excepción en `.gitignore` para versionar `SEGUIMIENTO_CURSO_PIA.xlsx`, igual que la hoja de trazabilidad RA/CE.

### Queda pendiente

- Rellenar alumnado, grupos, pesos reales y fechas cuando comience el curso.
- Revisar el catálogo si se añaden, eliminan o renombran prácticas antes de usarlo en aula.

### Siguiente paso recomendado

Validar visualmente el libro en LibreOffice/Excel y ajustar pesos reales de las actividades evaluables antes de iniciar el seguimiento con alumnado.


## Continuación — 2026-07-06 (seguimiento por CE)

### Hecho

- Ajustado `SEGUIMIENTO_CURSO_PIA.xlsx` para que la práctica sea contenedor de evidencias y la calificación operativa se registre por CE:
  - añadida hoja `Registro_CE` para una fila por alumno, actividad y criterio de evaluación;
  - añadida hoja `Resumen_CE` para medias por alumno y CE;
  - añadida hoja `RA_CE` como referencia directa de RA/CE;
  - `Registro_Notas` queda como apoyo interno, no como fuente principal de calificación oficial.
- Actualizada `SEGUIMIENTO_CURSO_PIA.md` con el flujo recomendado: primero CE previstos por actividad, después notas por CE.
- Actualizada `TRAZABILIDAD_CALIFICACIONES_RA_CE.md` para aclarar que la propagación de nota global es una simplificación y que el seguimiento defendible por CE está en `Registro_CE`.

### Queda pendiente

- Revisar visualmente el libro y completar los CE previstos reales por actividad.
- Decidir pesos reales de CE cuando una práctica cubra varios criterios.

### Siguiente paso recomendado

Abrir el libro en LibreOffice/Excel y hacer una prueba con 2 alumnos ficticios y 2 actividades para comprobar que el flujo por CE resulta cómodo antes de meter datos reales.


## Continuación — 2026-07-06 (prueba CE ficticia)

### Hecho

- Añadida la hoja `Prueba_CE` a `SEGUIMIENTO_CURSO_PIA.xlsx` con 2 alumnos ficticios y 2 actividades:
  - una actividad reparte peso entre `RA2.c` y `RA2.e`;
  - otra actividad cubre `RA1.d`;
  - incluye fórmulas de nota ponderada, media por CE, suma ponderada y conteo de evidencias.
- Actualizada `SEGUIMIENTO_CURSO_PIA.md` para explicar que `Prueba_CE` es el ejemplo de comprobación antes de meter datos reales.

### Resultado de la prueba

- El modelo permite registrar una misma práctica como contenedor de varios CE.
- Las notas quedan consultables por alumno y CE, sin depender de una única nota global de tarea.

### Siguiente paso recomendado

Abrir visualmente la hoja `Prueba_CE` en LibreOffice/Excel y confirmar si el flujo resulta cómodo; después completar CE previstos y pesos reales en `Actividades`.


## Continuación — 2026-07-07 (revisión cobertura Real Decreto)

### Hecho

- Verificada la fuente normativa principal: Real Decreto 279/2021, BOE-A-2021-7686, módulo 5073 Programación de Inteligencia Artificial.
- Creada `REVISION_COBERTURA_REAL_DECRETO_PIA.md` con revisión específica de RA/CE, contenidos básicos y comparación secundaria con índices editoriales.
- Actualizada `TRAZABILIDAD_LEGAL_PIA.md` para enlazar la revisión detallada y dejar clara la fuente normativa.

### Resultado

- El curso queda cubierto frente a RA/CE, especialmente RA2.
- Los riesgos reales son documentales: RA1.b/c/f, RA3.d/e y RA4.a/b/d necesitan evidencias más explícitas.
- La comparación con libros queda como apoyo secundario; el criterio principal es el Real Decreto.

### Siguiente paso recomendado

Implementar las evidencias mínimas de blindaje: sección empresarial obligatoria en UD12/proyecto final, evidencia de convergencia-seguridad-decisión en UD7 y comparativa de lenguajes/formatos en UD1/UD2.


## Continuación — 2026-07-07 (RA1 lenguajes y formatos)

### Hecho

- Implementada la evidencia mínima de RA1.b/c/d/e/f detectada en la revisión del Real Decreto:
  - creada `01-fundamentos-python/04-evaluacion/comparativa-lenguajes-formatos-ia.md`;
  - enlazada desde `01-fundamentos-python/README.md`;
  - enlazada desde `01-fundamentos-python/01-teoria/README.md`;
  - documentada en `01-fundamentos-python/04-evaluacion/README.md`.
- Actualizadas `TRAZABILIDAD_LEGAL_PIA.md` y `REVISION_COBERTURA_REAL_DECRETO_PIA.md` para marcar RA1.b/c/f como cubiertos explícitamente.
- Añadida la nueva actividad a `SEGUIMIENTO_CURSO_PIA.xlsx` con CE previstos `RA1.b`, `RA1.c`, `RA1.d`, `RA1.e` y `RA1.f`.

### Queda pendiente

- UD12: añadir evidencia obligatoria de negocio, automatización, usuarios, recursos, riesgos y conveniencia del modelo.
- UD7: añadir evidencia de convergencia tecnológica, seguridad y toma de decisiones.

### Siguiente paso recomendado

Continuar mañana por UD12 o UD7; si se busca mayor impacto legal, empezar por UD12 porque concentra RA4.a/b/d y puede servir también para RA3.e.


## Cierre de sesión — 2026-07-07

### Estado guardado

- Revisión del Real Decreto realizada y subida.
- Evidencia RA1 de lenguajes y formatos implementada, validada y subida.
- Repositorio sincronizado con `origin/main` tras el último push.

### Pendientes para retomar

1. **UD12 / Proyecto integrado**: añadir evidencia obligatoria de negocio, automatización, usuarios/clientes, datos como activo, recursos, riesgos, alternativa descartada y conveniencia del modelo. Prioridad recomendada porque cubre RA4.a/b/d y ayuda a RA3.e.
2. **UD7 / Convergencia de herramientas**: añadir evidencia de convergencia tecnológica, seguridad en negocio y toma de decisiones estratégicas.
3. Revisar visualmente `SEGUIMIENTO_CURSO_PIA.xlsx`, especialmente `Prueba_CE`, en LibreOffice/Excel.
4. Probar ejecución completa de los `.Rmd` del itinerario R con paquetes concretos (`dplyr`, `ggplot2`, `tibble`, `lubridate`, `rmarkdown`, `knitr`).
5. Validar GIFT en Moodle cuando la plataforma esté disponible.

### Siguiente paso recomendado

Empezar por UD12: es el refuerzo con mayor valor legal y pedagógico pendiente.

## Historial previo (2026-06-27 a 2026-06-28; sustituido por el estado y pendientes posteriores)

**Fecha:** 2026-06-27

### Estado de la tarea

- Ya está creada la base de evaluación de UD1 y UD2 con `README.md`, `rubrica.md`, `cuestionario-base.gift` y `checklist-entrega.md`.
- `ESTADO_ACTUAL_Y_PENDIENTES.md` actualizado con el avance y con pendientes depurados.

### Siguientes pasos concretos

1. Rotar claves API expuestas.
2. Validar los GIFT actuales de UD1 y UD2 en Moodle cuando la plataforma vuelva a estar disponible.
3. Crear una tabla de decisión para ZIPs y material archivado real antes de publicar.
4. Revisar H5P históricos solo si se recupera material externo.

## Continuación — 2026-06-28 (tarde)

### Hecho hoy

- Revisados y decididos los 7 lotes de material archivado en `DECISIONES_MATERIAL_ARCHIVADO.md`:
  1. `NumPy-20251016.zip` → Conservar como histórico
  2. `snake-rl-*` → Canónica (`materiales_actualizado` + `completo_con_env`); resto histórico
  3. `office/` → Conservar como histórico (todo ya extraído a Markdown)
  4. `actividades-rl/` → Mantener como refuerzo opcional; referenciado desde `11-anexos/README.md`
  5. `teoria-html/` → Descartar (HTML desactualizados; contenido canónico en Markdown)
  6. `fundamentos-old/` → Mixto (descartados duplicados; conservados `.org` fuente y scripts únicos)
  7. `sem25-old/` → Mixto (descartados Polars y guía; conservados cuDF y comparativa como históricos; unificadas soluciones en SOLUCIONES_TESTS)
- Renombradas las guías antiguas de UD9 y UD8 a nombres basados en bloques.
- Eliminados HTML duplicados en UD3 (teoria-html) y UD5 (teoría).
- Ejecutada la limpieza física de archivos marcados para descartar.
- Verificado que Lab3 de UD3 ya existe y está completo.
- Confirmado que no quedan ficheros `.h5p` en el repositorio.
- Los GIFT de UD1 y UD2 están corregidos y listos para importar a Moodle.
- **Revisión curricular completa de UD3 a UD12:**
  - ✅ UD3 (ML): completa
  - ✅ UD4 (DL): completa (rúbricas embedidas en labs)
  - ✅ UD5 (Cloud/MLOps): completa; eliminados HTML duplicados
  - ✅ UD6 (LLM/Agentes): completa
  - ✅ UD7 (Convergencia): archivada
  - ✅ **UD8 (Visión/XAI): teoría creada desde cero** (índice + 3 docs: segmentación, tracking, XAI) + recursos + guías renombradas
  - ✅ **UD9 (GPU): notebooks reubicados a ejemplos + GIFT creado**
  - ✅ **UD10 (Series Temp.): GIFT creado**
  - ✅ UD11 (Anexos): ok
  - ✅ UD12 (Proy. Integrado): ok

### Queda por hacer

- **Rotar claves API**: OpenAI, Hopsworks y PageIndex completadas.
- **Validar GIFT en Moodle** — aplazado hasta que termine el mantenimiento de Moodle.
- **Revisión transversal**: verificar que todas las tareas/prácticas tengan fichero de entrega con formato, evidencias requeridas y referencia a la rúbrica.

### Siguiente paso recomendado

Revisión transversal de fichas de entrega, rúbricas y evidencias en todas las unidades.

## Continuación — 2026-06-29 (mañana)

### Hecho hoy

- Auditoría transversal completa de todas las unidades (01-12, 99-sensible).
- Identificadas carencias críticas en UD6, UD8 y UD10 (sin rúbricas ni instrucciones de entrega).
- UD4 tiene rúbricas pero en laboratorios, no en `04-evaluacion/`.
- Solo UD1 y UD2 tienen `04-evaluacion/` completo (README + checklist + rúbrica + GIFT).
- Resultados detallados documentados en el plan de trabajo de la sesión.

### Queda por hacer (priorizado)

1. **UD8 (Visión/XAI)**: crear evaluación y rúbricas
2. **UD10 (Series Temporales)**: crear enunciados, rúbricas e instrucciones de entrega
3. UD4: extraer rúbricas a `04-evaluacion/` + GIFT
4. Añadir `04-evaluacion/README.md` a unidades 03-12
5. Unificar checklists en unidades distribuidas
6. Rotar claves API + validar GIFT en Moodle (usuario)

### Siguiente paso

Continuar por UD8: crear evaluación y rúbricas.

## Continuación — 2026-06-29 (UD6)

### Hecho

- Creada la evaluación de UD6 en `06-llm-agentes/04-evaluacion/`:
  - `README.md`
  - `rubrica.md`
  - `checklist-entrega.md`
- La rúbrica queda sobre 10 puntos y cubre funcionamiento, reproducibilidad, prompts/pipeline, RAG/agentes, serving/API/interfaz, trazabilidad, documentación y seguridad.
- Los cuestionarios GIFT existentes se mantienen como evaluación conceptual/complementaria.
- MCP queda tratado como contenido integrado y el refuerzo MCP sigue siendo opcional, no dependencia obligatoria.

### Siguiente paso

Crear evaluación y rúbricas de UD8.

## Registro breve de decisiones

- **Estructura de unidades:** se adopta una organización numerada con nombres descriptivos.
- **UD7:** queda completada, verificada y archivada; no se reabre salvo revisión puntual.
- **F6 de UD7:** se define como LlamaIndex con indexación jerárquica, caso ParkingCorp y CrewAI; no como RAG plano con ChromaDB.
- **Orquestación:** Prefect es la referencia principal; Airflow queda como comparación contextual.
- **Proyecto integrado:** se articula mediante mini-proyectos y proyecto final libre, progresivo, con al menos dos fuentes de datos.
- **Uso de IA y equipos:** se añaden plantillas transversales para declaración de uso de IA, normas de equipo, coevaluación y entregas.
- **Seguridad:** los ficheros sensibles se concentran en `99-sensible/` y están excluidos de Git; queda pendiente rotar las claves API extraídas.
- **MCP en UD6:** MCP queda como contenido activo integrado, no como bloque obligatorio independiente; el refuerzo se mantiene como opcional y el material antiguo como histórico.
- **Evaluación UD1/UD2:** el pendiente ya no es importar histórico, sino validar en Moodle los GIFT actuales.
- **UD8 (Visión/XAI):** teoría desarrollada desde cero (índice + segmentación, tracking, XAI). Evaluación completada 2026-07-01.

## Continuación — 2026-07-01

### Hecho hoy

- Creada la evaluación completa de UD8 en `08-vision-xai/04-evaluacion/`:
  - `README.md`: descripción de qué se evalúa, evidencias esperadas y relación con notebooks 78-86.
  - `rubrica.md`: rúbrica sobre 10 puntos con 5 criterios (funcionamiento, métricas, visualizaciones, análisis, documentación). Adaptable a entregas parciales de uno o dos bloques.
  - `checklist-entrega.md`: checklist con evidencias mínimas por bloque (segmentación, tracking, XAI).
  - `cuestionario-vision-xai.gift`: 18 preguntas GIFT repartidas en 3 bloques (segmentación 1-6, tracking 7-12, XAI 13-18).

### Siguiente paso

Crear evaluación y rúbricas de UD10 (Series Temporales).

## Continuación — 2026-07-01 (UD10)

### Hecho

- Creada la evaluación de UD10 en `10-series-temporales/04-evaluacion/`:
  - `README.md`: descripción de qué se evalúa, fases del proyecto (Retail, Energía, Torneo) y relación con notebooks 01-10.
  - `rubrica.md`: rúbrica sobre 10 puntos con 7 criterios (fusión/preprocesado, partición temporal/data leakage, baseline+métricas, modelo avanzado, tabla comparativa del Torneo, análisis, documentación).
  - `checklist-entrega.md`: checklist con evidencias mínimas por fase y comprobaciones específicas de series temporales (escaladores, fuga temporal, partición).
  - El `cuestionario_series_temporales.gift` ya existía y se mantiene.

### Siguiente paso

UD4 (DL): extraer rúbricas embedidas en labs a `04-evaluacion/` + crear GIFT.

## Continuación — 2026-07-01 (UD4)

### Hecho

- Creada la evaluación de UD4 en `04-deep-learning/04-evaluacion/`:
  - `README.md`: descripción de los 3 labs con pesos (Lab1 25 %, Lab2 30 %, Lab3 45 %) y qué se evalúa en cada uno.
  - `rubrica.md`: rúbrica consolidada sobre 10 pts con criterios detallados para cada lab en el formato estándar del curso (4 niveles).
  - `checklist-entrega.md`: checklist común + sección específica por cada lab.
  - `cuestionario-deep-learning.gift`: 18 preguntas GIFT en 4 bloques (fundamentos, backpropagation, frameworks/práctica, arquitecturas avanzadas).
- Las rúbricas originales en los labs se mantienen intactas como referencia detallada.

### Siguiente paso

Añadir `04-evaluacion/README.md` a las unidades que aún no lo tienen (03-12).

## Continuación — 2026-07-01 (READMEs evaluación)

### Hecho

- Creado `04-evaluacion/README.md` en las 6 unidades que faltaban:
  - **UD3 (ML)**: inventario de rúbricas e instrumentos existentes (cuestionario Bank Marketing, rúbricas Labs + capstone).
  - **UD5 (Cloud/MLOps)**: orientación a los 2 GIFT y las prácticas de tarea comparativa y AWS.
  - **UD7 (Convergencia)**: descripción de los 3 instrumentos ya existentes (criterios, rúbrica proyecto, GIFT).
  - **UD9 (GPU)**: orientación al GIFT existente y a las prácticas Sem29; evidencias esperadas.
  - **UD11 (Anexos)**: aclaración del carácter no obligatorio; referencia a la actividad RL opcional con rúbrica en `90-archivo/actividades-rl/`.
  - **UD12 (Proyecto integrado)**: enlace a los documentos de evaluación ya existentes en `01-teoria/` (evaluacion.md, checkpoints, guía).

### Siguiente paso

Unificar checklists de entrega en unidades distribuidas (UD3, UD4, UD5).

## Continuación — 2026-07-01 (checklists)

### Hecho

- Creado `04-evaluacion/checklist-entrega.md` en UD3 (ML): secciones para Labs 1-3 (dataset), Midterm Capstone (películas) y Tarea Bank Marketing.

## Continuación — 2026-07-05 (UD4 saneamiento)

### Hecho

- Cerrado el residuo de `04-deep-learning/01-teoria/01-redes-neuronales-genericas/modelado-avanzado-docs/`.
- La carpeta antigua queda vacía/eliminada del flujo activo.
- RNN/LSTM se conserva en UD4 sólo como introducción conceptual:
  - `04-deep-learning/01-teoria/01-fundamentos-redes-neuronales/Parte-II-RedesEspecializadas/RedesRecurrentes_y_LSTM_intro.md`
- El desarrollo largo y las fuentes antiguas se conservan como archivo histórico versionable:
  - `04-deep-learning/90-archivo/modelado-avanzado-docs/`
- Se añadió una excepción estrecha en `.gitignore` para que ese archivo histórico no quede ignorado por las reglas globales de `90-archivo/`, `*.pdf` y `*.zip`.
- Eliminado el backup temporal `002-Underfit-Overfit_BiasVariance.md~`.

### Estado posterior de UD4

- [x] Recursos de UD4 revisados el 2026-07-06: `blackfriday/`, `modelado-entornos/` y `captura.mp4`.
- [x] Evaluación UD4 revisada el 2026-07-06: GIFT alineado con Deep Learning base, sin preguntas canónicas de visión/NLP/Transformers.
- [x] Cambios consolidados en commits temáticos.
- Creado `04-evaluacion/checklist-entrega.md` en UD5 (Cloud/MLOps): secciones para tarea comparativa cloud (individual + grupal) y tarea AWS.
- Actualizado `04-evaluacion/checklist-entrega.md` en UD4 (DL): añadida sección de tareas de visión (CNN mini-tareas + Chihuahua/Transfer Learning).

### Estado final de las mejoras opcionales

Todas las mejoras opcionales del plan original están completadas. El repositorio queda listo para el curso 2026-2027 salvo las dos acciones de usuario pendientes:

1. **Rotación de claves API completada** — OpenAI, Hopsworks y PageIndex.
2. **Validar GIFT en Moodle** — aplazado hasta que termine el mantenimiento de Moodle.

## Continuación — 2026-07-02 (corte para retomar)

### Hecho hoy

- **UD4**: iniciada reorganización estructural de teoría para evitar unidad monolítica:
  - `01-teoria/01-redes-neuronales-genericas/`
  - `01-teoria/02-redes-neuronales-vision/`
  - `01-teoria/03-redes-neuronales-nlp/`
  - Ya movidos los bloques previos (`fundamentos-docs`, `frameworks-docs`, `modelado-avanzado-docs`, `vision-teoria`, `nlp-docs`, `nlp-libros`) a la nueva estructura.
- **UD9**: normalización de numeración en ejemplos y prácticas:
  - `02-ejemplos/`: renumerado continuo (01..06) con sus variantes `_SOLUCIONES` y `_SOLUCIONES_TESTS`.
  - `03-practicas/`: renumerado `102/103/104` a `01/02/03` y sincronizadas soluciones en `99-profesor/soluciones-practicas/`.
  - Renombrada guía de ejemplos a `02-ejemplos/00-guia-ejemplos.md`.

### Pendiente inmediato (mañana) — histórico

Este bloque queda **resuelto**. Ver estado actualizado en:

- `Continuación — 2026-07-02 (actualización de ejecución)`

### Pendientes de usuario (se mantienen)

- [x] Rotación de claves API completada.
- [~] Validar GIFT en Moodle y ajustar pesos/retroalimentación cuando Moodle vuelva a estar disponible.

## Continuación — 2026-07-02 (actualización de ejecución)

### Estado del pendiente inmediato anterior

- [x] **UD9**: ajustadas referencias textuales residuales a numeración antigua en `README.md` y en `docs/09-gpu-avanzado/README.md` (ejemplos `90..101` -> `01..06`).
- [x] **UD9**: verificación final de coherencia de enlaces y numeración tras renombrados en ejemplos/prácticas.
- [x] **UD4**: actualizados `04-deep-learning/README.md` y `04-deep-learning/01-teoria/README.md` para reflejar la nueva estructura por bloques.
- [x] **UD4**: comprobado que no quedan artefactos `.html`/`.pdf` en `04-deep-learning/01-teoria/` para limpieza inmediata.
- [x] **Normalización transversal**: aplicada en unidades activas (`UD1`, `UD2`, `UD6`, `UD8`, `UD9`) y sus copias en `docs/`, eliminando referencias de semana en títulos/READMEs donde no era material histórico estricto.

### Hecho hoy (detalle)

- **UD4**
  - Reescritos los índices principales para la estructura:
    - `01-redes-neuronales-genericas/`
    - `02-redes-neuronales-vision/`
    - `03-redes-neuronales-nlp/`
  - Actualizada la sección de evaluación (ya consolidada en `04-evaluacion/`).
- **UD9**
  - Sincronizada la tabla de ejemplos con los notebooks renumerados (`01_...` a `06_...`) en raíz y `docs/`.
- **Barrido transversal**
  - Normalizados encabezados y descriptores en guías activas de UD1, UD2, UD8 y UD9.
  - Normalizados textos visibles en el bloque legado de UD6 (`serving-orquestacion`) sin renombrar ficheros históricos.
  - Actualizadas también las copias espejo de `docs/` en cada caso.

### Queda por hacer (operativo)

1. **Pendientes de usuario (sin cambios)**
   - Validación final de cuestionarios GIFT en Moodle, aplazada por mantenimiento de la plataforma.

## Continuación — 2026-07-02 (normalización sin semanas)

### Estado

- [x] **TERMINADO**.

### Hecho

- Eliminada la nomenclatura `semana` de rutas/ficheros activos, guías visibles y referencias internas de las unidades activas.
- Renombradas guías de UD1, UD2, UD4/NLP, UD6 y paquetes ZIP activos de UD8 a nombres por bloque, tema o fase.
- Renombrado `06-llm-agentes/03-practicas/serving-orquestacion/` y sus guías internas a nombres sin calendario.
- Normalizada la guía extensa de UD2 a lenguaje de bloques en lugar de semanas.
- Verificado que no quedan ocurrencias de `semana`/`Semana` en nombres ni textos activos, excluyendo datos reales, archivos históricos y `site/` generado.

### Detalle de cambios realizados

- **UD1**
  - `01-guia-semana-1-python-basico.md` → `01-guia-python-basico.md`
  - `05-guia-semana-2-numpy-jax.md` → `05-guia-numpy-jax.md`
  - Actualizadas referencias en `01-fundamentos-python/01-teoria/README.md`.
- **UD2**
  - `16-guia-semana3.md` → `16-guia-pandas-visualizacion.md`
  - `17-guia-semana4.md` → `17-guia-visualizacion-avanzada.md`
  - `18-guia-semana5.md` → `18-guia-polars-duckdb.md`
  - `19-guia-semanas-5-6-7.md` → `19-guia-pandas-polars-visualizacion.md`
  - `12_semana3_eda.ipynb` → `12_eda_guiado.ipynb`
  - `semana4_fig.png` → `visualizacion_fig.png`
  - Actualizadas referencias y textos visibles en teoría, ejemplos y materiales de profesor.
- **UD3**
  - Renombradas actividades heredadas de UD2 para quitar `Semana7` del nombre.
- **UD4**
  - `003-spacy-guia-semana.md` → `003-spacy-guia.md`
  - Actualizada la referencia desde el README de ejemplos spaCy.
- **UD6**
  - `03-practicas/semana27-serving-orquestacion/` → `03-practicas/serving-orquestacion/`
  - `Semana27_Guia.md` → `00-guia-serving-orquestacion.md`
  - `Semana27_Fase1_Guia.md` → `guia-fase1.md`
  - `Semana27_Fase2_Guia.md` → `guia-fase2.md`
  - Actualizadas referencias internas, README y nombres de experimentos/notas visibles.
- **UD8**
  - Renombrados paquetes ZIP activos de ejemplos y prácticas a nombres por rango de temas (`tema78-80`, `tema81-83`, `tema84-86`).
- **Estado del proyecto**
  - Actualizado este fichero para dejar la normalización marcada como terminada.

### Queda por hacer

- Validación final de cuestionarios GIFT en Moodle, aplazada por mantenimiento de la plataforma.

## Continuación — 2026-07-02 (cierre operativo)

### Estado

- [x] **CURSO CERRADO OPERATIVAMENTE EN EL REPOSITORIO**.

### Hecho

- Rotación de claves API completada: OpenAI, Hopsworks y PageIndex.
- La validación GIFT queda aplazada porque Moodle está en mantenimiento tras el cierre del curso.
- Este aplazamiento no bloquea el cierre operativo del repositorio; queda como tarea externa para cuando Moodle vuelva a estar disponible.

### Único recordatorio futuro

- Importar los GIFT en Moodle cuando la plataforma vuelva a estar disponible y ajustar pesos/retroalimentación si hiciera falta.

## Continuación — 2026-07-02 (política de uso de IA)

### Estado

- [x] **AÑADIDO AL REPOSITORIO**.

### Hecho

- Creada la política transversal `plantillas/uso-ia/politica_uso_ia_pia.md`.
- Vinculada la política con `plantillas/uso-ia/plantilla_declaracion_uso_ia.md`.
- Añadido el uso de IA con trazabilidad, verificación y defensa al proyecto integrado:
  - `12-proyecto-integrado/01-teoria/proyecto.md`
  - `12-proyecto-integrado/01-teoria/evaluacion.md`
  - `12-proyecto-integrado/04-evaluacion/README.md`
- Añadida sección común de uso de IA en los checklists de entrega de las unidades con evaluación activa.
- Añadidos enlaces desde `README.md` y `00-planificación/README.md`.

### Criterio adoptado

En PIA el uso de IA está permitido como herramienta profesional de apoyo, especialmente en proyectos complejos, pero debe dejar trazabilidad suficiente: herramientas usadas, prompts o instrucciones relevantes, decisiones propias, cambios realizados, verificación y defensa oral.

La IA no se trata como atajo ni como trampa automática; se evalúa el producto, el proceso y la capacidad del alumnado para explicar y verificar lo entregado.

## Continuación — 2026-07-05 (reapertura UD4)

### Hecho

- Reabierta UD4 porque concentraba demasiado material de deep learning, visión, NLP, series temporales y proyectos tabulares.
- Creada y mantenida la tabla viva de reorganización en `04-deep-learning/00-pendientes-revision.md`.
- Creado el registro de movimientos en `04-deep-learning/00-decisiones-reorganizacion.md`.
- Separado material de visión hacia UD8, NLP/Transformers hacia UD6 y series temporales hacia UD10.
- Eliminados HTML generados duplicados tras recuperar el Markdown origen de Underfit/Overfit.
- Reorganizada la teoría interna de UD4 en fundamentos, frameworks y métricas/evaluación.
- Revisado y separado `used-cars`:
  - Keras/PyTorch a UD4 como DL tabular.
  - PyCaret/AutoML a UD3.
  - `layersReuse` y recurso de imagen a UD8.
- Revisado y limpiado `boston-housing`:
  - Se mantiene en UD4 como regresión tabular con redes neuronales.
  - Archivado notebook incorrecto Iris/clasificación.
  - Añadido README y corregidas rutas de scripts.
  - Versionado explícito `data/housing.csv` por ser pequeño y necesario para reproducibilidad.
- Revisado y movido `house-prices-kaggle`:
  - Núcleo EDA/pipelines/ML tabular a UD3.
  - Material R y datasets Wine/Cacao reubicados en UD2.
  - Material histórico no activo llevado a archivo.
- Creada trazabilidad legal y hoja de cálculo para calificaciones RA/CE.

### Decisiones docentes

- `euromillones` se conserva como actividad crítica: demuestra límites de ML ante procesos sin patrón y relaciones espurias.
- Los `.org` no se eliminan automáticamente: pueden ser fuentes originales.
- LSTM/RNN debe tener introducción en UD4, continuidad en NLP y cierre/aplicación en series temporales.
- PyCaret/AutoML pertenece a UD3, no a deep learning puro.
- R queda resuelto como itinerario opcional ampliado en UD2 para análisis estadístico, visualización y EDA; queda pendiente sólo probar ejecución completa con paquetes concretos (`dplyr`, `ggplot2`, `tibble`, `lubridate`, `rmarkdown`, `knitr`) antes de aula.

### Pendientes

1. [x] Recursos UD4 revisados: `blackfriday/`, `modelado-entornos/` y `captura.mp4`.
2. [x] Evaluación UD4 revisada: `rubrica.md`, `cuestionario-deep-learning.gift` y `checklist-entrega.md`.
   - `checklist-entrega.md`.
3. Valorar ampliación de R en UD2, especialmente análisis estadístico y visualizaciones de EDA.
4. Hacer revisión final de `git status`, rutas vacías, ignorados y build antes de cerrar commit.

## Continuación — 2026-07-05 (UD4 `euromillones`)

### Hecho

- `euromillones/` queda conservado en UD4 como actividad crítica sobre límites de ML, no como promesa predictiva.
- Añadido `04-deep-learning/03-practicas/modelado-proyectos/euromillones/README.md`.
- Confirmado que los CSV locales de Euromillones están ignorados por Git; si se usan, deben distribuirse por Moodle/fuente controlada.
- La actividad queda fuera del itinerario canónico salvo que el profesorado quiera trabajar explícitamente pensamiento crítico sobre ML.

### Siguiente paso recomendado

Revisar `used-cars-dl-tabular/` y después `boston-housing/` para cerrar los proyectos prácticos de UD4 antes de tocar evaluación.

## Continuación — 2026-07-05 (regla operativa)

### Hecho

- Creado `AGENTS.md` en la raíz del repositorio.
- Añadida regla obligatoria: después de cualquier cambio significativo, decisión, limpieza, movimiento de material o cierre parcial, hay que actualizar `ESTADO_ACTUAL_Y_PENDIENTES.md` en el mismo turno.
- Añadida regla para subagentes: deben actualizar la hoja de ruta o devolver el bloque exacto que haya que incorporar.

### Motivo

Evitar que el estado real del saneamiento y los pendientes quede desfasado respecto al trabajo realizado.

## Continuación — 2026-07-05 (`used-cars-dl-tabular`)

### Hecho

- Auditada la carpeta `04-deep-learning/03-practicas/modelado-proyectos/used-cars-dl-tabular/` sin ejecutar notebooks pesados.
- Revisados los tres notebooks incluidos:
  - `keras_notebook2.ipynb`: se mantiene como ejemplo principal Keras de regresión tabular.
  - `tf_keras_notebook.ipynb`: se mantiene como variante avanzada/incompleta por PyArrow/Vaex/Parquet y bloque DEAP.
  - `pytorch_notebook.ipynb`: queda identificado como pendiente de refactor porque importa PyTorch pero conserva flujo Keras.
- Reescrito el `README.md` del proyecto con objetivo docente, datos no versionados, notebooks, prerequisitos, criterios de evaluación honesta y advertencias de no versionar datasets/`mlruns`/modelos.
- Actualizados `04-deep-learning/00-decisiones-reorganizacion.md` y `04-deep-learning/00-pendientes-revision.md` con la decisión y la deuda técnica concreta.

### Decisión

`used-cars-dl-tabular` se mantiene en UD4 como práctica de regresión tabular con redes neuronales, pero queda cerrado sólo a nivel documental. No se considera cerrado como práctica ejecutable completa hasta refactorizar o retirar la falsa variante PyTorch y preparar una muestra de datos reproducible.

### Queda pendiente

- Refactorizar `pytorch_notebook.ipynb` si se quiere una práctica PyTorch real, o renombrarlo/archivarlo.
- Decidir si `tf_keras_notebook.ipynb` se usa como variante avanzada de profesor o se simplifica.
- Preparar dataset reducido o instrucciones controladas de descarga si se convierte en tarea evaluable.
- Siguiente foco recomendado en UD4: revisar recursos (`blackfriday/`, `modelado-entornos/`, `captura.mp4`) antes de tocar evaluación.

## Continuación — 2026-07-06 (`boston-housing`)

### Hecho

- Auditada la carpeta `04-deep-learning/03-practicas/modelado-proyectos/boston-housing/` sin instalar dependencias ni ejecutar entrenamiento pesado.
- Confirmado que `data/housing.csv` es pequeño (~49 KB, 506 filas) y está permitido por excepción explícita en `.gitignore` pese a las reglas globales `*.csv` y `data/`.
- Confirmado que los cuatro scripts (`Keras`, `Pytorch`, `SciKeras`, `SciPytorch`) cargan el dataset con ruta relativa robusta basada en `Path(__file__)`.
- Reescrito el `README.md` del proyecto con objetivo docente, scripts incluidos, dataset versionado, métricas esperadas, limitaciones éticas de Boston Housing y deuda técnica.
- Actualizados `04-deep-learning/00-decisiones-reorganizacion.md` y `04-deep-learning/00-pendientes-revision.md` con el cierre documental y los pendientes metodológicos.

### Decisión

`boston-housing` se mantiene en UD4 como práctica de regresión tabular con redes neuronales. El saneamiento documental queda cerrado, pero no se considera práctica evaluable canónica hasta corregir baseline, escalado antes del split, métricas en unidades originales y tratamiento ético del dataset.

### Queda pendiente

- Si se usa con alumnado, preparar una versión limpia de los scripts: baseline, split antes de escalado, MAE/RMSE/R² en unidades originales y reflexión ética.
- Continuar el saneamiento de UD4 por recursos pendientes: `blackfriday/`, `modelado-entornos/` y `captura.mp4`.
- Después, revisar evaluación UD4 (`rubrica.md`, `cuestionario-deep-learning.gift`, `checklist-entrega.md`).

## Cierre de sesión — 2026-07-06

### Hecho en esta sesión

- Añadido `AGENTS.md` en la raíz con la regla operativa de actualizar esta hoja de ruta tras cada cambio significativo.
- Cerrado documentalmente `used-cars-dl-tabular/`:
  - se mantiene en UD4 como regresión tabular con redes neuronales;
  - `keras_notebook2.ipynb` queda como ejemplo principal;
  - `tf_keras_notebook.ipynb` queda como variante avanzada/incompleta;
  - `pytorch_notebook.ipynb` queda como deuda técnica explícita.
- Cerrado documentalmente `boston-housing/`:
  - se mantiene en UD4 como regresión tabular con redes neuronales;
  - `housing.csv` queda como dataset pequeño versionable;
  - se documentan las limitaciones éticas y metodológicas del dataset;
  - queda deuda técnica si se convierte en práctica evaluable.

### Estado Git al cierre

- `236` borrados.
- `12` modificados.
- `30` nuevos sin trackear.
- No se ha hecho commit.
- `ESTADO_ACTUAL_Y_PENDIENTES.md` está ignorado por Git y no aparece en `git status`.

### Queda por hacer mañana

1. Revisar recursos UD4:
   - `04-deep-learning/05-recursos/modelado-datos/blackfriday/`
   - `04-deep-learning/05-recursos/modelado-entornos/`
   - `04-deep-learning/05-recursos/captura.mp4`
2. Revisar evaluación UD4:
   - `04-deep-learning/04-evaluacion/rubrica.md`
   - `04-deep-learning/04-evaluacion/cuestionario-deep-learning.gift`
   - `04-deep-learning/04-evaluacion/checklist-entrega.md`
3. Valorar ampliación opcional de R en UD2.
4. Hacer revisión final de rutas vacías, ignorados, `git status` y build antes de preparar commit.

### Siguiente paso recomendado

Empezar por los recursos UD4, primero `blackfriday/`, porque define si todavía queda material práctico de regresión con redes neuronales que deba enlazarse desde la evaluación.

## Continuación — 2026-07-06 (commits temáticos)

### Hecho

- Consolidados los cambios pendientes en 3 commits temáticos:
  - `d9b615a4` — `chore(repo): add workflow and traceability artifacts`
  - `b10d8149` — `refactor(ud4): split applied deep learning materials`
  - `12929f21` — `refactor(ud4): reorganize tabular project materials`
- Corregido whitespace final en `04-deep-learning/90-archivo/fundamentos-old/Codigo/activationFunctions.py` antes de commitear el archivo histórico.
- Verificado `git status --short`: sin cambios pendientes versionados tras los commits.

### Siguiente paso recomendado

Continuar con la revisión de recursos UD4, empezando por `04-deep-learning/05-recursos/modelado-datos/blackfriday/`, y después revisar `modelado-entornos/` y `captura.mp4` antes de ajustar la evaluación UD4.

## Continuación — 2026-07-06 (recursos UD4)

### Hecho

- Revisado `04-deep-learning/05-recursos/modelado-datos/blackfriday/`:
  - contiene `blkfri_train.csv` (~25 MB) y `blkfri_test.csv` (~9,6 MB), ambos ignorados por Git por la regla global `*.csv`;
  - no hay práctica activa que lo enlace actualmente;
  - se añade `README.md` y queda como recurso local opcional de regresión tabular, no como práctica evaluable canónica.
- Revisado `04-deep-learning/05-recursos/modelado-entornos/`:
  - se mantiene como colección de plantillas docentes de entorno;
  - se añade `README.md`;
  - se corrige activación de conda en scripts, `set -euo pipefail`, comillas en `keras>=3.0` y canal `nvidia` en `environment.yml`.
- Revisado `04-deep-learning/05-recursos/captura.mp4`:
  - no tiene referencias activas;
  - se mueve a `04-deep-learning/90-archivo/recursos/captura.mp4` como archivo local ignorado, no versionado.

### Decisión

Los recursos UD4 quedan saneados a nivel documental. No se enlaza `blackfriday` ni `captura.mp4` desde la evaluación. Los entornos quedan como apoyo, no como contrato de instalación obligatorio.

### Siguiente paso recomendado

Revisar evaluación UD4: `04-evaluacion/rubrica.md`, `cuestionario-deep-learning.gift` y `checklist-entrega.md`, para asegurar que ya no evalúan visión/NLP/transformers y que encajan con Deep Learning base.

## Continuación — 2026-07-06 (evaluación UD4)

### Hecho

- Revisada `04-deep-learning/04-evaluacion/rubrica.md`: ya está centrada en los tres laboratorios base de UD4 y no requiere cambios.
- Revisado `04-deep-learning/04-evaluacion/checklist-entrega.md`: mantiene una nota explícita de frontera para derivar visión/NLP a UD8/UD6; no evalúa esos bloques como UD4.
- Ajustado `04-deep-learning/04-evaluacion/cuestionario-deep-learning.gift`:
  - se retiran preguntas canónicas sobre CNN/Transformer;
  - el bloque final queda centrado en generalización, RNN/LSTM como arquitectura puente, early stopping y frontera de decisión.
- Actualizado `04-deep-learning/04-evaluacion/README.md` para describir el GIFT como fundamentos, backpropagation, frameworks, regularización y arquitecturas puente.
- Actualizado `04-deep-learning/00-pendientes-revision.md` con la revisión de evaluación.

### Decisión

La evaluación canónica de UD4 queda alineada con Deep Learning base. Visión aplicada y NLP/Transformers quedan sólo como frontera documentada y se evalúan desde UD8 y UD6 respectivamente.

### Siguiente paso recomendado

Hacer revisión final de rutas vacías, ignorados, `git status` y `mkdocs build --strict` antes de cerrar el saneamiento de UD4 con commit final si procede.

## Continuación — 2026-07-06 (cierre técnico UD4)

### Verificación realizada

- `mkdocs build --strict` ejecutado correctamente; documentación generada sin errores bloqueantes.
- Revisadas rutas vacías en UD4/UD6/UD8/UD10 y eliminados directorios residuales vacíos.
- Verificado `git status --short`: limpio tras los commits realizados.
- Verificados ignorados relevantes:
  - `04-deep-learning/05-recursos/modelado-datos/blackfriday/*.csv` sigue ignorado por `*.csv`.
  - `04-deep-learning/90-archivo/recursos/captura.mp4` sigue ignorado por `*.mp4`.

### Estado

El saneamiento estructural de UD4 queda cerrado a nivel operativo: teoría separada, recursos revisados, evaluación alineada y build estricto validado.

### Pendiente no bloqueante

- [x] Valorar y reforzar ampliación opcional de R en UD2: resuelto el 2026-07-06 con itinerario R/Titanic ampliado, entrega y rúbrica. Queda sólo probar ejecución completa con paquetes concretos (`dplyr`, `ggplot2`, `tibble`, `lubridate`, `rmarkdown`, `knitr`).
- Decidir en otro momento si alguna práctica UD4 (`used-cars-dl-tabular`, `boston-housing`, `blackfriday`) se convierte en tarea evaluable plenamente reproducible.

## Continuación — 2026-07-06 (UD2 R opcional)

### Hecho

- Revisado el material R existente en UD2.
- Confirmado que ya había un bloque activo en `02-tratamiento-datos/03-practicas/r_exercises_titanic_with_tests/` con ejercicios `.Rmd` para alumnado y material de profesor en `99-profesor/practicas/`.
- Añadido `README.md` al itinerario R/Titanic para dejar clara la decisión docente.
- Actualizados los README de UD2, teoría y evaluación para presentar R como itinerario opcional Pandas ↔ dplyr.
- Actualizados los registros de UD4 que mantenían R como pendiente transversal.

### Decisión

R se conserva como **itinerario opcional de ampliación** para análisis estadístico, visualización y EDA, centrado en Titanic y comparación Pandas ↔ dplyr. No sustituye el eje obligatorio de UD2: Python, Pandas, Matplotlib y Seaborn.

### Estado

El pendiente de valorar ampliación de R en UD2 queda resuelto documentalmente.

### Siguiente paso recomendado

Validar con `mkdocs build --strict` y hacer commit temático de la decisión UD2/R.


## Continuación — 2026-07-06 (diagnóstico de suficiencia R)

### Hecho

- Revisado el contenido real de los `.Rmd` activos del itinerario R/Titanic.
- Detectado que el material actual sirve como primer contacto, pero no como suficiencia profesional básica.
- Creado `02-tratamiento-datos/00-r-itinerario-laboral.md` con diagnóstico, brechas y ampliación mínima propuesta.
- Actualizado el README del itinerario R para no presentarlo como suficiente si el objetivo es empleabilidad con R.

### Decisión

R se mantiene como itinerario opcional, pero debe reforzarse si queremos que el alumnado pueda defenderse en un entorno laboral donde se use R/tidyverse.

### Siguiente paso recomendado

Implementar la ampliación mínima del itinerario R: transformación con `mutate`, agrupaciones, joins, `ggplot2`, mini-EDA completo y comparativa Pandas ↔ dplyr.

## Continuación — 2026-07-06 (ampliación mínima R UD2)

### Hecho

- Reforzado el itinerario R activo en `02-tratamiento-datos/03-practicas/r_exercises_titanic_with_tests/`.
- Rehechos los `.Rmd` de alumno para cubrir:
  - carga e inspección de datos;
  - selección, filtrado y ordenación;
  - `mutate`, `group_by` y `summarise`;
  - `left_join` con tabla auxiliar;
  - fechas con `lubridate`;
  - visualización con `ggplot2`;
  - mini-EDA con conclusiones.
- Añadidos:
  - `00_instalacion_y_entorno_R.md`;
  - `06_comparativa_pandas_dplyr.md`.
- Actualizado `02-tratamiento-datos/00-r-itinerario-laboral.md` para reflejar que la ampliación mínima ya está aplicada.

### Verificación

- `mkdocs build --strict` ejecutado correctamente.
- Sintaxis de chunks R validada con `Rscript parse(...)`.
- La ejecución completa de los `.Rmd` queda validada el 2026-07-07 tras eliminar la dependencia de `tidyverse` y `readr`.

### Estado

R queda ahora como itinerario opcional con suficiencia operativa básica razonable para defenderse en un contexto donde se use R para datos; los `.Rmd` activos renderizan correctamente con paquetes concretos.


## Continuación — 2026-07-06 (R UD2: evaluación y soluciones)

### Hecho

- Añadida `02-tratamiento-datos/03-practicas/r_exercises_titanic_with_tests/07_entrega_itinerario_R.md` con evidencias mínimas de entrega.
- Añadida `02-tratamiento-datos/04-evaluacion/rubrica-itinerario-r.md` para evaluar el itinerario R si se activa como actividad.
- Actualizado `02-tratamiento-datos/04-evaluacion/README.md` para enlazar la rúbrica R.
- Actualizadas localmente las soluciones de profesor en `02-tratamiento-datos/99-profesor/practicas/*_R_profesor.Rmd`.

### Nota Git

`99-profesor/` está ignorado por Git mediante la regla `*profe*`, así que las soluciones docentes quedan como material local privado y no se versionan.

### Verificación

Renderizados correctamente los `.Rmd` activos del itinerario R con `dplyr`, `ggplot2`, `tibble`, `lubridate`, `rmarkdown` y `knitr`.

## Continuación — 2026-07-06 (regla anti-pendientes obsoletos)

### Hecho

- Reforzada la regla operativa en `AGENTS.md` para evitar que tareas ya realizadas sigan apareciendo como pendientes.
- Añadida sección explícita "Regla anti-pendientes obsoletos".

### Decisión

Cada vez que se complete una tarea, pendiente o decisión, debe actualizarse inmediatamente `ESTADO_ACTUAL_Y_PENDIENTES.md` antes de iniciar otro bloque de trabajo.

La actualización debe corregir contradicciones entre secciones antiguas y nuevas, cambiar estados `[ ]`/`[~]` a `[x]` cuando proceda y retirar de "Próximas acciones sugeridas" lo que ya esté hecho.

### Siguiente paso recomendado

Aplicar esta regla como cierre obligatorio de cada bloque de trabajo.


## Continuación — 2026-07-07 (UD12 evidencia de negocio y automatización)

### Hecho

- Añadida en `12-proyecto-integrado/01-teoria/proyecto.md` la sección obligatoria de negocio, automatización y conveniencia.
- Reforzados `checkpoints_proyecto_final.md`, `evaluacion.md` y `README.md` para exigir proceso afectado, usuarios, valor esperado, riesgos, alternativa descartada y criterio de conveniencia.

### Resultado posterior

- UD7 quedó completada el 2026-07-07 con la evidencia complementaria de convergencia tecnológica, seguridad y toma de decisiones.

### Siguiente paso recomendado

Volver al bloque general de seguimiento del curso: `Prueba_CE`, `.Rmd` de R y validación GIFT.


## Continuación — 2026-07-07 (UD7 evidencia de negocio, seguridad y decisión)

### Hecho

- Añadido en `07-convergencia-herramientas/01-teoria/10_stack_convergente.md` el recordatorio explícito de proceso afectado, usuarios, riesgos y conveniencia.
- Reforzados `criterios_evaluacion.md` y `rubrica_proyecto.md` para exigir el bloque de impacto/seguridad/conveniencia en el informe del proyecto de UD7.
- Actualizado `07-convergencia-herramientas/README.md` para resumir el nuevo criterio de cierre.

### Resultado

- El proyecto de UD7 ya deja explícito que no basta con integrar herramientas: también debe justificar el efecto sobre negocio/proceso, la seguridad y la conveniencia de la solución.

### Siguiente paso recomendado

Volver al bloque general de seguimiento del curso: `Prueba_CE`, `.Rmd` de R y validación GIFT.


## Continuación — 2026-07-07 (R UD2 sin metapaquete tidyverse)

### Hecho

- Sustituida la carga de `library(tidyverse)` en los `.Rmd` del itinerario R por paquetes concretos: `dplyr`, `ggplot2`, `tibble`, `lubridate`, `rmarkdown`, `knitr` según corresponda.
- Actualizada la guía `00_instalacion_y_entorno_R.md` para instalar sólo los paquetes necesarios.
- Actualizada esta hoja de ruta para no bloquear la prueba por el metapaquete `tidyverse`.

### Motivo

`tidyverse` como metapaquete puede fallar al compilar por una dependencia no usada directamente por el itinerario. Además, la lectura de CSV pasa a `read.csv()` de R base para evitar depender de `readr`.

### Siguiente paso recomendado

Instalar/verificar `dplyr`, `ggplot2`, `tibble`, `lubridate`, `rmarkdown`, `knitr`, y renderizar los `.Rmd` en orden.


## Continuación — 2026-07-07 (R UD2 render validado)

### Hecho

- Eliminada también la dependencia de `readr`: los `.Rmd` leen CSV con `read.csv()` de R base.
- Verificado que están disponibles `dplyr`, `ggplot2`, `tibble`, `lubridate`, `rmarkdown` y `knitr`.
- Renderizados correctamente los seis `.Rmd` activos del itinerario R en salida temporal.

### Resultado

El itinerario R deja de depender de `tidyverse` y `readr`, reduciendo problemas de compilación. El pendiente de ejecución completa de `.Rmd` queda cerrado.

### Siguiente paso recomendado

Quedan como pendientes reales: revisión visual del seguimiento Excel, validación GIFT en Moodle y decisiones futuras sobre prácticas UD4 si se quieren convertir en evaluables reproducibles.

## Cierre de sesión — 2026-07-07 (commits y push)

### Hecho

- Consolidados y subidos a `origin/main` los cambios de cierre:
  - `2ab19c0b docs(ud12): require business impact evidence`;
  - `3a75583c docs(ud7): require impact and safety rationale`;
  - `e9120907 fix(ud2): remove tidyverse dependency from R itinerary`.
- Verificado que `main` queda sincronizada con `origin/main`.
- UD12 queda reforzada con evidencia de negocio, automatización y conveniencia.
- UD7 queda reforzada con evidencia de impacto, seguridad y toma de decisiones.
- UD2/R queda validada sin depender de `tidyverse` ni `readr`; los seis `.Rmd` activos renderizan correctamente.

### Queda pendiente

1. Revisar visualmente `SEGUIMIENTO_CURSO_PIA.xlsx`, especialmente `Prueba_CE`, en LibreOffice/Excel.
2. Validar los cuestionarios GIFT en Moodle cuando la plataforma esté disponible.
3. Decidir más adelante si `used-cars-dl-tabular`, `boston-housing` o `blackfriday` pasan a tareas evaluables plenamente reproducibles.
4. Si se quiere resolver el entorno R del sistema por limpieza, revisar la incompatibilidad de `systemfonts` que bloquea `ragg`/`tidyverse`; no es bloqueante para el repo.

### Siguiente paso recomendado

Retomar por la revisión visual del libro de seguimiento (`SEGUIMIENTO_CURSO_PIA.xlsx`) o por la validación GIFT si Moodle ya está disponible.

## Cierre de sesión — 2026-07-11 (revisión de estado)

### Hecho

- Verificado que `main` está limpia y sincronizada con `origin/main`.
- Confirmado que UD12 ya fue blindada y subida en el commit `2ab19c0b`: incluye evidencia de negocio, automatización y conveniencia del modelo.
- Corregida la presentación de esta hoja de ruta: el snapshot vigente es 2026-07-07 y las continuaciones de junio quedan identificadas como historial sustituido.

### Queda pendiente

1. Revisar visualmente `SEGUIMIENTO_CURSO_PIA.xlsx`, especialmente `Prueba_CE`, en LibreOffice/Excel.
2. Validar los cuestionarios GIFT en Moodle cuando la plataforma esté disponible.
3. Decidir, sólo si interesa convertirlas en evaluables reproducibles, el destino de `used-cars-dl-tabular`, `boston-housing` y `blackfriday` de UD4.
4. Opcional: limpiar la incompatibilidad de `systemfonts` que bloquea `ragg`/`tidyverse` en el entorno R; no afecta al itinerario activo ni al repositorio.

### Siguiente paso recomendado

Abrir `SEGUIMIENTO_CURSO_PIA.xlsx` y revisar `Prueba_CE`; es el único pendiente operativo que no depende de un servicio externo.

## Continuación — 2026-07-14 (validación visual del seguimiento)

### Hecho

- Confirmado por el usuario que `SEGUIMIENTO_CURSO_PIA.xlsx` se abre correctamente.
- Cerrada la revisión visual inicial del libro, incluida la hoja `Prueba_CE`.

### Queda pendiente

1. Validar los cuestionarios GIFT en Moodle cuando la plataforma esté disponible.
2. Completar alumnado, grupos, CE previstos, pesos reales y fechas cuando vaya a comenzar el uso en aula.
3. Decidir, sólo si interesa convertirlas en evaluables reproducibles, el destino de `used-cars-dl-tabular`, `boston-housing` y `blackfriday` de UD4.

### Siguiente paso recomendado

Validar los cuestionarios GIFT de UD1 y UD2 en Moodle cuando la plataforma esté disponible; hasta entonces no queda ningún pendiente operativo inmediato que bloquee el uso del repositorio.

## Cierre operativo — 2026-07-14

- El repositorio queda declarado **semicerrado**: apto para uso docente, sin trabajo inmediato obligatorio.
- Los cambios futuros se tratarán como mejoras surgidas de revisiones en profundidad o de la experiencia de aula, no como deuda que impida utilizar el material actual.
- Se mantienen únicamente los pendientes condicionados por Moodle, la preparación de datos reales del curso y decisiones opcionales sobre prácticas de UD4.

## Decisión Python — 2026-07-16

- **Python 3.12** será la versión objetivo para todos los entornos conda/mamba del curso.
- Las versiones actuales (julio 2026) de numpy (2.5.1), pandas (3.0.3), scipy (1.18.0), scikit-learn (1.9.0), torch (2.13.0), keras (3.15.0), matplotlib (3.11.0), transformers (5.14.0), tensorflow (2.21.0) y polars (1.42.1) son todas compatibles con 3.12.
- El sistema base (Python 3.10.9) no se actualiza; el trabajo se hace por entorno conda/mamba.
- **Acción futura (≈ oct 2026)**: re-verificar compatibilidad de versiones antes del inicio del curso, ya que las librerías pueden haber actualizado sus requisitos mínimos de Python.

## Continuación — 2026-07-27 (CRISP-DM y prevención de fuga de datos en UD3)

### Hecho

- Incorporado `03-machine-learning/01-teoria/05a-marco-crisp-dm.md` como marco breve, iterativo y transversal para proyectos de datos de UD3; enlazado desde el índice y la ruta recomendada de teoría.
- Delimitada la relación con Medallion: CRISP-DM organiza el proyecto de ML en PIA y Medallion conserva su papel de arquitectura de capas del dato en Sistemas de Big Data, sin duplicar contenido.
- Aplicada una trazabilidad CRISP-DM mínima al Lab1 de creación de datasets, al capstone de películas y a sus instrumentos de evaluación.
- Corregida `03-machine-learning/01-teoria/05-preparacion-datos-ml.md`: separación train/test antes de ajustar imputación, codificación y escalado; ejemplo reproducible con `ColumnTransformer` y `Pipeline`.
- Añadida la comprobación anti-fuga de datos al checklist y a la rúbrica del capstone.
- Auditados y reforzados los notebooks P1–P3: P1 queda como EDA; P2 y P3 ya separan antes de transformar, seleccionan con CV sobre entrenamiento y reservan test para la evaluación final única.
- Ejecutado el flujo equivalente de P3 con un dataset sintético temporal de 400 películas: `Pipeline`, `GridSearchCV` y evaluación final funcionaron; las métricas obtenidas son solo evidencia técnica, no resultados docentes.

### Pendiente real

- Ejecutar P2 y P3 con un `movies.csv` representativo antes de distribuirlos al alumnado, para comprobar dependencias, nombres de columnas y resultados sobre datos reales.

### Siguiente paso recomendado

Cuando esté disponible el dataset del capstone, ejecutar primero P3 y conservar como evidencia las métricas y el análisis de errores generados; después verificar P2 con el entorno PyCaret correspondiente.

## Continuación — 2026-07-28 (Capstone P2: flujo anti-fuga)

### Hecho

- Reforzados los notebooks de alumno y profesor de P2 (PyCaret) y su guía con un flujo reproducible: `train_size=0.8`, `session_id=42`, CV de 5 folds y métrica explícita (`F1`, justificable según el caso) para comparar/ajustar solo sobre entrenamiento.
- Se normalizaron los identificadores de celda de ambos notebooks P2 para `nbformat` 4.5. El notebook docente está ignorado por patrón, aunque no está versionado en este clon; deberá añadirse de forma explícita al consolidar esta corrección.
- La evaluación final se documenta mediante una única llamada a `predict_model(selected_model)` sobre el holdout reservado; se prohíbe ajustar o finalizar el modelo antes de esa comprobación. `finalize_model` queda solo para despliegue posterior y no es una nueva evaluación.
- Añadida evidencia mínima revisable: tabla de configuración, resultados de CV, ajustes y métricas/predicciones de holdout, sin inventar resultados.

### Siguiente paso recomendado

Reforzar P3 (modelo manual) con el patrón explícito `train_test_split` → `Pipeline`/CV sobre entrenamiento → evaluación final única en test.

## Continuación — 2026-07-28 (entorno Pixi aislado para P2/PyCaret)

### Hecho

- Creado `ud3-pycaret` como entorno Pixi autónomo para P2: Python 3.11, NumPy 1.26, pandas 2.1, SciPy 1.11, Jupyter e IPykernel junto con PyCaret 3.3.
- Reorganizada la base común como feature `base`; los entornos normales (`default`, `ud3`, `ud3-datasets`, `ud4`) la componen explícitamente, mientras que `ud3-pycaret` no la mezcla.
- Esta separación es necesaria porque PyCaret 3.3 admite NumPy `>=1.21,<1.27`, incompatible con NumPy 2 de la base docente; se ha fijado la serie 1.26 ya validada.
- Resuelto e instalado el entorno; `pixi lock --check` e importaciones de Python, NumPy, pandas, SciPy, scikit-learn y PyCaret han pasado.
- Ejecutado P2 sobre el dataset sintético temporal de 400 películas: holdout 80/20, CV de 5 folds y evaluación final se completaron correctamente. Las métricas son evidencia técnica, no resultados docentes.
- Validado `ud3-pycaret` desde un clon limpio, sin depender de archivos del repositorio original.
- Actualizadas la guía P2 y el manual de Pixi con el comando y la razón del aislamiento.
- Eliminada la referencia ejecutable a cuML: P2 es CPU-only. La guía y ambos notebooks cargan únicamente el CSV docente no versionado desde `03-machine-learning/03-practicas/midterm-capstone/Peliculas/Practica_Peliculas_OK/data/movies.csv` y distinguen ese dato del smoke test sintético temporal y del CSV bruto de Lab1.

### Pendiente real

- Ejecutar P2 y P3 con un `movies.csv` representativo antes de distribuirlos al alumnado, para comprobar columnas, resultados y análisis de errores sobre datos reales.
- Validar el nuevo lockfile y `ud3-pycaret` en Windows y macOS antes del inicio del curso.

### Siguiente paso recomendado

Construir y validar el dataset real del capstone; después repetir P2 y P3 con ese CSV antes de distribuirlos.

## Continuación — 2026-07-28 (FLAML experimental en UD3)

### Hecho

- Añadido `ud3-flaml` como entorno Pixi experimental que compone la base y UD3, sin GPU ni dependencias de PyCaret.
- Incorporado `03-machine-learning/02-ejemplos/flaml/` con un ejemplo autocontenido: holdout estratificado, búsqueda AutoML limitada por tiempo y evaluación final única con datos sintéticos.
- Actualizados el manual Pixi y la guía P2 para presentar FLAML como alternativa ligera en observación, no como requisito ni sustitución de PyCaret.
- Verificado el entorno y el ejemplo con datos sintéticos; sus métricas se consideran exclusivamente evidencia técnica.

### Pendiente real

- Valorar durante el curso FLAML con un dataset real y decidir si aporta suficiente valor docente para ampliar o sustituir alguna práctica de AutoML.

## Continuación — 2026-07-29 (portabilidad de rutas del capstone)

### Hecho

- Corregida la carga de `movies.csv` en los notebooks P2 y P3, tanto de alumnado como de profesorado: ya no depende de iniciar Jupyter en la raíz del repositorio.
- Los notebooks buscan de forma limitada la raíz de PIA desde el directorio de trabajo de Jupyter y cargan la ubicación única `03-machine-learning/03-practicas/midterm-capstone/Peliculas/Practica_Peliculas_OK/data/movies.csv`.
- Actualizadas las guías P2 y P3 para indicar que Jupyter puede iniciarse desde la raíz o desde la carpeta del notebook, manteniendo la misma ruta de datos y procedencia.
- Validada la carga desde los directorios reales de los cuatro notebooks con un `movies.csv` sintético temporal; P3 completó separación, `Pipeline` y `GridSearchCV` antes de la evaluación gráfica, y P2 cargó el CSV en su entorno aislado PyCaret. El fixture temporal fue eliminado.

### Pendiente real

- Construir y validar el `movies.csv` docente a partir de las fuentes de películas antes de distribuir el capstone: adquisición desde las APIs, emparejamiento entre fuentes, normalización de columnas y definición documentada de la variable objetivo.
- Validar los entornos Pixi en Windows/macOS antes del inicio del curso; la instalación desde clon limpio ya está comprobada.

### Siguiente paso recomendado

Diseñar primero el contrato del dataset docente `movies.csv` (fuentes, identificadores para emparejar, columnas, reglas de limpieza y variable objetivo); después implementar su adquisición reproducible a partir de Lab1.

## Continuación — 2026-07-29 (P3 ejecutable de extremo a extremo)

### Hecho

- Añadido `matplotlib >=3.8,<4` a la feature `ud3` de Pixi y actualizado `pixi.lock` para todas las plataformas declaradas.
- Verificado `pixi lock --check`, la importación de Matplotlib y la autonomía de `ud3-pycaret` (`PyCaret 3.3.2` con `NumPy 1.26.4`).
- Ejecutada la solución docente P3 desde su directorio real con un `movies.csv` sintético temporal: separación estratificada, `Pipeline`, `GridSearchCV`, métricas finales y `ConfusionMatrixDisplay` renderizada. El fixture fue eliminado.
- Ajustados los notebooks P3 para llamar explícitamente a `plt.show()` después de la matriz de confusión, de modo que el gráfico se renderice de forma visible en Jupyter.

### Pendiente real

- Sigue pendiente el dataset docente real y la validación del lockfile en Windows y macOS; el clon limpio ya está comprobado.

### Siguiente paso recomendado

Definir e implementar la adquisición y normalización reproducible del `movies.csv` docente antes de su distribución.

## Continuación — 2026-07-30 (migración de guías UD3 a Pixi)

### Hecho

- Migradas las guías operativas activas de UD3 que presentaban Poetry como flujo de trabajo: guía de proyecto, guía de datasets, ejemplos FastAPI y Streamlit, y actividad/plantilla de Lab3.
- Renombrada la guía de proyecto a `03-machine-learning/01-teoria/10-guia-proyecto-python-pixi.md` y actualizado su índice.
- Pixi queda como ruta operativa: `ud3`, `ud3-datasets` y `ud3-pycaret` se usan cuando la actividad ya tiene entorno PIA; FastAPI/Streamlit se presentan como proyectos Pixi independientes con su propio `pixi.toml` y `pixi.lock`.
- Poetry se mantiene solo como nota mínima para publicación de paquetes, sin comandos operativos.

### Pendiente real

- Ejecutar los ejemplos de FastAPI y Streamlit desde un proyecto Pixi independiente antes de distribuirlos, incluida la comprobación en Windows y macOS.

### Siguiente paso recomendado

Crear un proyecto temporal Pixi para cada ejemplo de despliegue y comprobar el arranque de Uvicorn y Streamlit; no modificar el entorno común de UD3 sin una necesidad curricular concreta.

## Continuación — 2026-07-31 (validación FastAPI/Pixi)

### Hecho

- Validada estáticamente la guía y el ejemplo FastAPI como proyecto Pixi independiente: no dependen del `pixi.toml` ni del `pixi.lock` comunes.
- Corregida la guía para incluir `scikit-learn`, necesario en tiempo de carga para el modelo serializado por el ejemplo.
- Se creó un proyecto temporal fuera del repositorio; Pixi pudo inicializar su manifiesto, pero no resolver las dependencias dentro del sandbox porque la caché habitual es de solo lectura y la descarga de `conda-forge` queda bloqueada por DNS/red. No se modificó el entorno común.

### Pendiente real

- Repetir la comprobación funcional de FastAPI en un entorno con acceso a `conda-forge`: resolver e instalar el proyecto temporal, crear o copiar `outputs/modelo_regresion.pkl`, arrancar `pixi run uvicorn main:app` y consultar `GET /` y `POST /predict`.
- Validar posteriormente el mismo flujo en Windows y macOS.

### Siguiente paso recomendado

Validar el dataset docente `movies.csv` del capstone. La comprobación funcional de Streamlit sigue pendiente en un entorno con acceso a `conda-forge`.

## Continuación — 2026-07-31 (validación Streamlit/Pixi)

- Validada estáticamente la guía y el ejemplo Streamlit como proyecto Pixi independiente: no dependen del `pixi.toml` ni del `pixi.lock` comunes.
- Corregida la guía para declarar las dependencias directas del ejemplo (`numpy` y `scikit-learn`) y acotar el artefacto a un modelo de scikit-learn serializado con `joblib`.
- La sintaxis de `app.py` se comprobó con `python -m py_compile`.
- Se creó un proyecto temporal fuera del repositorio y Pixi pudo inicializar su manifiesto, pero no resolver las dependencias dentro del sandbox: la descarga de `conda-forge` queda bloqueada por DNS/red (`Operation not permitted`). No se modificó el entorno común.
- Validación funcional completada por el usuario fuera del sandbox: el proyecto Pixi instaló las dependencias, Streamlit arrancó correctamente y la predicción respondió usando un modelo de demostración compatible.
- El aviso `Help agents write better Streamlit apps` de Streamlit 1.60.0 es una recomendación informativa de la CLI para instalar sus skills; no indica un fallo de la aplicación ni es necesario para el curso.

### Pendientes opcionales

- Probar el mismo flujo con un modelo docente real y en Windows/macOS cuando comience el curso y haya equipos disponibles; no bloquea la distribución porque el ejemplo funcional ya fue validado en Linux por el usuario.

### Siguiente paso recomendado

Retomar la construcción y validación del dataset docente `movies.csv` del capstone.

## Continuación — 2026-07-31 (pipeline reproducible del dataset del capstone)

### Hecho

- Definido el contrato `03-machine-learning/03-practicas/midterm-capstone/Peliculas/Practica_Peliculas_OK/DATASET_CONTRACT.md` para el snapshot local `data/movies.csv`: TMDB es la fuente principal y OMDb solo se consulta mediante el `imdb_id` obtenido desde TMDB.
- Implementado `mi_dataset_peliculas.build_capstone_dataset` y la tarea Pixi `capstone-movies-dataset`: adquiere, normaliza, valida y guarda el CSV local, junto con `movies.manifest.json` versionable (parámetros, esquema, recuentos, objetivo y SHA-256).
- El snapshot excluye IDs, títulos y métricas de valoración posteriores (`imdb_rating`, `vote_average`, `vote_count`). `rating_high` se deriva de OMDb (`imdbRating >= 7.0`) sin conservar el rating fuente.
- Añadidas validaciones automáticas de esquema, nulos, duplicados, rangos, valores binarios y balance mínimo de clases; los tests unitarios del contrato pasan sin claves ni red.
- Unificada P1, tanto alumnado como profesorado, con la ruta portátil que ya utilizan P2/P3. P3 incorpora además una exclusión defensiva de IDs y métricas prohibidas si aparecieran.

### Pendiente real

- [x] Generar el primer snapshot real con claves locales de TMDB y OMDb y revisar `movies.manifest.json`: completado el 2026-07-31 con 154 filas válidas y SHA-256 verificado.
- Ejecutar P2/P3 sobre ese CSV antes de distribuir el capstone.
- Validar después la reconstrucción controlada en Windows y macOS.

### Siguiente paso recomendado

Desde la raíz, con el `.env` local de Lab1 configurado: `pixi install --environment ud3-datasets` y `pixi run --environment ud3-datasets capstone-movies-dataset`; no distribuir el CSV hasta que P2 y P3 terminen contra ese snapshot.

## Continuación — 2026-07-31 (duplicados en la adquisición real del capstone)

### Hecho

- Reproducido y corregido el fallo `El snapshot contiene filas duplicadas` observado con las APIs reales. La causa era la paginación no estable de `discover/movie` ordenada por popularidad: una película puede cambiar de página durante la adquisición y repetirse con el mismo ID de TMDB.
- La adquisición deduplica ahora candidatos repetidos por ID de TMDB antes de consultar detalles y OMDb, y registra el recuento `duplicate_tmdb_candidates` en el manifiesto.
- No se ha relajado la validación final de filas duplicadas. Si dos IDs de TMDB distintos aparecen asociados al mismo `imdb_id`, el pipeline se detiene y muestra el conflicto en vez de ocultarlo.
- Añadidas pruebas de regresión para la repetición entre páginas y para el conflicto de identidad; pasan los 6 tests y la compilación de fuentes y tests.

### Pendiente real

- [x] Repetir la generación real del snapshot y revisar el manifiesto: completado el 2026-07-31; 154 filas, clases 62/92, un candidato TMDB duplicado descartado y SHA-256 coincidente.
- Ejecutar P3 y P2 contra el CSV resultante.
- Validar después la reconstrucción controlada en Windows y macOS.

### Siguiente paso recomendado

Ejecutar P3 contra el snapshot real y, si finaliza correctamente, validar después P2 en `ud3-pycaret`.

## Continuación — 2026-07-31 (primer snapshot real del capstone)

### Hecho

- Generado y validado `data/movies.csv` con 154 películas y el esquema docente acordado.
- Verificado `movies.manifest.json`: TMDB + OMDb por `imdb_id`, umbral `imdbRating >= 7.0`, 200 candidatos, un duplicado TMDB descartado, 3 películas sin `imdb_id`, una sin registro OMDb y 41 descartadas por contrato.
- Distribución de `rating_high`: 62 casos negativos (40,26 %) y 92 positivos (59,74 %).
- Comprobado que el SHA-256 del CSV coincide con el manifiesto: `0101bdc0c2e4df5b74366ab6bbd7ed9c35ba2a87586f59a56333df02e3758c84`.

### Pendiente real

- Ejecutar P3 y después P2 contra este snapshot real y revisar métricas, errores y adecuación pedagógica.
- Validar posteriormente la reconstrucción en Windows y macOS.

### Siguiente paso recomendado

Ejecutar P3 con el CSV real, conservando el test final para una única evaluación; después validar P2 en el entorno aislado `ud3-pycaret`.

## Continuación — 2026-07-31 (P3 ejecutado con el snapshot real)

### Hecho

- Ejecutada la solución docente `P3_Modelo_sol.ipynb` con las 154 filas del snapshot real mediante `nbconvert`, usando backend gráfico no interactivo y sin modificar el notebook fuente.
- Conservado el contrato anti-fuga: partición estratificada 80/20, preprocesamiento dentro de `Pipeline`, selección mediante `GridSearchCV` sobre entrenamiento y una única evaluación final sobre 31 casos de test.
- Mejor F1 media de validación cruzada: `0,7643`; Random Forest seleccionado con `n_estimators=200`, `max_depth=None` y `min_samples_leaf=2`.
- Métricas finales en test: accuracy `0,7419`, precision `0,7619`, recall `0,8421` y F1 `0,8000`.
- Revisados los ocho errores de clasificación mostrados por el notebook; no se han modificado los datos ni el modelo a partir del test final.

### Pendiente real

- Ejecutar P2 con el mismo snapshot en el entorno aislado `ud3-pycaret` y comparar sus evidencias de CV y test final.
- Validar posteriormente la reconstrucción y los entornos en Windows/macOS.

### Siguiente paso recomendado

Ejecutar P2 con `ud3-pycaret`, sin reutilizar el test para seleccionar o reajustar modelos.

## Continuación — 2026-07-31 (P2 ejecutado con el snapshot real)

### Hecho

- Ejecutada la solución docente `P2_PyCaret_sol.ipynb` con el snapshot real en el entorno aislado `ud3-pycaret`, mediante una copia temporal que no modifica el notebook fuente.
- PyCaret reservó 31 casos como holdout y utilizó 123 para entrenamiento con `StratifiedKFold` de 5 particiones.
- `compare_models(sort='F1')` seleccionó Ridge Classifier con F1 media `0,7521`; el ajuste sobre entrenamiento alcanzó F1 media `0,7563` (desviación `0,0598`).
- Evaluación final única sobre holdout: accuracy `0,5806`, AUC `0,5965`, recall `0,5263`, precision `0,7143` y F1 `0,6061`.
- El resultado queda como evidencia pedagógica: el rendimiento de CV no se trasladó al holdout y no se ha reajustado el modelo usando el test. P3 obtuvo F1 `0,8000` en el mismo holdout.

### Pendiente real

- [x] Revisar pedagógicamente la diferencia CV/holdout de P2: el usuario confirma que P2/P3 son utilizables para el curso y no se ampliará el snapshot ni se continuará optimizando estas prácticas en este bloque.
- Validar posteriormente la reconstrucción y los entornos en Windows/macOS.

### Siguiente paso recomendado

Consolidar el bloque actual de UD3/Pixi y volver a la revisión transversal del curso completo, priorizando carencias que afecten realmente a documentos, ejemplos o tareas del alumnado.

## Continuación — 2026-07-31 (bloqueos de revisión UD3/Pixi)

### Hecho

- Restaurado el contrato docente independiente de Lab1: `get_popular_movies`, `get_omdb_data`, `merge_tmdb_omdb` y `build_dataset.py` vuelven a generar el CSV exploratorio por título; el generador del capstone permanece separado en `build_capstone_dataset.py` y empareja solo por `imdb_id`.
- Corregido `experiment_MoviesDataSet.ipynb`: localiza `.env` correctamente, comprueba que ambas variables existen, no imprime sus valores y no conserva salidas con claves.
- Aplicado TDD estricto al contrato capstone: la validación rechaza cada columna cuyo dtype no coincida con `SCHEMA`; se añadieron pruebas negativas y pruebas de regresión del flujo Lab1.
- La escritura del snapshot y el manifiesto prepara y sincroniza archivos temporales antes de reemplazar los destinos; el hash del manifiesto se calcula sobre los bytes exactos del CSV preparado.
- Documentados el sesgo de muestreo por popularidad, la paginación inestable y el carácter constante de `adult` al usar `include_adult=false`; normalizadas a español neutro las instrucciones del contrato.

### Pendiente real

- No quedan bloqueos altos de esta revisión de UD3/Pixi. Las validaciones funcionales externas y multiplataforma siguen siendo no bloqueantes y se realizarán cuando corresponda durante el curso.

### Siguiente paso recomendado

Consolidar este bloque y continuar la revisión transversal del curso, sin profundizar más en P2/P3 salvo que el uso real en aula revele una necesidad concreta.

## Continuación — 2026-07-31 (coherencia transaccional del snapshot)

### Hecho

- Cerrado el último bloqueo de la re-revisión UD3/Pixi: `write_outputs()` conserva el par anterior de snapshot y manifiesto si falla la publicación del segundo archivo; una prueba simula exactamente ese fallo y verifica la restauración byte a byte.
- Añadida una prueba del camino correcto que comprueba la coincidencia entre el SHA-256 publicado y el CSV, y otra que demuestra que una ruta de snapshot externa al repositorio se rechaza antes de escribir.
- La CLI valida las rutas de snapshot y manifiesto antes de adquirir datos. Ambos destinos deben quedar dentro del repositorio y ser distintos.
- El notebook de exploración ya no depende de dónde se abra dentro del repositorio: localiza la raíz mediante `pixi.toml`, deriva la ruta exacta del proyecto y carga su `.env` sin imprimir valores secretos.

### Pendiente real

- No quedan bloqueos de la re-revisión UD3/Pixi. Las comprobaciones externas y multiplataforma permanecen como validaciones no bloqueantes para el curso.

### Siguiente paso recomendado

Consolidar el bloque UD3/Pixi y continuar la revisión transversal del material docente.

## Continuación — 2026-07-31 (navegación pública P0)

### Hecho

- Corregidas las 12 páginas `docs/unidades/ud01.md` a `ud12.md`: las cinco secciones de cada unidad apuntan a una página pública concreta, a la carpeta real del repositorio cuando contienen archivos no publicables, o indican expresamente que no hay material publicado.
- Añadida `docs/guia-inicio.md` como ruta común portal → clonar o descargar → elegir el entorno indicado → ejecutar notebooks o prácticas.
- Documentado que no existe un entorno único para todo el curso: solo se enumeran los entornos presentes en `pixi.toml` y, para el resto, se remite al README o al enunciado de la actividad.
- Añadida `scripts/check_public_unit_links.py`, integrada en el workflow de publicación, para comprobar las 60 secciones: 55 con destino y 5 marcadas sin material; los destinos de GitHub se contrastan además con rutas locales existentes.
- Verificados `mkdocs build --strict` y el comprobador de navegación: 12 unidades, 55 enlaces de sección válidos, 5 secciones sin material y cero enlaces internos rotos.

### Pendiente real

- Continuar la revisión transversal por UD9, UD4 y UD8, sin ampliar prácticas que ya son utilizables salvo que el trabajo en aula revele una necesidad.
- Mantener como no bloqueantes las validaciones externas de Moodle y las comprobaciones multiplataforma.

### Siguiente paso recomendado

Revisar UD9 desde la perspectiva del alumnado: orientación, ejemplos, prácticas, evaluación y comandos realmente ejecutables.

## Continuación — 2026-07-31 (ruta CPU/GPU de UD9)

### Hecho

- [x] Resuelta la contradicción sobre la evidencia CPU/GPU de UD9 en el README, el enunciado, la guía de prácticas, el checklist y la rúbrica.
- La evidencia evaluable de cuDF, cuML y benchmarking GPU requiere una GPU NVIDIA verificable.
- Google Colab con runtime GPU queda como ruta canónica para quien no disponga de GPU NVIDIA local; el profesorado puede indicar un runtime cloud equivalente.
- La ejecución CPU se admite para preparación y depuración, pero no como evidencia equivalente de aceleración GPU.
- Añadido un preflight breve para comprobar `nvidia-smi`, librerías, versiones y backend/dispositivo antes de empezar.
- Añadidos al preflight los comandos concretos para terminal y notebook/Colab.
- Actualizada la plantilla activa `01_project_template.ipynb`: el preflight falla sin GPU/RAPIDS, cuDF/cuML forman la ruta mínima obligatoria y sklearn queda únicamente como baseline CPU del benchmark.
- Ajustados `02_jax_intro.ipynb` y `03_gpu_benchmarks.ipynb`: CPU queda como demostración/depuración, no como evidencia evaluable; las mediciones JAX esperan el resultado con `.block_until_ready()` y las de RAPIDS sincronizan el stream CUDA.
- Alineados checklist y rúbrica: EDA con cuDF, entrenamiento con cuML y benchmark CPU/GPU son las tres evidencias obligatorias; JAX queda solo como ampliación o complemento.
- Actualizados los enlaces de entrada para dirigir al preflight, el enunciado y la evaluación canónica.

### Siguiente paso recomendado

Continuar la revisión transversal por UD4, sin ampliar prácticas ya utilizables salvo que la experiencia de aula lo justifique.

## Continuación — 2026-08-01 (ruta canónica de UD4)

### Hecho

- [x] Corregidos los enlaces locales activos de los laboratorios, capítulos de fundamentos y README de ejemplos que todavía apuntaban a nombres anteriores de la teoría UD4.
- [x] Definida una ruta corta teoría → laboratorios → evaluación; el entorno Pixi `ud4` es la vía local principal para PyTorch cuando corresponde.
- [x] Las recetas Conda/pip y los scripts especializados de Keras, JAX, TensorFlow, ONNX o MLX quedan etiquetados como contexto docente, no como rutas paralelas por defecto.

### Pendiente real

- No quedan bloqueos de navegación o elección de ruta en la entrada canónica de UD4. Las variantes especializadas sólo se validarán si se necesitan durante el curso.

### Siguiente paso recomendado

Continuar la revisión transversal por UD8, sin ampliar prácticas que ya son utilizables salvo que la experiencia de aula lo justifique.

## Continuación — 2026-08-01 (ruta canónica de UD8)

### Hecho

- [x] Corregida la entrada activa de UD8: teoría, evaluación y recursos ya no aparecen como vacíos o pendientes.
- [x] Definida una única ruta para el alumnado: teoría por bloques → notebooks base → evidencias evaluables → checklist y rúbrica.
- [x] Alineada la evaluación con las ubicaciones reales: segmentación en `02-ejemplos/` y tracking/XAI en `03-practicas/`.
- [x] Sustituida la referencia inexistente a `79_maskrcnn_instances.ipynb` por el notebook canónico `79_maskrcnn_pytorch.ipynb`.
- [x] Corregidos dos enlaces heredados de la guía activa de visión que todavía apuntaban a la antigua carpeta `modelado-notebooks/vision/`.
- Las soluciones, paquetes ZIP y materiales heredados quedan identificados como apoyo docente o ampliación, no como rutas paralelas por defecto.

### Pendiente real

- No quedan bloqueos de navegación o elección de material en la entrada canónica de UD8. Los notebooks se profundizarán solo si el uso durante el curso revela una necesidad concreta.

### Siguiente paso recomendado

Continuar la revisión transversal de rutas canónicas por UD2, UD5, UD6 y UD10, y después revisar los enlaces comunes de entrega y uso de IA.

## Continuación — 2026-08-01 (rutas canónicas de UD2, UD5, UD6 y UD10)

### Hecho

- [x] UD2 dirige desde su guía de unidad a `EDA_Visual_Practicas.ipynb`, con entrega, evaluación y dependencias reales identificadas; la evaluación ya no figura como pendiente.
- [x] UD5 adopta la comparativa de herramientas cloud como tarea canónica; la práctica AWS heredada queda como alternativa opcional condicionada a indicación y acceso.
- [x] UD6 adopta como entrega un proyecto integrado por el alumnado: el notebook `100` aporta la base RAG/trazabilidad y el `103`, que sirve Iris de forma independiente, aporta un patrón FastAPI que debe adaptarse; el notebook `99` queda como introducción.
- [x] UD10 dirige al proyecto final y al Torneo de Modelos; `01-teoria/requirements.txt` queda identificado como fuente real del entorno y guía/notebook usan rutas portátiles hacia los datasets existentes en `05-recursos/`, sin duplicarlos.
- [x] UD2 identifica rúbrica y checklist como base revisable, no como evaluación definitiva independiente de la programación del grupo.
- [x] Los enunciados o instrucciones evaluables canónicos de las cuatro unidades enlazan `docs/normas-entregas-y-uso-de-ia.md`.

### Pendiente real

- Solo permanecen validaciones externas o no bloqueantes: GIFT en Moodle, comprobaciones Windows/macOS cuando haya equipos disponibles y mejoras que revele el uso real en aula.

### Siguiente paso recomendado

No ampliar más estas unidades antes del curso. Revisar o reforzar una práctica concreta únicamente cuando la experiencia del grupo aporte evidencia de una necesidad docente.

## Continuación — 2026-08-01 (cierre transversal de normas y portada)

### Hecho

- [x] Actualizada la portada raíz al estado real del curso: operativamente terminado / semicerrado, evaluación normalizada, MCP integrado y Pixi como gestor operativo.
- [x] Enlazadas las normas comunes desde las rutas evaluables canónicas que faltaban: actividad de UD1, laboratorios de UD4, proyecto de UD7, ruta de entrega de UD8, proyecto GPU de UD9 y proyecto integrado de UD12.
- [x] Confirmada la cobertura completa de las unidades con evaluación ordinaria activa: UD1–UD10 y UD12.
- [x] UD11 queda excluida deliberadamente: es un anexo sin prácticas obligatorias y la única actividad evaluable opcional permanece en `90-archivo/`; no se reactiva material archivado.

### Pendiente real

- No queda ningún enlace transversal de normas pendiente en una ruta evaluable canónica activa. Los nuevos enunciados deberán incorporar el mismo recordatorio breve cuando se creen.

### Siguiente paso recomendado

Continuar la revisión transversal solo sobre carencias que afecten al uso real del curso; profundizar tareas concretas durante el curso si la experiencia del grupo lo justifica.

## Continuación — 2026-08-01 (saneamiento previo al traslado)

### Hecho

- Sustituidas las rutas absolutas heredadas de UD5 que apuntaban al antiguo árbol local del módulo por enlaces relativos portables.
- Revisadas las guías activas de RAG sencillo, RAG con Ollama, PageIndex, recuperación avanzada, guion de clase y chuleta de modelos Ollama.
- No se alteraron rutas legítimas de sistemas externos ni logs, outputs o material archivado.
- No quedan referencias al path local actual del repositorio en la documentación activa de UD5.

### Siguiente paso recomendado

Tras ejecutar las comprobaciones globales, mover el repositorio a `/datos/RafaelAlberti/RafaelAlberti26_27/Modulos/` y regenerar los entornos Pixi allí.

## Continuación — 2026-08-01 (traslado al destino final)

### Hecho

- Trasladado el módulo a `/datos/RafaelAlberti/RafaelAlberti26_27/Modulos/PIA`.
- Verificado que el repositorio Git reconoce correctamente la nueva raíz.
- Confirmado que los 12 enlaces simbólicos de `docs/` son relativos y resuelven correctamente.
- Confirmado que no quedan referencias al nombre de la ruta antigua.
- `pixi lock --check` y el comprobador público de navegación pasan tras el traslado.

### Pendiente externo del entorno

- [x] Ejecutados `pixi install` y `mkdocs build --strict` en la nueva ubicación; ambos finalizaron correctamente el 2026-08-01.

### Siguiente paso recomendado

Trabajar ya desde la ruta final y atender únicamente incidencias que aparezcan durante el curso.

## Cierre de traslado — 2026-08-01

- [x] El módulo está en `/datos/RafaelAlberti/RafaelAlberti26_27/Modulos/PIA`.
- [x] `pixi install` y `mkdocs build --strict` ejecutados correctamente desde la ruta final.
- [x] La ruta antigua ya no existe.

### Siguiente paso

Trabajar desde la nueva ubicación y registrar únicamente incidencias o mejoras que surjan durante el curso.

## Cierre de sesión — 2026-08-04

### Hecho

- Confirmada la validación funcional de Streamlit en Linux: el entorno Pixi instaló correctamente, la aplicación arrancó y realizó predicciones.
- Confirmado que el aviso sobre `streamlit skills` es informativo y no requiere instalar dependencias adicionales para el curso.
- Reclasificadas las comprobaciones con modelo docente real y en Windows/macOS como tareas opcionales para cuando comience el curso y haya equipos disponibles.

### Pendientes

- Ningún pendiente técnico bloqueante para Streamlit ni para el uso actual del módulo.
- Durante el curso: comprobar Windows/macOS si aparecen incidencias o equipos disponibles.

### Siguiente paso

Continuar mañana desde esta ruta y atender incidencias reales del curso.

## Revisión — 2026-08-10 (bases de datos de grafos)

### Resultado

- No hay ninguna base de datos de grafos integrada en un flujo obligatorio ni en los entornos actuales del curso.
- La guía de datasets de UD3 menciona `Neo4j` únicamente como ampliación; `cuGraph` en UD2 es análisis de grafos en GPU, no almacenamiento en una base de datos de grafos; `LangGraph` en UD6 modela orquestación con estado, no persistencia de datasets.
- Se mantiene como posible apéndice o variante opcional para representar el dataset de películas como grafo (películas, actores, directores, géneros y relaciones), sin alterar el CSV canónico ni introducirlo en el itinerario principal.

### Pendiente opcional

- [x] Preparar un apéndice práctico de Neo4j/Cypher para UD3; completado el 2026-08-11. La puesta en aula y la variante Python quedan como ampliaciones posteriores.

## Preparación — 2026-08-11 (apéndice de dataset como grafo)

### Hecho

- Preparado el diseño inicial con objetivo, alcance, modelo, criterios de aceptación y plan de trabajo.
- Fijada la decisión de tratar el grafo como una representación derivada del dataset tabular ya integrado, no como sustituto del CSV/Parquet canónico.
- Delimitado el primer alcance a Neo4j/Cypher, fixture local, consultas de relaciones y exportación de características para ML.
- Adoptada una secuencia didáctica de demostración breve del profesor seguida de una mini-tarea práctica en clase, sin convertirla en otro proyecto de UD3.
- Documentado el guion operativo para el aula: preparación previa, comprobación del contenedor, plan alternativo sin Docker y evidencias formativas de la mini-tarea.

### Resultado — 2026-08-11

- Convertido el plan en el apéndice visible y opcional `03-machine-learning/01-teoria/apendice-dataset-grafos.md`.
- Documentado un fixture local reproducible de películas, con nodos `Movie`, `Genre`, `Director` y `Actor`.
- Añadida una ruta de ejecución con Neo4j Community en Docker, sin modificar `pixi.toml` ni los entornos comunes.
- Incluida una carga idempotente con restricciones y `MERGE`, cuatro consultas Cypher y una consulta de características exportable a CSV para continuar con ML.
- Enlazado desde el índice de teoría y desde la guía de películas, siempre marcado como ampliación opcional.

### Validación técnica — 2026-08-11

- Comprobada estáticamente la secuencia documentada: el fixture tiene 8 filas y 4 películas; la agregación produce 4 filas de características y las consultas esperadas devuelven 2 películas de `Science Fiction` y 3 directores.
- Verificada la presencia de las restricciones, la carga con `LOAD CSV`, los `MERGE` y las columnas `genre_count`, `actor_count` y `director_count` en el apéndice.
- Validación funcional completada por el usuario: contenedor `neo4j:5.26-community` activo, restricciones creadas, fixture cargado, recarga idempotente confirmada (`0 changes`, 4 películas), consultas de género/director/colaboraciones/conexiones correctas y exportación de características ejecutada.
- Durante la prueba se identificó una diferencia de interfaz: la vista Workspace no mostraba el editor; se resolvió entrando en **Go to old browser**. No se modificaron `pixi.toml` ni los entornos comunes.

### Pendientes posteriores

- Revisar el apéndice durante la preparación de la clase y decidir si se mantiene como lectura/actividad no evaluable.
- Preparar la demostración y comprobar que la mini-tarea cabe en una sesión de clase.
- Conservar una copia local del fixture y de los bloques Cypher para el aula.
- La interfaz reciente de Neo4j puede abrir Workspace sin editor multilínea; la guía debe indicar **Go to old browser** para usar el editor Cypher clásico.
- Durante la prueba, Neo4j mostró un error al ejecutar una línea `FOR ...` aislada; se aclaró en la guía que cada restricción debe pegarse y ejecutarse como sentencia completa `CREATE CONSTRAINT ... FOR ...`.
- La exportación CSV requiere ejecutar la consulta de características, cambiar a vista `Table` y usar el icono de descarga situado arriba a la derecha del marco de resultados; se aclaró en la guía.
- Confirmada por el usuario la descarga del CSV de características; queda validado el puente Neo4j → tabla reutilizable para ML.
- Documentada una variante posterior para consultar Neo4j desde Python con el driver oficial `neo4j`; se recomienda una feature/entorno `ud3-graph` en lugar de cargarlo en `base` para todo el alumnado.

### Fuera de alcance por ahora

- No añadir Neo4j al entorno Pixi común.
- No rehacer P2/P3, introducir GNN/GraphRAG ni convertir el grafo en requisito del curso.

## Cierre — 2026-08-12 (variante Python del apéndice de grafos)

### Hecho

- Documentada la instalación opcional del driver oficial `neo4j` para consultar Neo4j desde Python.
- Documentada la alternativa recomendada `ud3-graph`, separada del entorno común, con ejemplo de conexión, `verify_connectivity()`, ejecución de Cypher y conversión a pandas.
- Confirmado que añadir el driver no instala el servidor: Neo4j continúa ejecutándose aparte mediante Docker.

### Pendientes reales

- No modificar `pixi.toml` hasta decidir que la variante Python se impartirá realmente.
- Antes de clase, conservar el fixture y los bloques Cypher; preparar la demostración y ajustar la mini-tarea a una sesión.
- Mantener como opcional la validación multiplataforma y cualquier ampliación posterior.

## Continuación — 2026-08-18 (consolidación del apéndice de grafos)

### Hecho

- Versionado el apéndice `03-machine-learning/01-teoria/apendice-dataset-grafos.md`, que hasta entonces estaba sin trackear (`??`) y no se habría distribuido con el repositorio.
- Incluidos en el mismo commit los dos enlaces que lo referencian: `03-machine-learning/01-teoria/README.md` (fila 12 del índice) y `03-machine-learning/01-teoria/08-guia-dataset-peliculas-que-hacer.md` (sección Herramientas).
- Commit: `ce0acdd` (`docs(ud3): add optional Neo4j/Cypher graph appendix`).

### Pendiente real

- Preparación de aula (demo y mini-tarea en una sesión, conservar fixture/Cypher), pendiente de la fecha de impartición.
- El `environment.yml` raíz sigue sin trackear por ser de otro bloque (auditoría de entorno); no se ha incluido en este commit.

## Continuación — 2026-08-18 (kit de aula del apéndice de grafos)

### Hecho

- Creado el kit de aula `03-machine-learning/03-practicas/actividades/grafo-peliculas/`:
  - `README.md`: inventario del kit y checklist de preparación docente;
  - `mini-tarea-alumnado.md`: ficha del alumnado de ~50 min (tareas 1-4 ejecutables y tarea 5 de reflexión) con valores de autocomprobación;
  - `fixture/movies_graph.csv`: copia local del fixture (8 filas, 4 películas);
  - `cypher/00-restricciones.cypher`, `01-carga.cypher`, `02-consultas-ejemplo.cypher`, `03-caracteristicas.cypher` (públicos);
  - `demo-profesor.md` y `cypher/04-mini-tarea-solucion.cypher` quedan como **material docente local no versionado** (reglas `*profe*` y `*-sol*` del `.gitignore`), coherente con la política del repo; no se enlazan desde material público.
- Añadida excepción en `.gitignore` para versionar `fixture/movies_graph.csv` (mismo patrón que `boston-housing/data/housing.csv`).
- Enlazada la mini-tarea desde la secuencia didáctica del apéndice `03-machine-learning/01-teoria/apendice-dataset-grafos.md`; el guion docente y las soluciones se referencian solo de forma textual.
- Commits: `9fd99be` (`docs(ud3): add classroom kit for Neo4j graph appendix`) y `03cb640` (`fix(ud3): keep teacher-only graph kit material local`).
- Verificados `mkdocs build --strict` y el comprobador público de navegación (12 unidades, 60 secciones, cero enlaces rotos).

### Pendiente real

- Preparación de la clase propiamente dicha cuando haya fecha de impartición (arrancar contenedor, cargar fixture, repasar resultados esperados).
- La variante Python (`ud3-graph`) sigue sin decidirse para el curso; no se toca `pixi.toml` hasta esa decisión.

## Continuación — 2026-08-18 (ruta programática de grafos y cierre del punto UD4)

### Hecho

- Cerrado el punto "decidir el destino de `used-cars-dl-tabular`, `boston-housing` y `blackfriday`": ya estaba resuelto en `04-deep-learning/00-decisiones-reorganizacion.md` y `00-pendientes-revision.md`. Las tres se mantienen en UD4 (práctica documental, práctica documental, recurso opcional) y no pasan a evaluables reproducibles salvo necesidad real durante el curso.
- Implementada la **ruta programática** de Neo4j, que es el objetivo del módulo (Programación de IA):
  - `pixi.toml`: añadida la feature `ud3-graph` con `neo4j-python-driver = ">=6,<7"` (en conda-forge el paquete se llama así; en PyPI `neo4j`) y el entorno `ud3-graph = ["base", "ud3", "ud3-graph"]`.
  - `03-machine-learning/02-ejemplos/grafo-peliculas-python/`: ejemplo `grafo_a_ml.py` + `README.md` que consulta Neo4j, convierte a pandas y alimenta un `KMeans` de scikit-learn con las características del grafo.
  - Apéndice: la sección 5 pasa de "variante posterior" a "ruta programática" recomendada, con el paquete conda-forge correcto y el ejemplo.
  - Mini-tarea: añadida ampliación programática opcional; kit README actualizado.
- Validación funcional: contenedor `neo4j:5.26-community` arrancado, restricciones y fixture cargados (4 películas), `grafo_a_ml.py` ejecutado de extremo a extremo con características coincidentes y clústeres reproducibles (`random_state=42`). Fallo controlado sin `NEO4J_PASSWORD` comprobado (exit 2). Contenedor detenido después de la prueba.
- `pixi.lock` regenerado para las cuatro plataformas con la nueva feature.
- Gotcha documentado en apéndice y kit: al montar una carpeta del host como `/var/lib/neo4j/import`, la imagen Neo4j cambia su propietario al UID 7474 y bloquea el acceso del usuario; restaurar con `sudo chown -R $(id -u):$(id -g)` al terminar o montar una copia desechable. Ocurrió en esta validación y se resolvió con un contenedor root.

### Pendiente real

- El día de la clase de grafos: arrancar el contenedor, cargar el fixture y repasar `demo-profesor.md`.
- Validar la reconstrucción de `ud3-graph` en Windows/macOS cuando haya equipos (no bloqueante).

## Cierre de sesión — 2026-08-22 (repositorios, publicación y sincronización)

### Hecho

- [x] Confirmado `graphify` instalado y ejecutado en este proyecto: versión `0.9.46`, corpus de 564 archivos, 2.655 nodos, 3.508 aristas y 332 comunidades.
- [x] Creado el repositorio privado docente `IES-Rafael-Alberti/programacion-inteligencia-artificial-docente`.
- [x] Subida la rama docente local `teacher` al repositorio privado como `main`.
- [x] Incorporados al repositorio privado la planificación, el material `99-profesor`, el archivo histórico, Graphify, `environment.yml`, las notas de continuidad y la estrategia de trabajo.
- [x] Excluidos del repositorio privado los secretos de `99-sensible`, entornos instalados, `site`, configuración local del agente y el notebook docente de 225 MB rechazado por el límite de GitHub; este último permanece local.
- [x] Verificado que el repositorio público del alumnado sigue siendo `origin/main` y que GitHub Pages conserva el workflow configurado.
- [x] Corregidos los enlaces de recursos de UD3 y UD10 y publicado el arreglo en `origin/main`.
- [x] Workflow de GitHub Pages completado correctamente en el commit `27ae2799`; navegación validada: 12 unidades, 60 secciones, 55 destinos y 5 secciones explícitamente sin material.
- [x] Documentada en `ESTRATEGIA_REPOSITORIOS.md` la estrategia de dos remotos, publicación selectiva, trabajo con dos ordenadores, Unison y disco duro.
- [x] Configurada la rama local `main` para seguir `origin/main`; `teacher` sigue `teacher/main`.

### Pendientes reales

- Ningún pendiente técnico bloqueante de esta sesión.
- Antes de cambiar de ordenador, ejecutar Unison con editores, Jupyter, Pixi y Git cerrados, revisar las propuestas y después actualizar GitHub en el equipo receptor.
- Mantener como tareas de curso las comprobaciones Windows/macOS y la preparación de aula del apéndice de grafos; no bloquean la reorganización.

### Siguiente paso recomendado

En la próxima sesión, comprobar el resultado de la copia Unison y continuar trabajando desde `teacher`. Pasar cambios a `origin/main` sólo mediante selección explícita de archivos públicos, validación MkDocs y comprobador de navegación.


## Revisión — 2026-09-30 (Graphify, Moodle y orden de Python)

### Comprobado

- [x] Revisados `graphify-out/graph.json`, la hoja de ruta, la checklist Moodle, el paquete inicial y los índices y contenidos de teoría UD1. No se ha accedido a Moodle ni se ha publicado ningún recurso en esta revisión.
- [x] El JSON actual conserva 2.655 nodos, 3.508 aristas, 332 comunidades y 62 hiperconexiones: cero extremos ausentes en aristas e hiperconexiones y cero rutas de origen inexistentes. La cifra histórica de 423 no describe este JSON. `built_at_commit` apunta a `fb91cdcd` (2026-08-18); la fecha reciente del archivo no garantiza una extracción reciente.
- [x] El grafo no contiene nodos de origen para `00-planificación/CHECKLIST_MOODLE_UD1_2026_2027.md` ni `Moodle/00-inicio-ud1/README.md`; estos documentos deben consultarse directamente. La CLI Graphify no está disponible en el entorno revisado; se inspeccionó el JSON sin instalar ni regenerar nada.
- [x] Localizado el plan de publicación en `00-planificación/CHECKLIST_MOODLE_UD1_2026_2027.md` y su inventario de 10 archivos en `Moodle/00-inicio-ud1/README.md`. El paquete es de arranque, no reúne toda la teoría ni todos los notebooks UD1.
- [x] La única importación Moodle explícitamente registrada en esa checklist es el diagnóstico técnico inicial, no evaluable. El resto de las casillas de publicación siguen sin confirmar: preparar PDFs o publicar en GitHub Pages no demuestra una subida a Moodle.
- [x] La dosificación documentada consiste en publicar el siguiente notebook tras completar el inicio y abrir evaluación sólo con enunciado, rúbrica y plazo. No se ha encontrado una justificación técnica para retener toda la documentación de consulta de Python.
- [x] Detectada una incoherencia real en `01-fundamentos-python/01-teoria/05-guia-numpy-jax.md`: es una guía heredada de NumPy/Pandas, no una explicación de JAX; menciona notebooks con nombres antiguos. El commit `6e48e0df` renombró la guía semanal y la introducción NumPy sin cambiar sus contenidos. El índice actual coloca rendimiento (`05`) antes de introducción NumPy (`06`) y usa esa misma guía como apoyo de JAX (`08`).

### Recomendación pendiente de confirmación

- [ ] Publicar ya la documentación de consulta de Python y los ejemplos guiados destinados al alumnado, manteniendo el ritmo de trabajo indicado en clase. No incluir soluciones, `99-profesor/`, GIFT con respuestas ni abrir futuras tareas evaluables automáticamente.
- [x] Corregida la guía heredada y alineada la secuencia: teoría `05-numpy-introduccion.md` + notebook `05_numpy_fundamentos.ipynb` → `06_numpy_rendimiento.ipynb` → broadcasting `07` → guía `08-guia-numpy-jax.md` y notebook JAX `08`. La guía explica la mejora posterior a NumPy, sin presentar Pandas como contenido del bloque.
- [x] Actualizados el índice activo de teoría y los títulos de los notebooks renumerados. No se encontraron referencias a estas cuatro rutas antiguas en el guion docente, checklist Moodle o inventario del paquete inicial: sus 10 archivos de arranque no incluyen los materiales renombrados, por lo que no necesitan regenerarse.
- [ ] Confirmar con el docente o mediante acceso autorizado qué archivos están realmente visibles en Moodle; después actualizar la checklist y registrar fecha y alcance de publicación. La validación de los GIFT base UD1/UD2 sigue pendiente, pero no se atribuye a mantenimiento sin verificarlo.

### Rutas y siguiente paso

- [x] Revisión independiente de los cambios aprobada para consolidación docente; publicación web aún requiere build estricto y comprobación de navegación.
- [x] Generados 12 PDFs de teoría y recursos de consulta de Python UD1 en `Moodle/01-ud1-documentacion-python/`, con índice de fuentes y destinos. Se preservan los Markdown originales; no se convierten notebooks, ejercicios, evaluación ni documentos ajenos a Python.
- [ ] Subir los 12 PDFs de consulta de Python a Moodle y verificar su visibilidad con una cuenta de alumnado; la generación local no equivale a publicación.
- [ ] Antes de publicar el notebook `08_introduccion_jax_comparativa.ipynb`, ajustar el benchmark: tipos numéricos equivalentes en NumPy/JAX y tamaño de arrays adecuado para equipos de aula. Es una incidencia preexistente y no bloquea publicar la documentación teórica de consulta.
- Rutas modificadas: `ESTADO_ACTUAL_Y_PENDIENTES.md`, `01-fundamentos-python/01-teoria/README.md`, teoría NumPy `06` → `05`, guía NumPy/JAX `05` → `08`, notebook fundamentos `06` → `05` y notebook rendimiento `05` → `06`. El grafo y los archivos Moodle de arranque se han conservado.
- Siguiente paso recomendado: revisar la corrección NumPy/JAX y confirmar la publicación de consulta completa; después preparar el inventario ampliado Moodle y comprobarlo con una cuenta de alumnado. La subida real sigue pendiente.
- Las menciones a mantenimiento en cierres históricos describen su fecha de registro, no un bloqueo vigente. Para el estado actual prevalece esta revisión y los pendientes de cabecera.

- [x] Validaciones locales: notebooks renombrados parsean como JSON y conservan las celdas de código y sus salidas; enlaces locales de la guía y destinos del índice comprobados, sin referencias antiguas en documentos activos. `git diff --check` sin errores. Graphify no se actualiza porque su CLI no está disponible; sus rutas NumPy renombradas quedan pendientes de refresco.
> **Relevo del capstone (23/12):** el enunciado, el kit corregido, sus pruebas y referencias, la propuesta de evaluación y `03-machine-learning/99-profesor/RELEVO-CAPSTONE-PELICULAS.md` se consolidaron en `e74c5da5`, subido y verificado en `teacher/main` del remoto docente. El ZIP actualizado viaja por Unison, no por Git; su copia y su hash deben verificarse. No consta sincronización del disco. Permanecen cambios previos ajenos al capstone sin consolidar.

**Snapshot inicial (histórico):** 2026-12-02 — es la fecha del primer volcado, no de la última actualización. Este fichero es la hoja de ruta viva y se actualiza por turnos; prevalece el contenido más reciente.
**Veredicto general:** **OPERATIVAMENTE TERMINADO / SEMICERRADO**

> **Cierre de evaluación parcial del capstone (23/12; actualizado 25/12, noche):** §§ 2.1–2.3 aprobados e incorporados al enunciado en borrador. Autoetiqueta resuelta por descriptores; operativa de preguntas individuales, acreditación individual por CE, política de entrega, retrasos y no entrega y ponderación de CE (todos iguales, media aritmética) también decididas (24/12); el cuestionario de IA (cuarta pregunta de ensayo sin peso propio; régimen «libre con bitácora»), el tratamiento del resto de incumplimientos en cuatro familias y las fechas, visibilidad y sorteo de parejas quedaron decididos el 25/12; siguiente punto: revisión por un compañero y pasada de publicación (retirar cabeceras de borrador, visibilidad del repositorio plantilla y aviso de rama) antes de la autorización de publicación; los demás puntos se aplazan sin reabrir lo acordado. Verificados en `manwe` la rama `teacher` en `3f7b86ff` y el ZIP vigente (238 990 482 bytes, SHA-256 `2d242c71…11a4d2`). Actualizadas las vistas de la bóveda; no se ha abierto el test ni publicado el proyecto.

## Capstone Películas — relevo para 22/12/2026

- **Preparación cerrada y tarea publicada en Moodle (28/12, confirmación del profesor):** enunciado y plantilla vigentes publicados en GitHub (`faa1a00`); lista `PAREJAS-MOODLE.md` y script preparados fuera de Git, con el sorteo reproducido y cotejado con las 10 parejas aprobadas. El profesor confirma la publicación en Moodle. Configuración acordada: material consultable al publicar, entregas desde el **11/01/2027**, cierre el **27/01/2027 a las 23:59**. No se han cotejado el enlace, los adjuntos ni los ajustes en Moodle. Pendientes: comprobar la actividad y su ítem en el calificador (UD3–Tareas, peso 40 dentro del bloque) y presentar el proyecto el 11/01.

- **Cambio de apertura confirmado por el profesor (28/12):** Moodle mostrará la tarea y sus materiales desde la publicación, pero no admitirá entregas hasta el **lunes 11/01/2027**, día de presentación. No hay trabajo obligatorio en vacaciones. Cierre intacto: **27/01/2027 a las 23:59**. Este acuerdo sustituye «entrega abierta desde la publicación». Enunciado actualizado en la plantilla interna, remoto verificado en `faa1a00`. El profesor configura la tarea en Moodle; en este turno no se ha tocado el curso.

- **Publicado en GitHub y saneado (28/12):** adoptado por indicación docente el enunciado reescrito de `capstoneReescrito/` (sustituido el marcador de cuenta GitHub por `tulkas72`, cuenta docente comprobada). El repositorio plantilla interno `IES-Rafael-Alberti/plantilla-capstone-peliculas`, `fcab6a5`, contiene las 11 rutas del ZIP mínimo más guías, preparador y pruebas; se comprobó el remoto y los enlaces a archivos. El documento de evaluación recoge el commit anterior al test introducido por el texto reescrito. Sin abrir `test.csv`; las 11 pruebas del generador histórico de Lab1 pasan tras exigir destinos explícitos para no regenerar la carpeta retirada. En el repositorio del alumnado (`origin/main`, `ecae698e`) queda un acceso a la plantilla y se han retirado los materiales y las referencias activas del capstone anterior. El directorio docente activo conserva solo ese acceso y `plantilla-capstone/`; los ZIP, cuadernos y documentos anteriores y el resumen duplicado de entrega se conservan fuera de Git en `~/.local/state/pia/archivo-capstone-peliculas-2026-12-28/`. La nota del 28/12 inmediatamente posterior es el estado previo a esta autorización. **Pendiente:** crear la tarea y anunciar parejas en Moodle; no se ha tocado Moodle.

- **Plantilla cotejada con el mínimo del profesor (28/12):** `03-machine-learning/03-practicas/capstoneReescrito/plantilla-peliculas.zip` fija el contenido mínimo, no es un adjunto para Moodle. La copia de trabajo cubre sus 11 rutas; se añadieron `requirements.txt` orientativo y `docs/individual/plantilla.md` y se corrigió el README para funcionar en un repositorio independiente. Se mantienen los recursos operativos que el ZIP no trae pero enlaza o invoca: guías y protocolo, utilidad de partición y pruebas. Enunciado oficial sin sustituir: el profesor decide y hace el eventual cambio. No se modificaron acuerdos de evaluación ni se abrió el test. Siguiente paso: confirmar el enunciado antes de sincronizar la plantilla interna y publicar en Moodle. Sigue pendiente separar el material histórico del directorio padre; no se ha borrado ni incorporado al repositorio plantilla.

- **Confirmación del profesor:** no asistió alumnado a la sesión reciente; la preparación y las pruebas docentes no constituyen una actividad impartida ni acreditan presentación o publicación al grupo.
- **Acordado con el profesor, 21/12:** una sola tarea integradora previa a redes neuronales, dividida en etapas CRISP-DM documentadas en uno o varios Markdown: comprensión del negocio, comprensión de datos, preparación (incluido EDA), modelado y evaluación iterativa. No se exige despliegue. Reservar test antes de las decisiones exploratorias que puedan influir en el modelo; transformaciones aprendidas solo con entrenamiento.
- **Orden de trabajo acordado (21/12):** primero definir y revisar el recorrido; después preparar la plantilla autónoma; una vez completo, plantear la creación del repositorio en GitHub y su configuración como plantilla. Aún no se ha creado ni publicado. La modalidad y parte de la evaluación se acordaron después, el 22/12; siguen pendientes visibilidad, organización y permisos del repositorio plantilla y los detalles de evaluación indicados abajo.
- **Objetivo principal acordado:** predecir la valoración individual de un usuario para una película, como puente hacia recomendadores y redes neuronales. Con MovieLens se evaluaría la predicción sobre interacciones con valoración observada, no si el usuario verá la película ni cómo ordenaría todo el catálogo. Como posible extensión, o eventual segunda parte, abordar la valoración que pueda alcanzar una película como regresión clásica; quedan por definir el objetivo concreto y su dimensión temporal.
- **Recorrido, paso 1 acordado con el profesor (21/12):** una plataforma estima la valoración de un usuario para una película con la información disponible antes de esa valoración; se contrasta con valoraciones conocidas, sin afirmar capacidad de ranking ni de predecir visionados.
- **Recorrido, paso 2 acordado (21/12):** comprender filas, información disponible, valoraciones e historiales; una valoración ausente no implica rechazo. Reservar por fecha validación y test antes de realizar el EDA en entrenamiento.
- **Recorrido, paso 3 acordado (21/12):** separación temporal antes del EDA, información disponible al predecir, transformaciones y estadísticas ajustadas solo con entrenamiento, y tratamiento de usuarios o películas sin historial. Validación para comparar y elegir modelos; test reservado hasta el final.
- **Cortes temporales comunes acordados (21/12):** entrenamiento antes del 01/01/2022 00:00 UTC; validación desde ese instante hasta antes del 01/01/2023 00:00 UTC; test desde ese último instante. El ensayo contabilizó respectivamente 30 293 045, 913 105 y 794 054 valoraciones.
- **Perfiles acordados (21/12):** el recorrido principal mantiene congeladas durante validación y test las estadísticas de usuarios y películas calculadas en entrenamiento. La actualización progresiva puede proponerse como ampliación opcional y escenario separado, con la advertencia de usar solo información estrictamente anterior a cada predicción, sin usar test para volver a seleccionar o ajustar el modelo principal. (La lectura de «ampliación opcional y escenario separado» quedó sustituida el 22/12 por la decisión de perfiles congelados obligatorios y recorrido progresivo adicional: ver la entrada siguiente.)
- **Perfiles: congelado obligatorio y progresivo adicional, decisión final del profesor (22/12), que sustituye la indicación intermedia de elegir un solo camino:** los perfiles congelados —calculados con entrenamiento y sin actualizaciones con validación ni test— son la base común obligatoria; el recorrido de perfiles progresivos (información estrictamente anterior a cada predicción, p. ej. hasta el día anterior) es adicional y voluntario, solo después de completar el congelado, y debe documentarse explícitamente. Se explica su complejidad (orden de disponibilidad y actualizaciones, evitar usar información futura o la propia valoración, evaluación coherente) y se mantiene la aclaración de que los agregados calculados con todo el conjunto de entrenamiento no equivalen a una simulación histórica fila a fila y no deben presentarse como si cada fila usara solo su pasado. Se mantiene sin cambios la detección de autoetiqueta exigida. No se anuncian puntos extra por el recorrido progresivo: las ampliaciones puntuadas siguen siendo clasificación y clustering, el reparto 8 + 1 + 1 no cambia, el progresivo no altera los criterios existentes del trabajo obligatorio y no puede usarse el test para volver a seleccionar o ajustar el modelo principal; la evaluación concreta del recorrido adicional queda sin reglas nuevas ante la ambigüedad, pendiente de decisión docente. **Consideración docente, no decisión ni promesa:** un posible reconocimiento discrecional a quien realice ambos permanece como mera intención del profesor, sin puntos establecidos y sin recogerse en el enunciado ni en el protocolo. Incorporado al borrador del enunciado y a `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/docs/protocolo.md`; sin commit ni push, sin publicación.
- **Andamiaje de plantilla acordado (21/12):** incluir estructura, instrucciones y carga/partición verificable; el alumnado construirá las referencias y el modelo. Preparación en curso dentro del módulo; aún no existe repositorio plantilla en GitHub ni se ha publicado al alumnado.
- **Distribución de datos acordada (21/12):** el alumnado recibirá MovieLens completo desde el principio para aplicar conscientemente la prevención de fuga. La plantilla apartará el test del flujo habitual, pero no impedirá abrirlo desde el ZIP original: su reserva es metodológica, no una protección de acceso.
- [x] **Recordatorio de fuga de datos incorporado al borrador:** ayuda conceptual y ejemplos en `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/docs/protocolo.md`, separados de los criterios obligatorios y sin resolver el ejercicio. Código y documentación integrados en la plantilla del repositorio docente (`d60219b6`); sin publicación al alumnado.
- **Reparto confirmado por el profesor (22/12):** hasta 8 puntos por el recorrido obligatorio de regresión, hasta 1 por la ampliación opcional de clasificación de valoraciones observadas y hasta 1 por clustering de películas con información de entrenamiento. Quien no realice ampliaciones opta como máximo a 8. Deben ser de alcance contenido y reutilizar la preparación de datos. Los descriptores de la rúbrica quedaron aprobados ese mismo día (ver entrada de confirmación más abajo); siguen pendientes la fórmula exacta de nota y la concreción de entregables. La estimación de dedicación es provisional y no está validada en aula. No están publicadas.
- **Ampliación de clasificación, umbral acordado (22/12):** valoraciones observadas de 4 estrellas o más son «altas», inferiores «no altas»; ausencia no implica clase negativa. Propuesta breve en `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/docs/ampliacion-clasificacion.md`: etiqueta y reparto, comparación con referencia en validación, prevención de fuga y métrica justificada. Cinco descriptores de calificación aprobados y registrados en el borrador del enunciado; no publicada.
- **Ampliación de clustering, alcance acordado (22/12):** agrupar películas con características construidas solo con entrenamiento; explicar variables y preparación, aplicar un método y mostrar tamaños y características. El profesor exige interpretar qué representa cada grupo y sus diferencias con apoyo en datos, sin asumir que sean géneros. Borrador `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/docs/ampliacion-clustering.md`; la rúbrica de sus cinco niveles quedó aprobada el 22/12 (ver entrada de rúbrica aprobada más abajo); no publicado.
- [x] **Partición de la plantilla verificada en Linux (22/12):** la [plantilla autónoma en borrador](03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/README.md) incluye documentación, partición en streaming y pruebas sintéticas; referencias y modelo quedan para el alumnado. Tras corregir los riesgos detectados en revisión, 13 pruebas sintéticas pasan y una segunda revisión no encontró hallazgos. Con MovieLens 32M real y ruta con espacios: 48,71 s, 11 988 KiB de memoria residente máxima y 806 MiB para los CSV; recuentos técnicos correctos y salidas idénticas al ensayo previo. Sin calcular métricas de test ni ensayar en Windows. El test está separado metodológicamente, no protegido del acceso al ZIP original.
- **Pendiente de la plantilla:** revisión docente del paquete y concreción de evidencias archivables, fechas y visibilidad. Modalidad y entrega individual del enlace en Moodle acordadas; reparto 8 + 1 + 1, máximos de regresión 2 + 3 + 3 y porcentajes de los niveles también acordados. Aprobados los descriptores de los cinco criterios (22/12), incluidos los tres niveles inferiores de los dos primeros; siguen pendientes el tratamiento de otros incumplimientos, las ponderaciones de CE y otros detalles. Aún no se ha creado ni publicado el repositorio plantilla.
- **Recorrido, paso 4 acordado (21/12):** comparar en las mismas valoraciones de validación la media global y la media por película calculadas con entrenamiento; usar la media global para películas nuevas. Explicar cálculo y respaldo. Las preguntas sobre una película con una sola valoración y el suavizado son pistas opcionales, no un método obligatorio.
- **Recorrido, paso 5 acordado (21/12):** construir al menos un modelo que incorpore información del usuario; explicar datos y tratamiento de usuarios sin historial, ajustar solo con entrenamiento y comparar con las referencias en las mismas valoraciones de validación. Justificar si mejora y en qué casos. El sesgo habitual del usuario es una pista opcional, no un algoritmo obligatorio.
- **Recorrido, paso 6 acordado (21/12):** comparar referencias y modelo con la misma métrica y las mismas valoraciones de validación; comunicar error y recuento global y por usuarios con y sin historial, explicar si mejora y para quién, y justificar elección sin consultar test. Se sugiere RMSE sin imponerla: explicar qué error mide la métrica utilizada, cómo se interpreta y por qué es adecuada; se puede estudiar otra y justificar si es más o menos adecuada, sin comparar directamente valores de métricas distintas. Reflexionar sobre si una mejora global oculta falta de ayuda a usuarios nuevos es pista opcional.
- **Recorrido, paso 7 acordado (21/12):** fijar el modelo elegido con validación y evaluarlo una sola vez en el test reservado; comunicar error global y por usuarios con y sin historial con recuentos, compararlo con validación, explicar diferencias posibles y límites. No reajustar ni elegir usando test. Los cambios posibles entre períodos son pista opcional.
- **Recorrido, paso 8 acordado (21/12):** resumir el modelo elegido y por qué con apoyo en resultados, identificar al menos una limitación de datos y otra de evaluación, y proponer una mejora o pregunta futura sin darla por comprobada. La transición a recomendaciones ordenadas es pista opcional.
- **Acuerdo transversal del recorrido (21/12):** cada etapa separará puntos a cumplir, explícitos y comprobables, de pistas opcionales para quien necesite orientación. Lo evaluable debe figurar en la tarea y su rúbrica; faltan concretar criterios, evidencias y pesos restantes; los máximos de regresión 2 + 3 + 3 están acordados.
- **Reparto de regresión acordado por el profesor (22/12):** problema, datos y preparación: hasta 2 puntos; referencias y modelo: hasta 3; evaluación y reflexión: hasta 3. Registrado en la rúbrica del borrador del proyecto; suma 8. Aprobados los descriptores de los cinco criterios (22/12), incluidos los tres niveles inferiores de los dos primeros criterios; siguen pendientes el tratamiento de otros incumplimientos y las ponderaciones de CE. Sin publicación. Actualizar las vistas de la bóveda cuando se confirme la sincronización.

- **Uso de test para ajustar o seleccionar modelo, acuerdo docente (22/12):** es un fallo grave y el resultado de test deja de ser una evaluación final fiable. Se valoran las demás evidencias; dentro del bloque de evaluación y reflexión de regresión (máximo 3), la penalización es de hasta 0,5 puntos si se detecta y explica el error, o de hasta 1 punto si no se detecta o se presenta el resultado como válido. Son máximos, no descuentos automáticos; se consideran lo ocurrido y la explicación, sin doble descuento por el mismo fallo, puntuación negativa del bloque ni anulación automática del proyecto. Graduación incorporada al borrador `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/ProyectoIntegrador_AnalisisValoracionesPeliculas.md`; queda pendiente el tratamiento de otros incumplimientos. Actualizar `../00-dia-a-dia/POR-DONDE-VAMOS.md` y `TAREAS.md` cuando se confirme el intercambio de Syncthing; no se ha confirmado en este turno. No publicado.
- **Niveles acordados por el profesor (22/12):** Avanzado 100 %, Adecuado 75 %, En desarrollo 50 %, Muy incompleto 25 % y Sin evidencia evaluable 0 % del máximo del criterio, también en las ampliaciones. Ejemplo para 2 puntos: 2 / 1,5 / 1 / 0,5 / 0. En problema, datos y preparación, 2 puntos exigen documentar y comprobar los riesgos y justificar cómo se abordaron; 1,5 puntos corresponde a identificar los riesgos principales y realizar comprobaciones básicas aunque la justificación sea incompleta. En referencias y modelo, 3 puntos exigen además de implementar, justificar decisiones y explicar qué aporta el modelo frente a las referencias; 2,25 puntos corresponden a implementaciones y comparación comprobables aunque la justificación sea limitada. En evaluación y reflexión están aprobados los cinco niveles: 3 puntos por justificar métrica y elección, presentar resultados y desgloses, respetar test e interpretar diferencias y límites; 2,25 por comparación, elección, test reservado y desgloses con alguna justificación o interpretación limitada; 1,5 por resultados sin desgloses, justificaciones o reflexiones importantes; 0,75 por algún resultado o comentario comprobable sin evaluación suficiente; 0 sin resultados ni reflexión evaluables. Registrado en el borrador. Los tres niveles inferiores de los dos primeros criterios están aprobados (22/12): trabajo evaluable pero implementación, preparación o explicación parcial con aspectos importantes sin cubrir en 50 %, y solo fragmento o descripción comprobable insuficiente para valorar el proceso completo en 25 %; 0 % sin evidencia evaluable. Los descriptores concretos de la tabla ya recogen ese sentido y no han requerido cambios. Los cinco niveles de clasificación y agrupamiento están aprobados como se detalla más abajo. La graduación acordada por uso indebido de test se aplica sin bajar automáticamente de nivel y descontar otra vez por el mismo fallo; el tratamiento de otros incumplimientos queda pendiente. Actualizar las vistas de la bóveda cuando se confirme el intercambio entre dispositivos.
- **Checklist en el enunciado acordada (22/12):** las mini tareas por etapa de `plantilla-capstone/docs/recorrido.md` se han incorporado al borrador de enunciado, con pistas separadas. La checklist ayuda a organizarse; la calificación dependerá de las evidencias y de su calidad según la rúbrica, no simplemente del número de casillas marcadas. Descriptores de los cinco criterios aprobados (22/12); siguen pendientes la revisión completa de la evaluación, los detalles de evaluación restantes y la publicación del enunciado y su rúbrica.
- [x] **Enunciado y rúbrica en borrador (22/12):** `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/ProyectoIntegrador_AnalisisValoracionesPeliculas.md` integra las ocho etapas y checklist, entregables propuestos, relación orientativa de evidencias con RA2.c/d/e y rúbrica cualitativa con máximos 8 + 1 + 1. Revisado contra la programación local y el protocolo; 13 pruebas de la plantilla pasan en Linux. El README enlaza el borrador sin sustituir el enunciado. Descriptores de los cinco criterios aprobados (22/12); siguen pendientes los contenidos y la comprobación de los entregables —las rutas quedaron aprobadas el 22/12, incluido el reparto `notebooks/`/`src/`—, el tratamiento de otros incumplimientos, las ponderaciones de CE, la regla operativa completa de nota y las fechas; no publicado ni repositorio plantilla creado.
- [x] **Nombre exacto del archivo del enunciado (22/12):** el profesor precisó el nombre `ProyectoIntegrador_AnalisisValoracionesPeliculas.md`, en la misma carpeta `plantilla-capstone/`; el README queda para información técnica y enlaces, sin sustituir al enunciado. El archivo `Proyecto integrador - análisis de valoraciones de películas.md` se ha renombrado con `mv` preservando todo su contenido, y se han actualizado las referencias directas al nombre antiguo en el README de la plantilla, `HORIZONTE.md` y esta hoja de ruta; los enlaces relativos verifican. El nombre es exclusivamente ASCII, lo que evita el problema de codificación que estaba pendiente de comprobar en Windows. Sin commit ni push; el cambio queda pendiente de consolidación.
- **README con enlace al enunciado y al índice del análisis (22/12):** el profesor aprueba que el README incluya, además de las instrucciones técnicas, un enlace al enunciado y al índice `docs/analisis.md` del análisis del equipo. Registrado como requisito del README en la tabla de rutas del enunciado. En el README de la plantilla el índice no se enlaza todavía —`docs/analisis.md` no existe y es entrega del alumnado—: se describe como compromiso del equipo sin enlace activo, para no crear un enlace roto. No se crea el archivo.
- **Contenido de `docs/preparacion.md` aprobado (22/12):** problema (qué valoración se predice y sus límites), datos (qué contiene una fila, exploración solo con entrenamiento y calidad de los datos), preparación (cortes temporales y recuentos, variables construidas, tratamiento de usuarios y películas sin historial) y comprobaciones (disponibilidad temporal de la información y cómo se aborda la fuga, incluida la autoetiqueta); explicar qué, por qué y las comprobaciones con sus resultados y referencias al código, sin duplicar íntegramente los cuadernos. Se conserva la condición acordada de puntuación parcial cuando se identifica y explica la fuga de autoetiqueta sin resolverla correctamente: no se exige la resolución como requisito nuevo ni se valida un modelo con fuga. Registrado en el enunciado; no se crea el archivo (entrega del alumnado).
- **Contenido de `docs/modelado.md` aprobado (22/12):** las dos referencias —media global y media por película, con su alternativa para películas sin historial—, el modelo con información del usuario (variables, preparación y tratamiento de usuarios sin historial) y los resultados y comparaciones en validación, con referencia al código que los genera. La comparación conjunta, la elección del modelo y su justificación permanecen en `docs/evaluacion.md`. Registrado en el enunciado; no se crea el archivo (entrega del alumnado).
- **Contenido de `docs/evaluacion.md` aprobado (22/12):** validación y elección (métrica, comparación conjunta y justificación), test con su uso único respetado (resultado final, errores y recuentos globales y por usuarios con y sin historial, comparación con validación, grupos vacíos indicados sin métrica inventada) y reflexión (conclusiones, limitación de los datos y de la evaluación, mejora o pregunta futura sin darla por comprobada), con referencias al código y todas las condiciones previas (sin reelegir ni reajustar con test, desgloses exigidos). Registrado en el enunciado; no se crea el archivo (entrega del alumnado). Queda pendiente el contenido detallado de otros documentos, como `docs/analisis.md`.
- **Revisión docente por un compañero antes de publicar (22/12):** cuando la plantilla y el enunciado estén completos, el profesor los pasará a un compañero para revisión y prueba de las instrucciones antes de publicarlos. Es un paso de control docente aún pendiente de realizarse; no se impone al alumnado una revisión por compañeros ni figura como requisito del trabajo, y no consta que se haya hecho. Condición del proceso docente, no nueva exigencia del enunciado ni de la plantilla.
- **Entrega y modalidad acordadas (22/12):** de momento, los grupos del proyecto se formarán mediante sorteo aleatorio, habitualmente en parejas y, si hace falta, en grupos de tres. Cada integrante debe entregar personalmente en Moodle el enlace al repositorio compartido de su equipo; la entrega de un compañero no sustituye la propia y **sin entrega individual no hay nota**. No implica automáticamente cero, suspenso definitivo ni sanción por retraso: tratamiento y plazos pendientes. Cada integrante incluirá en el repositorio compartido un documento individual identificado con la explicación de su aportación personal al trabajo del equipo, sus conclusiones, lo que ha aprendido y las dificultades encontradas; puede añadir otras reflexiones. Registrado en `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/ProyectoIntegrador_AnalisisValoracionesPeliculas.md`; quedan pendientes las posibles preguntas adicionales del documento y decidir si habrá una entrega adicional de este en Moodle; la ruta quedó aprobada el 22/12: `docs/individual/` con la convención de nombre acordada (ver entrada de organización de la documentación); siguen pendientes otras reglas de evaluación y la revisión individual por CE; la fórmula de suma quedó aprobada el 23/12. No se ha fijado extensión ni formato. Siguiente paso: concretar estos extremos y revisar el borrador antes de publicarlo. Pendiente actualizar las vistas de la bóveda cuando se confirme la seguridad de la sincronización.
- **Versión de corrección acordada (22/12):** cada estudiante indicará en Moodle, junto al enlace, el identificador del último commit que entrega, para dejar constancia de la versión. Se corregirá el último commit anterior a la hora de cierre en la rama elegida: la principal, salvo que el equipo avise de qué otra rama quiere usar. Los commits posteriores no se corregirán salvo explicación muy justificada. Registrado en el borrador del enunciado. Sigue pendiente definir un procedimiento verificable que establezca la disponibilidad anterior al cierre y el tratamiento de excepciones: ni el identificador entregado prueba que se haya subido al repositorio ni la fecha del commit prueba por sí sola cuándo se publicó. No se han fijado canal ni plazo para el aviso. Actualizar las vistas de la bóveda cuando se confirme la seguridad de la sincronización.
- **Previsión de presentación y plazo (22/12):** el profesor prevé presentar el proyecto en Moodle para lectura anticipada durante las vacaciones, sin exigir trabajo en ese período; el plazo de entrega se fijará después de vacaciones. Registrado en el borrador docente del enunciado; no consta presentación ni publicación. Pendiente revisar y aprobar el borrador antes de distribuirlo y concretar el plazo tras las vacaciones. Actualizar las vistas de la bóveda cuando se confirme la seguridad de la sincronización.
- **Estimación provisional de dedicación (22/12), no validada en aula:** incorporadas al borrador aproximadamente 20–40 horas por estudiante para la parte obligatoria, incluyendo preparación, documentación y reflexión individual; las ampliaciones pueden requerir tiempo adicional. Una estimación independiente previa contemplaba 14–40 horas; se usa 20–40 como rango central aproximado, sin precisión falsa. Es un juicio orientativo de planificación, no un plazo ni una exigencia de trabajo en vacaciones; depende de experiencia, coordinación, equipo y problemas con los datos de MovieLens 32M. Pendiente ajustarla tras observar al alumnado y actualizar las vistas de la bóveda cuando se confirme la seguridad de sincronización.
- **Evaluación y reflexiones individuales acordadas (22/12):** integrantes de un mismo equipo pueden recibir notas diferentes. Las reflexiones son personales y pueden compartir conclusiones del trabajo común; su coincidencia por sí sola no se penaliza. Si se detecta texto sustancialmente copiado, se revisará y se pedirá explicación antes de aplicar una posible penalización. Acuerdos incorporados al borrador del proyecto; siguen pendientes las reglas de evaluación y los demás extremos indicados arriba.
- **Rutas de evidencias de las ampliaciones aprobadas (22/12):** las evidencias de cada ampliación se registran en archivos independientes y opcionales: `docs/ampliacion-1-resultados.md` solo si se realiza la ampliación de clasificación y `docs/ampliacion-2-resultados.md` solo si se realiza la de agrupamiento; no se exige realizar ambas y quien no realice una ampliación no necesita su archivo. Esta decisión **sustituye la propuesta única de `docs/ampliaciones.md`**, retirada de la tabla de rutas del borrador del enunciado. Los archivos de resultados se distinguen de las guías ya existentes `docs/ampliacion-clasificacion.md` y `docs/ampliacion-clustering.md`, que orientan cómo hacer cada ampliación y no recogen evidencias. Registrado en el borrador del enunciado (tabla de rutas, párrafo de rutas aprobadas y secciones de ampliaciones). No se crean los archivos ni la carpeta: son entregas del alumnado. Siguen pendientes el contenido detallado de los documentos de evidencias y los demás extremos indicados arriba; no publicado.
- **Uso de IA y trazabilidad acordados por el profesor (22/12):** se permite como apoyo; cada estudiante debe comprender, comprobar y explicar lo entregado y redactar su reflexión individual desde su experiencia. El repositorio documentará herramientas y usos relevantes, aportaciones incorporadas y su verificación; cada integrante indicará su uso o no uso. Si se usa IA, se conservarán el prompt inicial relevante y una selección de prompts que hayan influido en decisiones, código o análisis importantes, indicando para cada uno la aportación de la respuesta y cómo se comprobó. No se exige guardar todos los prompts ni un formato específico; no se incluirán claves ni datos sensibles y no se garantiza la reproducción exacta de respuestas de IA. Incorporado al borrador; quedó aprobada la ruta común `docs/uso-ia.md` (ver entrada siguiente). El cuestionario asociado quedó decidido el 25/12 (cuarta pregunta de ensayo sobre el propio uso de IA, sin peso propio; régimen etiquetado «libre con bitácora»). No se han fijado herramientas, controles de detección ni penalizaciones nuevas; no publicado.
- **Trazabilidad de IA con ruta aprobada (22/12):** el profesor aprobó `docs/uso-ia.md` como documento común del equipo con la trazabilidad del uso de IA: herramientas y usos relevantes, aportaciones incorporadas, comprobaciones y selección de prompts relevantes, según las exigencias ya acordadas (prompt inicial relevante y selección de los que hayan influido, indicando aportación y comprobación de cada uno; sin guardar todos los prompts ni formato específico; sin claves ni datos sensibles). Cada integrante indicará además en su documento individual (`docs/individual/`) su uso o no uso de IA. Registrado en el borrador del enunciado (párrafo de trazabilidad, tabla de rutas y documento individual). No se crea el archivo: es entrega del alumnado. Siguen pendientes los demás extremos indicados arriba, no el cuestionario asociado (decidido el 25/12); no publicado.
- **Reproducibilidad de la entrega acordada (22/12):** el repositorio documentará preparación del entorno y obtención de datos, versiones y configuraciones relevantes, comandos o cuadernos en orden, generación y verificación de resultados y explicación de variaciones. Incorporado al borrador del proyecto; las rutas principales de documentación quedaron aprobadas el 22/12 (ver entradas de organización de la documentación, de rutas de evidencias de las ampliaciones y de trazabilidad de IA), y sigue pendiente la comprobación de instrucciones ejecutables. Sin publicación. Actualizar las vistas de la bóveda cuando se confirme la seguridad de la sincronización.
- [x] **Autoetiqueta en regresión, exigencia acordada incorporada al enunciado:** se explica con el ejemplo de una valoración de 5 estrellas incluida en su propia media y se pide revisar las estadísticas derivadas de valoraciones y explicar cómo evitar la contribución de cada ejemplo a sus propias características de entrenamiento. Sin imponer técnica; también se exige respetar los cortes temporales, pues excluir la propia valoración no evita por sí solo usar información futura. El enunciado sigue en borrador, pendiente de revisión y publicación.
- **Puntuación parcial por análisis de autoetiqueta, confirmación docente (22/12):** si se identifica y explica el riesgo pero no se resuelve correctamente, se puede valorar parcialmente el análisis, sin validar un modelo con fuga; el resultado afectado no es fiable. Incorporado al enunciado sin fijar puntos específicos; los descriptores de los cinco criterios están aprobados (ver entrada de confirmación), siguen pendientes las ponderaciones de CE.
- **Redondeo y uso de IA en la calificación, acuerdo docente (22/12):** las calificaciones intermedias conservan sus decimales (criterios, bloques y suma de la tarea); el redondeo habitual —fracción igual o superior a 0,5 al entero superior— se aplica solamente a la nota final media que se introduce en plataforma. La nota del proyecto es una nota de tarea: no se confunde con la nota final del módulo ni del período, que se obtiene después con las medias establecidas. No se fija regla de nota mínima (como una escala mínima de 1); queda pendiente cómo tratar un cero o la no entrega. En cuanto al uso de IA: no se recorta ni se trunca la nota por la impresión de su uso; la comprensión y el aprendizaje se valoran mediante evidencias individuales, reflexión personal y trazabilidad, pidiendo al estudiante explicación de una decisión o resultado si hace falta, y reflejando lo observado en los criterios pertinentes de la rúbrica; sin procedimiento obligatorio adicional ni pesos o presunción de IA. Registrado en el borrador del enunciado. Actualizar las vistas de la bóveda cuando se confirme la sincronización; el commit y el push se harán en casa.
- **Bóveda actualizada (23/12):** el relevo y el acuerdo de evaluación parcial figuran en `../00-dia-a-dia/POR-DONDE-VAMOS.md`, `TAREAS.md` y `HOY.md`. No se anota una clase impartida.
- **Entrega principal acordada (22/12):** el repositorio del proyecto será la entrega principal y permitirá revisar parte del proceso; documentación, código y apreciaciones constituirán evidencias del trabajo. El enlace se entrega individualmente en Moodle y la modalidad y el criterio de versión están acordados como se indica arriba; quedan por concretar los formatos, la visibilidad y la verificación de disponibilidad y excepciones; las rutas de la documentación del análisis y del documento individual quedaron aprobadas el 22/12 (ver entrada de organización de la documentación).
- **Nombre del enunciado y organización acordados (22/12):** la tarea se llamará «Proyecto integrador: análisis de valoraciones de películas». El enunciado está redactado en borrador en un Markdown propio, no en `README.md`; el profesor precisó después el nombre de archivo exacto, `ProyectoIntegrador_AnalisisValoracionesPeliculas.md` (ver entrada correspondiente), exclusivamente ASCII, lo que evita el problema de codificación que estaba pendiente de comprobar en Windows. `README.md` puede orientar sobre ejecución y localización; documentación en `docs/` y código según el reparto acordado el 22/12 en la entrada siguiente. No versionar MovieLens ni los CSV generados.
- **Organización de la documentación del análisis acordada (22/12):** el profesor aprobó mantener `docs/analisis.md` como índice central, con enlaces a documentos separados por bloques para facilitar la consulta y el trabajo paralelo, y agrupar las ocho etapas en tres documentos con reparto concreto: `docs/preparacion.md` para las etapas 1–3 (comprender el problema, comprender los datos y preparar los datos), `docs/modelado.md` para las etapas 4–5 (construir referencias y construir un modelo, con las comparaciones en validación) y `docs/evaluacion.md` para las etapas 6–8 (comparación conjunta y elección, evaluación en test y reflexión final). La comparación conjunta y la elección figuran en el bloque de evaluación, aunque el modelado recoge las comparaciones en validación. Aprobada también `docs/individual/` como carpeta compartida para el documento identificado de cada integrante —aportación personal, conclusiones, lo aprendido y dificultades, ya acordados—, con la convención de nombre: nombre y apellidos sin tildes ni espacios, separados por guiones (p. ej. `docs/individual/ana-garcia-lopez.md`). Registrado en el borrador del enunciado. No se han creado los documentos ni la carpeta: son entregas del alumnado. Siguen pendientes los posibles preguntas adicionales del documento individual, una eventual entrega adicional en Moodle, la extensión y el formato, y la regla operativa completa de nota; los contenidos de `docs/preparacion.md`, `docs/modelado.md` y `docs/evaluacion.md` quedaron aprobados el 22/12 (ver entradas correspondientes) y no se han fijado reglas adicionales no acordadas. Actualizar las vistas de la bóveda cuando se confirme la sincronización.
- **Reparto de código en el proyecto acordado (22/12):** `notebooks/` acoge la exploración, los experimentos y el análisis ejecutable; `src/` queda solo para el código reutilizable que el equipo decida extraer, y ya incluye `src/movielens_split.py` en la plantilla para la partición verificable. **No se obliga a desarrollar código nuevo en `src/`:** el trabajo puede resolverse con cuadernos claros y ejecutables que sigan las instrucciones del `README.md`. Se mantiene la no-exigencia de despliegue, ya recogida en el enunciado. Registrado en el borrador `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/ProyectoIntegrador_AnalisisValoracionesPeliculas.md` (párrafo de entrega y tabla de rutas). Siguen pendientes los contenidos exactos de los entregables y su comprobación, además de los demás extremos indicados arriba; sin publicación ni repositorio plantilla creado. Actualizar las vistas de la bóveda cuando se confirme la sincronización.
- **Dataset de trabajo — decisión docente (21/12):** el profesor da por válida la viabilidad del primer ajuste y se continúa preparando el capstone con MovieLens 32M completo, sin esperar una nueva prueba en Windows. Esto no acredita tiempos ni ejecución del ajuste en ese sistema ni garantiza la viabilidad de modelos más exigentes. Tiene `ratings.csv` (`userId,movieId,rating,timestamp`) y `movies.csv` (`movieId,title,genres`); el CSV de valoraciones no está ordenado por fecha. Según el [README oficial](https://files.grouplens.org/datasets/movielens/ml-32m-README.html), se permite redistribuir bajo las mismas condiciones de licencia. Para la plantilla se propone enlazar a la [descarga oficial](https://grouplens.org/datasets/movielens/32m/) y no versionar el ZIP ni los CSV. ZIP descargado para el ensayo local: 238 950 008 bytes; SHA-256 calculado `e4a68655d7386b8f95f2f2424b2ff975dfdd15ffd59e0d864a14dca43e99d6ee`.
- [x] **Primera comprobación local (21/12):** lectura desde el ZIP de 32 000 204 valoraciones (de 0,5 a 5 estrellas en saltos de 0,5) y 87 585 fichas de películas, sin referencias a películas ausentes. Se ensayaron los cortes de 2022 y 2023 posteriormente acordados. Datos y salida temporal en `/tmp/opencode/pia-movielens.SuhI2G/`; no se han versionado.
- [x] **Referencias simples en validación (21/12):** RMSE en estrellas: 1,086 con la media global, 1,062 con la media por usuario y 1,010 con la media por película. Ambas medias por entidad se calcularon solo en entrenamiento y se suavizaron con 10 observaciones equivalentes a la media global, que también sirve para entidades nuevas. **Arranque en frío:** 616 556 de 913 105 valoraciones de validación proceden de usuarios sin historial en entrenamiento (67,5 %). Conviene informar del error global y separarlo por presencia de historial; no eliminar los casos nuevos para mejorar la cifra. El test no recibió predicciones. Ensayo local, dos pasadas de lectura en CPU: 148,24 s y 80 364 KiB de memoria residente máxima; no mide el coste de un modelo más complejo ni representa el aula.
- **Lista provisional para comentar en clase:** `03-machine-learning/03-practicas/midterm-capstone/Peliculas/lista-provisional-capstone-peliculas.md`. No consta presentación ni publicación al alumnado. La previsión inicial de publicar el 22/12 queda superada por la previsión de presentación para lectura anticipada durante vacaciones; sigue condicionada a la revisión y aprobación del material y no equivale a una fecha de entrega.
- [x] **Kit docente offline preparado y comprobado (21/12):** [guía Windows/Linux](03-machine-learning/99-profesor/kit-movielens-aula/GUIA-AULA.md), autoprueba sintética, ensayo con biblioteca estándar y hoja de registro por puesto. ZIP de traslado local `03-machine-learning/99-profesor/kit-movielens-aula/capstone-movielens-aula.zip`: incluye `ml-32m.zip` intacto, el README/licencia original de GroupLens y la documentación del kit en Markdown, sin HTML. Integridad, extracción en carpeta con espacios, autoprueba y ensayo completo verificados en Linux (108,3 s, 66 472 KiB de memoria residente máxima); `REFERENCIA-LINUX.json` junto al ZIP, con los mismos recuentos y RMSE de validación que el primer ensayo. El ZIP y su comprobante no se añaden a Git ni a la bóveda.
- [x] **Primera prueba en un puesto Windows del alumnado:** el profesor comunicó el 21/12 que probó MovieLens en ese puesto y que funcionó correctamente. No constan el JSON, los tiempos, el uso de memoria ni comprobaciones en otros puestos. No se da por impartida ni publicada la tarea.
- [x] **Primer modelo personalizado entrenado en Linux (21/12):** [script del kit](03-machine-learning/99-profesor/kit-movielens-aula/entrenar_movielens.py) con dos ajustes secuenciales: media por película suavizada hacia la media global y corrección por usuario sobre los residuos de entrenamiento, suavizada hacia cero (10 pseudoobservaciones en cada ajuste). De referencia a modelo, RMSE de validación: global 1,010 → 0,986 (913 105 valoraciones), con historial 0,957 → 0,878 (296 549), sin historial 1,034 → 1,034 (616 556). Test sin predicciones. Desde el ZIP completo en Linux: 146,6 s de ajuste, 45,4 s de validación y 67 040 KiB de memoria residente máxima. `REFERENCIA-MODELO-LINUX.json` junto al ZIP, con métricas y recuentos contrastados; no cierra el protocolo definitivo ni acredita una prueba del modelo en Windows. **Histórico no conforme (22/12, noche):** estas métricas corresponden al ajuste con autoetiqueta (residuo que incluía la propia valoración); el archivo se conserva renombrado como `REFERENCIA-MODELO-LINUX-no-conforme.json` y el ajuste corregido se revalidó en validación (ver entrada «Corrección de autoetiqueta trasladada al kit docente»).
- **Recorrido en revisión:** `03-machine-learning/03-practicas/midterm-capstone/Peliculas/recorrido-propuesto-capstone.md` es una propuesta para el profesor, no enunciado ni publicación. Resume CRISP-DM hasta evaluación, los cortes temporales acordados y las decisiones pendientes.
- **Clasificación opcional, rúbrica aprobada (22/12):** 1 punto por construir y comparar clasificador y referencia, justificar etiqueta y métrica, explicar la prevención de fuga e interpretar resultados; 0,75 por construir y comparar ambos y explicar etiqueta, fuga y métrica, con alguna justificación o interpretación limitada; 0,5 por implementación o comparación parcial o falta de explicaciones importantes; 0,25 por algún fragmento comprobable sin comparación o explicación suficientes; 0 si no se realiza o no hay evidencia evaluable. Registrado en el borrador. Los niveles inferiores de los dos primeros criterios ya no están pendientes: están aprobados (22/12) como se detalla en la entrada de niveles.
- **Agrupamiento opcional, rúbrica aprobada (22/12):** 1 punto por construir grupos solo con entrenamiento, justificar características y método e interpretar grupos con evidencia y límites; 0,75 por construir grupos con entrenamiento, explicar tamaños y diferencias, interpretarlos e indicar una limitación, aunque la justificación sea limitada; 0,5 por agrupamiento o interpretación parcial; 0,25 por fragmento comprobable sin descripción o interpretación suficientes; 0 si no se realiza o no hay evidencia evaluable. Registrado en el borrador; no publicado.
- **Confirmación docente de los tres niveles inferiores de los dos primeros criterios (22/12):** aprobados el 50 % (trabajo evaluable pero implementación, preparación o explicación parcial, con aspectos importantes sin cubrir), el 25 % (solo un fragmento o una descripción comprobable, insuficiente para valorar el proceso completo) y el 0 % (sin evidencia evaluable). Los descriptores concretos ya presentes en la tabla del borrador recogen ese sentido y sus distinciones, por lo que no han requerido ajustes. Con esto están aprobados los descriptores de los cinco criterios de la rúbrica (regresión 2 + 3 + 3, clasificación y agrupamiento). Quedan pendientes el tratamiento de otros incumplimientos, las ponderaciones de CE, la regla operativa completa de nota y la autorización de publicación; la aprobación de descriptores no equivale a la revisión completa de la evaluación ni a la publicación. Registrado en el borrador del enunciado.
- **Siguiente paso:** concretar las evidencias y condiciones pendientes —las rutas de documentación y el reparto `notebooks/`/`src/` quedaron aprobados el 22/12—. La viabilidad del itinerario es técnica y parcial: la mecánica de los pasos 4–7 se ensayó en Linux con datos reales (22/12, tarde, entrada del flujo integral), pero ese ensayo no acredita conformidad metodológica —autoetiqueta en la fase B del flujo y en el ajuste del kit, verificado por lectura del código—, el test se abrió una sola vez en ese ensayo no conforme y no se ejecuta de nuevo, y el recorrido completo (pasos 1–3 y 8) sigue sin ensayar; con la corrección del ajuste de usuario pendiente de adoptarse (variante LOO revisada de forma independiente; abiertos el enfoque temporal y el traslado al kit), se decide la creación del repositorio plantilla; sin publicar todavía. Repetir el ajuste en un puesto Windows es recomendable, no bloqueante; no consta realizado. La fórmula de suma y la precedencia para el test de regresión quedaron aprobadas el 23/12; el test de clasificación quedó resuelto el 24/12 y la operativa de autoetiqueta quedó resuelta y el siguiente punto son las preguntas individuales post-entrega; las demás operativas permanecen pendientes (ver entrada correspondiente). Actualizar las vistas de la bóveda cuando se confirme la sincronización.
- **Cierre parcial (22/12):** el profesor indica que el commit y el push se harán en casa. Permanecen cambios locales previos y del proyecto sin consolidar; no se ha hecho commit ni push en este cierre y no se afirma sincronización. Revisar y separar los cambios antes de consolidarlos.
- **Estado previo:** el enunciado, el entregable, la rúbrica y los tres cuadernos base revisados en `5d2d28b1` corresponden al objetivo anterior (clasificar si una película alcanza IMDb ≥ 7), no al nuevo. Son referencia de proceso, no la tarea vigente. El snapshot local de 154 películas coincide con su manifiesto, pero no se ha distribuido. El reparto general 8 + 1 + 1, la modalidad y el canal individual del enlace están acordados; los descriptores de la rúbrica quedaron aprobados después (22/12) y siguen pendientes la regla operativa completa de nota y las fechas. No abierto en Moodle. Las ideas de Lab2, Lab3 y FAQ quedan para otro momento, sin decisiones.
- [x] **Saneamiento de la documentación de la plantilla (22/12, tarde):** coherenciados el enunciado, el README de la plantilla y las guías con los acuerdos del 22/12 ya registrados en esta hoja. En `ProyectoIntegrador_AnalisisValoracionesPeliculas.md`: nota de cabecera, párrafo de entrega (dos-puntos colgante eliminado y remisión a la tabla), tabla de rutas retitulada «Ruta desde la raíz — aprobada el 22/12» con párrafo que separa ruta aprobada de comprobación pendiente, y condiciones pendientes reajustadas (comprobación de entregables con instrucciones ejecutables reales; ruta `docs/individual/` y convención de nombre marcadas como aprobadas, pendientes las preguntas adicionales, la entrega adicional en Moodle y la revisión individual por CE). En el `README.md`: sección «Condiciones pendientes» reescrita, porque afirmaba pendientes la modalidad, el canal y la rúbrica detallada, contradiciendo la entrega individual del enlace en Moodle acordada y los descriptores aprobados; ahora distingue pendientes reales (autorización de publicación, fechas, visibilidad, regla operativa de nota, ponderaciones de CE, otros incumplimientos). En `docs/ampliacion-clasificacion.md` y `docs/ampliacion-clustering.md`: el encabezado ya no dice «rúbrica detallada… pendiente», señala los descriptores de los cinco niveles aprobados (22/12) y su archivo de resultados (`docs/ampliacion-1-resultados.md` / `docs/ampliacion-2-resultados.md`). En `docs/recorrido.md`: la rúbrica ya no aparece como «aún pendiente» sin más, sino como del borrador del enunciado con descriptores aprobados sin publicar. En `HORIZONTE.md` (entrada del capstone del relevo 22/12): «faltan aprobación docente, rúbrica operativa y condiciones» sustituido por el estado exacto de descriptores aprobados y pendientes de nota, ponderaciones, revisión completa y autorización. No se han creado archivos de entregas del alumnado, ni cambiado fechas, calificación, CE, visibilidad ni modalidad; solo coherencia documental.
- [x] **Flujo integral MovieLens 32M ejecutado (22/12, tarde): viabilidad técnica parcial, sin acreditar conformidad metodológica.** Ejecución de extremo a extremo del flujo auxiliar con datos reales, abriendo test una sola vez. Todo en Linux (Python 3.10.12, equipo docente), leyendo los CSV de la partición generada ese mismo turno por la plantilla. La fuente fue el `ml-32m.zip` del kit docente, verificado por SHA-256 (`e4a686…d6ee`) y CRC del ZIP antes de extraerlo a `/tmp/opencode`; sin descargas ni datos nuevos. **Partición re-ejecutada** con ruta con espacios: 47,10 s, 11,5 MiB RSS y recuentos 30 293 045 / 913 105 / 794 054 (idénticos a los acordados). **Flujo posterior** (estadísticas de películas y media global, corrección por usuario, ambos ajustes solo con entrenamiento; comparación de media global, media por película y modelo con información del usuario en las mismas filas de validación; elección fijada por RMSE de validación sin abrir test; un único uso de test con el aviso explícito de la plantilla): 89,19 s en total —ajuste de películas 37,96 s, ajuste de usuario 43,97 s, validación 4,34 s, test 2,91 s— y 64,4 MiB de memoria residente máxima; pipeline integral completo ≈ 2 min 16 s. **Referencias y modelo en validación coinciden con los ensayos previos del kit:** RMSE global 1,086 (media global), 1,010 (base por película) y 0,986 (modelo); con historial 0,957 → 0,878 sobre 296 549; sin historial 1,034 sobre 616 556 (el modelo coincide con la base sin historial, perfiles congelados). **Resultado nuevo en test** (794 054 valoraciones, modelo elegido por validación): RMSE global 0,943, MAE 0,717; con historial 0,860 sobre 188 022; sin historial 0,968 sobre 606 032. El error en test resulta algo menor que en validación. **Fallo esencial detectado en revisión independiente y verificado después por lectura del código, sin nueva ejecución (22/12):** en la fase B del flujo (`/tmp/opencode/pia-integral-20261222/flujo_integral.py`, líneas 102–110) el residuo de entrenamiento `rating - estimate(movies, movie, mean)` se calcula contra estadísticas de película que incluyen la propia fila y una media global que también la incluye: autoetiqueta en la característica de la que depende la corrección por usuario, exactamente la contribución de cada ejemplo a sus propias características que el enunciado pide evitar y explicar. El mismo patrón está presente en el ajuste del kit (`03-machine-learning/99-profesor/kit-movielens-aula/entrenar_movielens.py`, línea 107, contrastado por lectura). **Consecuencias:** el ensayo no acredita conformidad metodológica del itinerario ni que el modelo evite la fuga; las cifras de modelo con ajuste de usuario aquí registradas y las de los ensayos previos del kit (0,986 global y 0,878 con historial en validación; 0,943 global, 0,860 con historial y 0,968 sin historial en test) corresponden a un flujo no conforme y no valen como evaluación final fiable. Las referencias sin ajuste de usuario (1,086 media global y 1,010 base por película) no están afectadas. El efecto numérico esperado es pequeño (LAMBDA = 10 frente a recuentos de millones de valoraciones por película), pero no se ha medido. **El test se abrió una sola vez, en este ensayo no conforme, y no se ejecuta de nuevo**; cualquier revalidación se limita a validación. **Límites:** ensayo en el equipo docente Linux, no representa el aula ni Windows; el script del flujo es auxiliar temporal en `/tmp/opencode/pia-integral-20261222/` (junto a `resultado-flujo-integral.json` y la partición), no forma parte de la plantilla ni de los entregables y no altera datos preexistentes; no mide el coste de modelos más exigentes que los de referencia ni la ejecución por un estudiante sin experiencia; el ensayo en un puesto Windows sigue pendiente (recomendable, no bloqueante). **Alcance del ensayo:** la partición era una repetición de un paso ya verificado; el flujo cubre solo la mecánica de los pasos 4–7 (referencias, ajuste de usuario, comparación en validación y apertura única de test). Los pasos 1–3 (comprensión del problema y de los datos, EDA y preparación) y el paso 8 (reflexión sobre limitaciones y mejora futura) no están cubiertos por ningún ensayo, por lo que no existe viabilidad integral validada: lo acreditado es viabilidad técnica parcial de la mecánica 4–7, pendiente de corregir el ajuste de usuario, revalidarlo en validación y ensayar Windows/aula.
- [x] **Variante LOO del flujo integral como corrección de la autoetiqueta (22/12, tarde): revisión independiente completada y variante endurecida; enfoque temporal decidido y traslado al kit completado (22/12, noche, ver entrada «Corrección de autoetiqueta trasladada al kit docente»):** variante temporal en `/tmp/opencode/pia-integral-20261222/flujo_integral_loo.py`, junto a `pruebas_loo.py` y `resultado-flujo-integral-loo.json`; no forma parte de la plantilla ni del kit. Verificado por lectura: el residuo de la fase B se calcula fila a fila excluyendo la propia observación tanto de la media de la película como de la media global (leave-one-out directo, función `loo_estimates`), lo que corrige directamente la autoinclusión detectada en el flujo original; la variante no abre `test.csv` en ningún momento (`usos_de_test: 0`, `test_abierto: false` en el JSON; la interfaz solo acepta train/val/salida). Ejecución con datos reales solo de entrenamiento y validación: 30 293 045 filas de entrenamiento y 913 105 de validación, sin fila de test. Las métricas de validación coinciden con los ensayos previos: RMSE global 1,086 (media global), 1,010 (base por película) y 0,986 (modelo); con historial 0,957 → 0,878 (296 549); sin historial 1,034 (616 556). Añade diagnósticos LOO de entrenamiento por separado (RMSE 1,059 media global LOO y 0,959 base película LOO), con nota metodológica explícita de que los agregados totales con los que se predice validación NO equivalen a la cronología fila a fila y que ninguno de los dos juegos de errores sustituye al otro. Casos borde sin datos inventados: película con una sola observación decae en el prior global LOO; entrenamiento de una fila se contabiliza en `sin_estimacion_loo` sin fabricar valores. **Revisión independiente completada (22/12, tarde), por lectura del código y pruebas ejecutadas:** la corrección es suficiente contra la autoetiqueta detectada —el LOO excluye la contribución directa de la fila propia tanto de la media de película como de la media global— pero **no es una evaluación cronológica**: cada fila sigue usando el resto de las filas del MISMO entrenamiento, incluidas las posteriores (declarado así en `nota_metodologica`); el agregado de usuario contiene el residuo LOO de las propias filas de entrenamiento del usuario y se aplica solo a filas de validación, nunca a las de train que lo generaron. La variante está endurecida respecto a la versión ejecutada con datos reales: usuarios vistos en entrenamiento separados de perfiles disponibles (`usuarios_vistos_entrenamiento` frente a `perfiles_usuario`, con usuario visto sin perfil computable recibiendo ajuste neutro), error explícito con entrenamiento vacío y espionaje de apertura en las pruebas (`real_open`) que confirma que `main` nunca abre `test.csv`. Las 31 pruebas sintéticas de `pruebas_loo.py` pasan en Linux (`python3 pruebas_loo.py`, exit 0, «31 pruebas superadas», ejecutadas en este turno, sin ejecutar `test.csv`). **Pendientes y límites:** la ejecución con datos reales registrada antes (métricas de `resultado-flujo-integral-loo.json`) corresponde a la versión anterior al endurecimiento, por lo que **no se afirma que la variante endurecida ya se haya probado con datos reales**; si se adopta, la revalidación se limita a validación. El enfoque temporal de los agregados quedó decidido (22/12, ver entrada «Perfiles: congelado obligatorio y progresivo adicional»): congelados como base obligatoria y la variante estrictamente anterior como recorrido adicional voluntario de perfiles progresivos. Queda pendiente si trasladar la corrección al kit tras la revisión: el kit (`entrenar_movielens.py`) sigue sin modificar y no se modifica en este turno. No se afirma validez integral: los pasos 1–3 y 8 siguen sin ensayar, el test no se abrió ni se volverá a abrir y cualquier revalidación se limita a validación. Sin commit ni push. **Actualización (22/12, noche):** el traslado al kit se completó ese mismo día en `entrenar_movielens.py` (residuos LOO, casos borde, pruebas sintéticas y revalidación en validación con datos reales sin abrir test); ver entrada «Corrección de autoetiqueta trasladada al kit docente».
- [x] **Corrección de autoetiqueta trasladada al kit docente (22/12, noche, sin commit ni push): residuos leave-one-out en `entrenar_movielens.py`, pruebas sintéticas y revalidación en validación; referencias antiguas marcadas como históricas y ZIP exterior sin actualizar.** En `03-machine-learning/99-profesor/kit-movielens-aula/entrenar_movielens.py` (exclusiva propiedad del kit docente, hallazgo confirmado en su línea 107): el residuo de cada valoración de entrenamiento —base del ajuste de usuario— se calcula ahora contra la media de su película y la media global excluyendo la propia fila (leave-one-out por fila, adaptado con cuidado de la variante endurecida `/tmp/opencode/pia-integral-20261222/flujo_integral_loo.py`), mientras que los agregados totales con los que se predice validación se mantienen tal cual (perfiles congelados, decisión del 22/12). Casos borde sin datos inventados: película con una sola observación decae en el prior global LOO; entrenamiento de una sola fila no tiene media global LOO (0/0) y esas filas se contabilizan en `filas_sin_estimacion_loo` sin fabricar residuos ni perfiles; usuario visto en entrenamiento separado de perfiles disponibles (visto sin perfil computable recibe ajuste neutro y cuenta como con_historial); entrenamiento vacío rechazado con error explícito. Documentado en el propio script y en la guía: el LOO **no es cronológico** (cada fila usa el resto del entrenamiento, incluidas filas posteriores) y no sustituye al corte temporal; el ajuste de usuario solo se aplica a filas de validación, nunca a las de train que lo generaron; del test solo se lee la marca temporal para el recuento, nunca sus valoraciones (una fila de test con valor no numérico no provoca error), sin predicciones de test. **Pruebas:** autoprueba del script y nuevas `pruebas_entrenar_movielens.py` (21 comprobaciones sintéticas, exit 0 en Linux, en este turno): LOO verificado número a número contra la variante antigua autoetiquetada (RMSE modelo 18/11, no 20/11), test excluido de las estadísticas (base RMSE 2.0 intacta con una fila de test presente), entrenamiento de una fila, entrenamiento vacío, unidades y espionaje de apertura que confirma que el programa solo abre el ZIP sintético, ningún fichero de test (corrección del 23/12: el espionaje original de `builtins.open` no registraba ninguna apertura porque zipfile abre por `io.open`; ver entrada siguiente). **Revalidación con datos reales, solo train/validación, sin abrir test:** `ml-32m.zip` comprobado por SHA-256 (`e4a686…d6ee`) antes de ejecutar; recuentos idénticos a los acordados (30 293 045 / 913 105 / 794 054); 30 293 045 filas con estimación LOO y 0 sin ella, 193 618 usuarios vistos con perfil; ajuste 159,4 s y validación 37,4 s en el equipo docente Linux. **Nueva referencia `REFERENCIA-MODELO-LINUX.json` (solo train/validación):** RMSE de validación global: base 1,009815 (idéntica a la anterior, no depende del ajuste de usuario) y modelo 0,986253; con historial 0,956562 → 0,877609 (296 549); sin historial 1,034453 (616 556, modelo idéntico a base, perfiles congelados); diagnósticos LOO de entrenamiento: media global LOO 1,058798 y base película LOO 0,958653, coincidentes con los de la variante del flujo integral (1,059 / 0,959), y sin valor de «modelo» por fila en entrenamiento. Efecto de la corrección pequeño, como se anticipó: global 0,986302 → 0,986253 y con historial 0,877777 → 0,877609; las cifras antiguas 0,986 / 0,878 corresponden al flujo no conforme y no valen como evaluación final fiable. **Referencia antigua:** `REFERENCIA-MODELO-LINUX.json` del 21/12 renombrado a `REFERENCIA-MODELO-LINUX-no-conforme.json` sin modificar su contenido, marcado como histórico no conforme también en la entrada del primer modelo y en `GUIA-AULA.md`; la referencia sin ajuste de usuario (`REFERENCIA-LINUX.json`) no está afectada. **ZIP exterior:** en ese turno quedó pendiente de regeneración (copias embebidas antiguas no conformes comprobadas por lectura) y la guía indicaba usar siempre los scripts de la carpeta; se regeneró con los scripts corregidos el 23/12 (ver entrada siguiente). **Límites:** ejecución en el equipo docente Linux, no representa el aula ni Windows (ensayo en un puesto Windows pendiente, recomendable no bloqueante); la revalidación cubre train/validación, no el recorrido completo ni los pasos 1–3 y 8; el test sigue sin ejecutarse ni evaluarse y los resultados de test del ensayo no conforme anterior no se usarán; sin bóveda, commit ni push.
- [x] **Referencias docentes internas revisadas para distribución (22/12, tarde):** en el borrador del enunciado `ProyectoIntegrador_AnalisisValoracionesPeliculas.md` se retiró la única remisión a un recurso local del repositorio docente («Fuente local para revisión docente en PIA: `00-planificación/RA_CE-Programacion_IA.md`, líneas 15–22»). Se conserva el contenido evaluativo acordado: la definición de RA2 y la correspondencia orientativa de evidencias con RA2.c/d/e, cualitativa y separada de los puntos. La trazabilidad docente de esa fuente queda registrada aquí: la correspondencia se contrastó con `00-planificación/RA_CE-Programacion_IA.md`, líneas 15–22. Las cabeceras de estado («Borrador para revisión docente» en las guías de ampliaciones y la nota de previsión docente del enunciado) se mantienen mientras el material siga en borrador y se retirarán o reformularán en la pasada de publicación, junto con la autorización de distribución. Tras la edición, los enlaces relativos de la plantilla verifican y las 13 pruebas sintéticas pasan (`Ran 13 tests ... OK`).
- **Preguntas individuales post-entrega: operativa decidida (24/12).** Un único cuestionario en Moodle con **tres preguntas de Ensayo comunes** para todo el grupo, redactadas a partir de las entregas y con respuesta **individual**; si algún proyecto diverge mucho, se comunica por privado qué pregunta debe sustituir esa persona, sin crear actividades adicionales ni un cuestionario por pareja (el Quiz estándar no reparte preguntas distintas por grupo; verificado en MoodleDocs y en el esquema oficial de `quiz_overrides`). El cuestionario **no suma puntos por CE por defecto**: una respuesta se registra como evidencia solo si demuestra algo pertinente. La decisión del 22/12 se mantiene: **no crea un requisito de defensa oral con formato, duración ni guion fijos, ni convierte la contestación en requisito de entrega, ni cambia la modalidad de entrega acordada** (enlace individual en Moodle, documento individual y rúbrica vigentes); es la forma operativa de la previsión ya registrada de pedir explicación de una decisión o resultado. Aún no se ha creado la actividad en Moodle. **Actualización (25/12):** el cuestionario pasa a **cuatro** preguntas de Ensayo con la incorporación de la pregunta individual sobre el propio uso de IA, sin peso propio (ver entrada «Cuestionario de IA y régimen decididos»).
- **Acreditación individual por CE acordada (24/12), incorporada al enunciado.** Regla de atribución: el repositorio aporta la evidencia del equipo; el documento individual y el cuestionario permiten atribuirla y comprobar qué demuestra cada estudiante. Evidencia individual exigida: **RA2.c** justificar la elección del modelo frente a una alternativa según lo que se predice y la información disponible; **RA2.d** señalar una aportación concreta al código o al cuaderno y cómo se comprobó su funcionamiento (explicar el código del equipo ayuda a contrastar, pero no sustituye la evidencia de implementación); **RA2.e** interpretar un resultado concreto, distinguir qué se decidió en validación y qué se comprobó en la evaluación final, y señalar un límite. Registro en **una fila por estudiante y CE** (evidencia, estado y qué falta), separado de la puntuación de la rúbrica y sin repartir los puntos de la tarea por CE. Sin publicación.
- **Política de entrega, retrasos y no entrega acordada (24/12), incorporada al enunciado.** **Disponibilidad verificable:** a la hora de cierre se registra el estado remoto de cada repositorio —commit en cabeza de la rama elegida y hora de la comprobación—; ese registro, y no la fecha del commit, acredita qué estaba disponible. Se corrige el commit indicado si consta en el registro; si no consta, se corrige lo registrado y se pide explicación. **Reenvíos** permitidos mientras el plazo esté abierto: cuenta la última entrega. **Retraso** de hasta 48 h en la entrega del enlace: −0,5 puntos sobre la nota de la tarea, una sola vez y sin valorar la calidad; más de 48 h, operativa de no entrega. **Sin entrega individual:** la tarea queda sin calificar provisionalmente, contacto por Moodle y plazo de 3 días lectivos para entregar o justificar; si transcurre sin entrega ni respuesta, la tarea se registra como no presentada y sus consecuencias pasan por las medias del período, con el contacto documentado; sin cero automático. **Excepciones** justificadas (caída de plataforma u otros impedimentos acreditados) documentadas, sin penalización automática. Quedan por fijar la fecha y hora límite, la visibilidad y el aviso de rama alternativa. Sin publicación.
- **Ponderación de CE decidida (24/12), incorporada al enunciado:** **todos los CE del RA2 ponderan igual** —media aritmética de los CE acreditados dentro del RA—, sin desglose numérico por CE ni hoja de cálculo. Criterio del profesor: la nota debe poder explicarse con claridad por la rúbrica y la acreditación individual, evitando el efecto «aprobado el examen pero suspenso por un RA» que produce el reparto de pesos por CE. Coherente con la pauta general ya registrada de ponderar RA y promediar los CE dentro de cada RA.
- **Cuestionario de IA y régimen decididos (25/12), incorporados al enunciado.** El cuestionario único posterior a la entrega (24/12) pasa de tres a **cuatro preguntas de Ensayo**: la cuarta, individual, pide describir **un uso concreto de IA en el propio trabajo** —qué aportó, cómo se comprobó y qué se cambió de lo aportado por la IA— o justificar el no uso. **Sin peso propio**: la respuesta cuenta como evidencia solo si demuestra algo pertinente, igual que las otras tres; no contradice el texto acordado de que no se añaden pesos o presunción de uso de IA. Además, el enunciado etiqueta el régimen de IA como **«libre con bitácora»** (uso libre documentado con `docs/uso-ia.md` y declaración individual), cumpliendo la pauta común del 20/12 de fijar el régimen antes de publicar, sin cambiar ninguna regla de fondo ya acordada. Con esto queda cubierto el requisito de la pauta de que toda tarea nueva lleve cuestionario sobre el propio trabajo. Aún no se ha creado la actividad en Moodle. Sin publicación.
- **Otros incumplimientos: regla de cuatro familias decidida (25/12), incorporada al enunciado.** Cubre lo no tratado por los acuerdos previos (test de regresión, clasificación, autoetiqueta, retrasos y no entrega, rama/commit e IA). **(1) Calidad o forma del trabajo** (documentos pobres o ausentes, instrucciones incompletas, análisis parcial): los gradúa la rúbrica con las evidencias fiables, sin penalización aparte. **(2) Ausencias de evidencia individual** (documento individual o trazabilidad de IA no creados): sin deducción; lo no demostrable no acredita y se pide la pieza que falte antes de cerrar la corrección —coherente con la pauta común: material no inspeccionable = pendiente, no sanción—. **(3) Integridad** (copia entre equipos; texto o trabajo presentado como propio sin serlo): lo copiado o no propio no cuenta como evidencia, se pide explicación individual y se aplica una **única deducción con escala paralela a la del test**: hasta 0,5 sobre el bloque afectado si el fallo se explica al pedirlo, hasta 1 si se presenta como propio a sabiendas o se disimula, fijando primero el nivel con las demás evidencias fiables y con mínimo 0. **(4) Instrucciones logísticas** (versionar dataset o salidas, claves o datos sensibles, rama sin avisar): aviso y corrección dentro del plazo, sin deducción; claves retiradas y rotadas inmediatamente. Se preservan los principios acordados: una sola consecuencia por fallo, quien lo intenta puntúa más que quien no, punto completo solo para trabajo completo. Sin publicación.
- **Fechas, visibilidad y parejas decididas (25/12, noche), incorporadas al enunciado.** La evaluación del módulo es el **jueves 4 de febrero de 2027** y las notas deben estar en plataforma 24 horas antes (miércoles 3). **Calendario fijado:** presentación en clase el **lunes 11 de enero** (primer día de clase: el 7 y el 8 son festivos provinciales en Cádiz); tarea visible y **entrega abierta desde la publicación** en Moodle, para lectura anticipada durante las vacaciones sin exigir trabajo; **cierre de la entrega el miércoles 27 de enero de 2027 a las 23:59** (una semana antes de las notas, para una corrección en condiciones); registro del estado remoto al cierre el día 28; retrasos −0,5 hasta el viernes 29 a las 23:59; primera lectura de repos y redacción de las tres preguntas comunes el 28–29; cuestionario individual abierto del 30 al 2 de febrero; corrección y acreditación por CE hasta el 2; notas volcadas el 3. **Parejas:** sorteo aleatorio verificable decidido (25/12) y **ejecutado ese mismo día**: semilla fija **2027**, orden por `sha256("2027:" + nombre)` (determinista e independiente de la versión de Python), censo de **20 personas** —cotejado 20/20 con la lista oficial `99-profesor/evaluaciones/2026-2027/Primera/Alumnos-PIA_2026_27.csv` (Séneca; antes confirmado contra la unión de las 44 hojas de calificación de Moodle del 23/11; la hoja `Resumen_CE` del seguimiento usa seudónimos con iniciales y no vale como censo)—. Resultado: **10 parejas, sin trío**. Script (`sorteo_parejas.py`, con el censo embebido para que el alumnado lo reejecute y compruebe), parejas (`PAREJAS-SORTEO.md`) y revisión del censo (`REVISION-CENSO.md`) en `03-machine-learning/99-profesor/sorteo-parejas-capstone/`, **fuera de Git por contener nombres**. **Parejas revisadas y aprobadas por el profesor (25/12, «las veo, bien»)**; se anunciarán en Moodle junto a la tarea al publicarse. **Política de cambios (25/12, incorporada al enunciado):** el sorteo es definitivo; cambio solo con **causa razonada** presentada como muy tarde el **miércoles 13 de enero** y decisión final del profesor, normalmente como intercambio entre dos parejas; los ajustes admitidos se publican junto a las parejas. **Ruptura durante el proyecto:** obligación de avisar cuanto antes y solución caso a caso con el profesor; la calificación individual (entrega propia, documento individual y cuestionario) permite notas distintas dentro de la pareja sin disolverla. **Rama alternativa:** el equipo la indica en el `README.md` (y puede añadirla en el texto de su entrega). La publicación en Moodle sigue supeditada a la autorización.
- **Verificación ejecutable de la plantilla, condiciones menores y repositorio plantilla (25/12, noche).** **(1) Verificación:** las 13 pruebas sintéticas de la plantilla pasan; los enlaces relativos de los seis ficheros verifican (0 rotos); la ruta del `README.md` reproducida con el conjunto real —`ml-32m.zip` extraído del ZIP del kit docente (SHA-256 exterior y del dataset verificados antes), `mkdir data` previo como documenta el propio README, `prepare` en 66 s con marcador `.complete`, `paths` sin abrir test y recuentos idénticos a los acordados (30 293 045 / 913 105 / 794 054)—; datos de verificación temporales en `/tmp/opencode/plantilla-verify-20261225/`. El README de la plantilla pasó de una sección «Condiciones pendientes» desfasada a «Estado de las condiciones» al día, y `docs/protocolo.md` ya no cita fechas pendientes. **(2) Decisiones menores aprobadas (25/12, noche), incorporadas al enunciado:** el documento individual incorpora las preguntas orientadoras «Si tuvieras más tiempo, ¿qué comprobarías o reforzarías de tu trabajo, y por qué?» y «¿Qué harías distinto si empezaras de nuevo?»; **sin copia adicional del documento individual en Moodle** (vive solo en el repositorio; la entrega es enlace + commit); la acreditación individual por CE se registra en la **hoja `Registro_CE` del `SEGUIMIENTO_CURSO_PIA.xlsx`** (privada), una fila por estudiante y CE. **(3) Repositorio plantilla creado:** `IES-Rafael-Alberti/plantilla-capstone-peliculas`, **interno**, marcado como plantilla, con el contenido actual en borrador (creado por API tras un fallo de `gh repo create` con owner; push y contenido verificados); **no publicado ni visible al alumnado**; visibilidad definitiva —público frente a interno, o ZIP por Moodle— a decidir en la pasada de publicación según cómo el alumnado deba crear su repositorio desde la plantilla. Quedan como pendientes reales: **revisión por un compañero** (dosier preparado en `03-machine-learning/99-profesor/REVISION-COMPANERO-CAPSTONE-PELICULAS.md`; el profesor se lo enviará por si le echa un vistazo en vacaciones; si no puede, visto bueno solo con lo verificado por el profesor) y **crear la tarea en Moodle** con el anuncio de las parejas y el script del sorteo al autorizar la publicación en Moodle.
- **Pasada de publicación ejecutada y repositorio plantilla definitivo (25/12, noche).** Retiradas las cabeceras y marcas de borrador de los seis ficheros de la plantilla: la nota docente de cabecera del enunciado se sustituye por las **fechas del proyecto** para el alumnado (presentación 11/01, cierre 27/01 23:59, evaluación 4/02 con notas 24 h antes, sorteo verificable); la «Previsión docente» y la sección «Condiciones pendientes antes de publicar» se eliminan; las procedencias de decisión (fechas 22–25/12, «acordado», «aprobado») desaparecen del texto para el alumnado; se corrige la frase obsoleta «todavía no existe una regla operativa completa» y la de «otros incumplimientos queda pendiente» (ahora remite a «Entrega principal»); y se **añade la instrucción de crear el repositorio del equipo desde el repo plantilla** («Use this template»), que faltaba. El README pasa a «Condiciones de evaluación (resumen)» sin procedencias; protocolo, recorrido y ampliaciones pierden sus cabeceras de borrador. Verificación tras la limpieza: 13 pruebas OK y 0 enlaces rotos. **El repositorio plantilla queda definitivo:** `IES-Rafael-Alberti/plantilla-capstone-peliculas`, interno (el alumnado es miembro de la organización, con repos propios en ella), marcado como plantilla, 3 commits, descripción actualizada y contenido limpio empujado (`a7a4fad`). Solo se modificará si la revisión del compañero aporta algo.
- **Revisión de texto completa del material definitivo y corrección de cuatro defectos (25/12, noche).** Lectura íntegra del enunciado y de los cuatro docs buscando fallos de coherencia, cifras, referencias cruzadas y ortografía: todo coincide (8+1+1, 2+3+3, 0,75, −0,5, tres días lectivos, 48 horas y fechas idénticas en enunciado, README y protocolo; sin faltas de ortografía). Corregidos con aprobación docente: **(1)** párrafo de narración docente residual en la rúbrica («se han confirmado… Esta aprobación…»), reescrito en neutro con el sentido de los niveles 50 % y 25 %; **(2)** nombre del fichero interno del profesor (`SEGUIMIENTO_CURSO_PIA.xlsx`) citado en el texto del alumnado, sustituido por «el registro privado de seguimiento del módulo»; **(3)** gramática «Si se hace el test opcional de clasificación…»; **(4)** «incluir claves o datos sensibles» mal situado en «No se exige» (es prohibición, no exención; la lista queda solo con los prompts). Además, con aprobación docente, el bloque de «Entrega principal» se dividió en cuatro párrafos legibles **sin cambiar el contenido**. Verificación tras corregir: 13 pruebas OK, 0 enlaces rotos, sin restos docentes. Empujado al repositorio plantilla (`a511f97`) y anotado en el dosier del compañero. El registro por CE sigue existiendo en la hoja `Registro_CE`; solo desapareció su nombre de fichero del texto del alumnado.
- **Consolidación del material de diciembre de UD3 y publicación al alumnado (25/12, noche, a petición docente de confirmar y subir lo pendiente ajeno al capstone).** Se versionaron en el repo docente (`teacher`) la teoría `05j`/`05k`/`05l` de `01-teoria/` (novedades de silueta, ARI y anexo de PCA), los cuadernos `17-clustering-comparativa.ipynb` (+7 celdas de silueta) y `18-pca-wine.ipynb` (+8 de reconstrucción con *k* componentes), el guion `19-GUION_PCA.md` (checklist verbal), el **Lab1 completo** de `03-practicas/laboratorios/Lab1/` (guías, cuaderno EDA guiado, proyecto `mi_dataset_peliculas` con tests; sin `__pycache__`, sin `.env` —ambos ignorados— y sin `caso_practico/`, plantilla PyCharm), la `05-recursos/guia_instalacion_cuda.md` (17/12), el aviso `00-recursos-comunes/DescuentosCertficadosAWS.txt` (instrucciones genéricas, **sin códigos ni credenciales, comprobado**) y `graphify-out/` al día. **Publicación al alumnado aprobada por el profesor, solo `05k`, `05l`, `17` y `18`**: empujada al repo público como `94275ca8` sobre `2f3751c0` (mismos blobs previos en `main` y `teacher` verificados antes; `mkdocs build --strict` sin errores). `05j`, el guion 19, el Lab1 y la guía CUDA quedan solo en el docente. **Excluidos y sin versionar** (decisión docente «solo lo sustancial»): `05-recursos/datos/` + `logs.log` + `best_pipeline.pkl` + PNG (16 M, material heredado de jun-2026 con permisos privados), `salidas-vuelos-meteo/` (2,3 M de datos), `.playwright-mcp/`, `.vscode/` y los cuadernos reejecutados sin cambios de código (04, 08–14 y `13_houseprices`, solo kernelspec/salidas). El Lab1 no está publicado al alumnado ni montado en Moodle; las anotaciones del móvil sobre lab2/lab3 (ampliaciones de clustering/PCA y su FAQ) siguen pendientes de tratar.
- **Calificador de Moodle del curso 930 montado y verificado (25/12, noche).** Con el acceso docente recuperado (login CAS operativo; la incidencia TDE ya no bloquea), se capturó el árbol real (42 filas, todo plano, sin categorías; `99-profesor/moodle-operaciones/capturas/arbol-930-20261225.json`) y se aplicó la estructura con `configurar_calificador_930.py` —adaptación por importación de la herramienta verificada de DWES, sin copiarla—, verificando cada paso y guardando el árbol posterior como evidencia. **Decisiones docente (25/12):** escala **/10** (corregido el «sobre 100» del documento de configuración); **solo UD1–UD3**; **capstone de películas como ítem de UD3** (peso 40 dentro del bloque de tareas al crearse su tarea de Moodle; no se precrea el ítem); **peso 0** para seguimiento, recuperación y ampliación; pesos relativos UD1/UD2/UD3 = **100/150/150** (espejo de la proporción RA1:RA2 de Seneca, 25/37,5/37,5 %); Titanic I y II dentro del bloque de tareas de UD2; el cuestionario «numpy base + avanzado» pasa a los cuestionarios de UD1 («como todo NumPy»), por lo que UD2 queda solo con tareas al 100 %; los tres cuestionarios originales de UD1 iguales. **Estructura aplicada:** UD1 — prácticas 60 % (4 bloques de ejercicios a 15 %) + comparativa 20 % + cuestionarios 20 % (4 × 5 %) y diagnóstico a 0; UD2 — tareas 100 % (tareas 01–10 + Titanic I/II, 12 ítems a 25 % relativos) y los cuatro «Hazlo tú» a 0; UD3 — tareas 75 % (6 tareas a 10 % relativo) + cuestionarios 25 % (5 activos a 20 % relativo; UD3-03 oculto a 0). A peso 0 en la raíz: diagnóstico, 4 «Hazlo tú», UD3-03, Lab2 y Lab3 (recuperación) y «Selección vs PCA» (ampliación). Sin cambios en notas ni actividades; total del curso **informativo** (media ponderada; la nota oficial es la única de Séneca, media de todo — filosofía docente registrada: RA/CE para justificar y estructurar, no para calcular). **Pendientes:** idnumbers de los ítems (solo las categorías los llevan; asignar al tocar cada actividad); el cuestionario 05, sin publicar, se añadirá a `ud3-cuestionarios` cuando exista; el ítem del capstone se moverá a `ud3-tareas` con peso 40 al montarse la tarea de Moodle; calificadores de SBD y PIM_DW pendientes (tareas de bóveda).
- **Lab2 y Lab3 reorientados como actividad opcional de recuperación o mejora con ampliaciones, y FAQ de clustering/PCA (25/12, noche).** Decisión docente al retomar las ideas aplazadas el 21–22/12 («quedan para otro momento, sin decisiones»): los labs de creación de datasets quedan **subsumidos por el capstone** (la práctica de creación ya está cubierta por Lab1 y el cuaderno de vuelos/meteorología) y pasan a ser **actividad opcional para recuperar o mejorar**, con **acreditación CE fija**: quien entregue la actividad completa con la ampliación acredita los CE de RA2 que le falten (evidencia en la rúbrica de datasets y en la propia ampliación), **sin puntos extra sobre otras tareas**; para recuperar se hace individualmente. **Ampliaciones añadidas:** Lab2 (meteo) — apartado opcional «tipificar los días con clustering»: escalar variables, K-means eligiendo `k` por silueta (05k/17), interpretar los grupos por las medias y opción de usar el clúster como característica ajustada solo con entrenamiento; Lab3 (dataset propio) — apartado opcional «selección de variables o PCA»: selección si hay variable objetivo (05j, ampliación «Selección frente a PCA») o PCA descriptivo con criterio de varianza acumulada y lectura de cargas (05l/18). **Entornos propios:** Lab3 pasa de instrucciones exclusivas de Pixi a venv/conda/uv (como Lab1 el 23/11); Lab2 no tenía sección de entorno y se le añade una; la rúbrica de datasets pasa a «entorno declarado (Pixi, venv, conda o uv)» en el criterio 5 y en las recomendaciones. Plantillas de entrega con nota de realización individual en recuperación y apartados de ampliación (Lab2 §11, Lab3 §14). **FAQ docente nueva:** `99-profesor/FAQ_CLUSTERING_PCA.md` (silueta frente a ARI, sesgo globular, escalado previo, ruido, elección de `k`, PCA centra pero no escala, cuántas componentes, cargas, PCA dentro del pipeline, reconstrucción, clúster como característica y `predict` en DBSCAN/HDBSCAN), con las cifras de 17/18/05k/05l. **Pendiente:** **publicar los labs actualizados al alumnado** —decisión docente 25/12: cuando se republiquen será presentándolos como lo que son, **recuperación o subida de nota**, y se harán visibles **cuando sea el momento adecuado** (hoy ocultos en Moodle, recursos 498927 y 498929; regenerar los ZIP de Moodle al publicar)—; el `mi_dataset_custom.zip` antiguo de Lab3 queda como histórico local.
- [x] **Regeneración del ZIP exterior del kit con los scripts corregidos (23/12, sin commit ni push, sin abrir el dataset de test y sin reentrenar):** tras la revisión independiente, en `03-machine-learning/99-profesor/kit-movielens-aula/` se corrigió `pruebas_entrenar_movielens.py` (exclusiva propiedad del kit docente): el espionaje de apertura registraba vacuo porque interceptaba solo `builtins.open` mientras zipfile abre el fichero por `io.open`; ahora intercepta `io.open` y `builtins.open`, exige que se haya registrado alguna apertura y que toda ruta abierta sea el propio ZIP sintético (los descriptores internos de subprocess se contabilizan aparte), añade dos casos nuevos (etiqueta de test no numérica ignorada sin error y usuario con varias filas de entrenamiento y validación, con RMSE/MAE exactos del perfil agregado) y cada caso limpia su carpeta temporal (la versión anterior filtraba `mkdtemp`; eliminados también los tres restos de `fixture.zip` del 22/12 en `/tmp`). 36 pruebas superadas (exit 0, Linux), autoprueba incluida. **Guía (`GUIA-AULA.md`):** la referencia del ensayo decía 148 s sin cuadrar con `REFERENCIA-LINUX.json` (108,2 s); corregida a 108 s; la nota del 22/12 que decía que el ZIP aún llevaba copias antiguas se sustituye por la nota de regeneración del 23/12 y se añade la referencia de tiempos del modelo corregido (ajuste 159 s, validación 37 s, de `REFERENCIA-MODELO-LINUX.json`); el registro histórico de la referencia no conforme se mantiene. **ZIP exterior regenerado con cuidado, sin descargar ni tocar el dataset:** reconstrucción entrada a entrada desde el ZIP anterior copiando metadatos (fecha, compresión, atributos), reemplazando solo `Prueba MovieLens/entrenar_movielens.py`, `GUIA-AULA.md` y `REGISTRO-AULA.md` por las versiones corregidas de la carpeta y preservando byte a byte `ml-32m.zip` (SHA-256 interno `e4a686…d6ee`, el del dataset oficial GroupLens), `LEEME-GROUPLENS.txt`, `LISTA-PROVISIONAL-CAPSTONE.md` y `ensayo_movielens.py`. **Verificación:** `testzip` íntegro; hash SHA-256 de cada entrada preservada idéntico al del ZIP anterior; hash de cada reemplazo idéntico al fichero local correspondiente; scripts extraídos del paquete pasan autoprueba y las 36 pruebas sintéticas; comprobante `capstone-movielens-aula.zip.sha256` actualizado y verificado con `sha256sum -c`. Nuevo SHA-256 `2d242c71ba461e21f2b4717ca181062fdbed2c2f44efde3f0baf370aca11a4d2` (el anterior era `ac1cf338…80efb`); tamaño 238 990 482 bytes (antes 238 983 225). **Sin cambios** en `ensayo_movielens.py`, referencias JSON, registro de aula (ya al día del 22/12) ni lista provisional; no se añadieron ficheros nuevos al paquete (`pruebas_entrenar_movielens.py` sigue fuera del ZIP, en la carpeta); sin bóveda, commit ni push, y la edición en aula sigue pendiente del ensayo en un puesto Windows (recomendable, no bloqueante).
- [~] **Propuesta privada de evaluación del capstone (22–23/12), parcialmente aprobada:** el profesor aprobó los §§ 2.1–2.2 (23/12) y 2.3 (24/12) de `03-machine-learning/99-profesor/PROPUESTA-EVALUACION-CAPSTONE-PELICULAS.md`. La nota de la tarea suma los cinco criterios con máximos **2 + 3 + 3 + 1 + 1**, conservando decimales; las ampliaciones no realizadas aportan 0. Por uso indebido del test de regresión se fija primero el nivel de evaluación y reflexión con las demás evidencias, sin validar ese resultado ni bajar el nivel por el mismo fallo; después se aplica una sola deducción de hasta 0,5 si se detecta y explica, o hasta 1 si no se detecta o se presenta como válido, con mínimo 0 en el bloque. El enunciado y el README de la plantilla recogen el acuerdo, sin modificar los descriptores. **Clasificación (§ 2.3): resuelta el 24/12** como se detalla en el hallazgo correspondiente; la autoetiqueta quedó resuelta (§ 3) y el siguiente punto es la operativa de preguntas individuales post-entrega. Siguen sin aprobarse las demás propuestas: trazabilidad individual, tratamiento del cero o no entrega y coherencia de CE; las preguntas posteriores ya están decididas, pero no su canal, momento ni valor probatorio. La regla completa y la publicación siguen pendientes.
- [x] **Relevo docente del capstone para cambio de ordenador (23/12):** creado `03-machine-learning/99-profesor/RELEVO-CAPSTONE-PELICULAS.md`, documento docente privado (ignorado por Git, igual que la propuesta: no viaja por Git ni a ningún remoto), que recopila sin aprobar nada: estado de transporte sin afirmar sincronización, commit ni push (último commit local de `teacher` `55e242aa` con los cambios del 21–23/12 sin consolidar, incluido el renombrado del enunciado; sin `fetch` en el turno, estado de remotos sin afirmar); rama `teacher` y remoto docente frente a `origin` público (jamás publicar `99-profesor`, hoja, propuesta, kit); copia en disco **obsoleta al último control** (incidencia abierta del 25/11 en `../00-dia-a-dia/PROTOCOLO-SINCRONIZACION.md`, sin conciliar después: no usar el disco como transporte sin protocolo Unison manual); restricciones Syncthing de la bóveda (sin escribir en ella sin confirmar el intercambio, sigue sin registrar los acuerdos del 21–23/12); cronología de las decisiones finales contrastada (perfiles congelados obligatorios, progresivo adicional voluntario solo tras el congelado y sin puntos anunciados; reparto 8+1+1 con 2+3+3; preguntas individuales después de la entrega con canal y valor probatorio pendientes; fecha pospuesta a después de vacaciones; nombre del enunciado `ProyectoIntegrador_AnalisisValoracionesPeliculas.md`; rutas aprobadas); trabajos y evidencia; riesgo de autoetiqueta corregido en el kit con residuos LOO y 36 pruebas re-ejecutadas el 23/12 (exit 0); ZIP del kit vigente verificado por `sha256sum` y tamaño: `2d242c71ba461e21f2b4717ca181062fdbed2c2f44efde3f0baf370aca11a4d2`, 238 990 482 bytes, con advertencia expresa de no confundirlo con el ZIP obsoleto del 22/12 (`ac1cf338…80efb`, 238 983 225 bytes) ni con el `ml-32m.zip` oficial GroupLens (`e4a68655…d6ee`, 238 950 008 bytes, intacto dentro del paquete); test reservado ya abierto una sola vez en el ensayo no conforme y **no reutilizar para seleccionar ni ajustar**; datos reales temporales de `/tmp/opencode/` no garantizados, con obligación de verificar en el equipo destino; propuesta de evaluación privada no aprobada; y checklist mínima de verificación al llegar. Próximo paso concreto registrado: decidir la evaluación, sin imponer decisiones. Sin commit ni push; la edición de la bóveda y el transporte quedan supeditados a las verificaciones del documento.
- [x] **Verificación técnica de la plantilla (22/12, tarde):** las 13 pruebas sintéticas de `tests/` pasan en Linux (`Ran 13 tests ... OK`); los enlaces Markdown relativos de los seis archivos de la plantilla verifican sin enlaces rotos; la referencia del enunciado a `00-planificación/RA_CE-Programacion_IA.md`, líneas 15–22, corresponde a RA2 y sus CE c/d/e; las instrucciones del `README.md` (marcador `.complete`, comprobación de `train.csv`/`val.csv` en `paths`, aviso y apertura de test solo con `--final`, conservación del directorio parcial en error) coinciden con `src/movielens_split.py`. Sin commit ni push; los cambios del turno quedan pendientes de consolidación en casa.
- **Pendientes reales tras el saneamiento (22/12, tarde):** autorización de publicación y revisión docente completa (incluido el paso por un compañero), comprobación de los entregables con instrucciones ejecutables reales y evidencias archivables, preguntas adicionales del documento individual y eventual entrega adicional en Moodle, viabilidad técnica parcial —solo la mecánica de los pasos 4–7 se ensayó en Linux con datos reales; el ensayo no acredita conformidad metodológica por la autoetiqueta detectada en la fase B del flujo (`/tmp/opencode/pia-integral-20261222/flujo_integral.py`) y en el ajuste del kit (`entrenar_movielens.py`), y el test se abrió una vez en ese ensayo no conforme sin repetirse (22/12, tarde); la corrección LOO del ajuste de usuario quedó trasladada al kit (`entrenar_movielens.py`) y revalidada en validación el 22/12, noche (ver entrada «Corrección de autoetiqueta trasladada al kit docente»); el enfoque temporal de los agregados quedó decidido el 22/12, ver entrada «Perfiles: congelado obligatorio y progresivo adicional»: congelados como base obligatoria y la variante estrictamente anterior como recorrido adicional voluntario—, el recorrido completo (pasos 1–3 y 8), el ensayo en un puesto Windows (recomendable, no bloqueante) y la representatividad del aula—, creación y configuración del repositorio plantilla en GitHub (el cuestionario asociado y su peso quedaron decididos el 25/12). Las rutas, los contenidos de los tres documentos del análisis, el reparto `notebooks/`/`src/`, la modalidad de entrega y los descriptores de la rúbrica están acordados; no deben volver a listarse como pendientes. Bóveda sin tocar: no se ha confirmado el intercambio de Syncthing, por lo que sus vistas (`../00-dia-a-dia/`) siguen sin actualizar.

## Hallazgos a revisar — revisión del capstone (22/12)

**Advertencia de estado:** lo que sigue son **hallazgos a revisar, no hechos decididos ni contradicciones concluyentes**. Cada punto se contrastó antes de registrarlo con los textos actuales (enunciado borrador, protocolo, recorrido, guías de ampliación y entradas de esta hoja). Quedan pendientes de decisión docente: corregir texto, concretar regla o mantener como está. Ninguno altera los descriptores aprobados ni las reglas de evaluación ya acordadas; los acuerdos vigentes se conservan tal cual.

- **Diferencias de nota entre integrantes: falta mecanismo transparente.** El enunciado declara que personas de un mismo equipo pueden recibir notas diferentes y prevé revisión de evidencias por persona para cada CE sin presumir la aportación individual del producto compartido, pero no define cómo se individualiza la nota ni qué evidencias la determinan: el procedimiento de revisión individual por CE está pendiente. Revisar si hace falta una regla verificable y comunicable antes de publicar, o si basta con lo ya previsto (documento individual, trazabilidad y reflexión personal más revisión por CE).
- [x] **Doble descuento por uso indebido del test de regresión: resuelto (23/12).** Sin cambiar los descriptores aprobados, se fija el nivel con las demás evidencias y después se aplica una sola deducción, de hasta 0,5 o 1 según lo acordado, con mínimo de 0 en el bloque. Registrado en la etapa 7 del borrador; no se extiende al test de clasificación.
- **No verificabilidad física (Windows).** La viabilidad solo está probada físicamente en Linux; en Windows solo consta la comunicación del profesor del 21/12 de que funcionó en un puesto, sin JSON, tiempos ni memoria.
- [x] **Test de clasificación: resuelto (24/12).** Opcional para entregar la ampliación; solo se opta a 1/1 con nivel avanzado y evaluación válida en test. Sin test o con test inválido, máximo 0,75; se aplica la rúbrica a evidencias fiables y se reconoce la explicación del fallo como comprensión, sin validar métricas contaminadas, sin deducción adicional ni afectar regresión. Incorporado al enunciado y a `docs/ampliacion-clasificacion.md`; la operativa de autoetiqueta se resolvió después y el siguiente punto son las preguntas individuales post-entrega. Sin publicación ni apertura de test.
- [x] **Operativa de autoetiqueta resuelta (24/12):** valorar la detección y explicación dentro del criterio de problema, datos y preparación mediante sus descriptores y las demás evidencias, sin puntos fijos, aunque no se resuelva. Las métricas y comparaciones contaminadas no son evidencias válidas; se valoran las evidencias fiables y no se aplica deducción adicional por el mismo fallo. Incorporado al enunciado y a la propuesta privada, sin cambiar descriptores, clasificación ni test. Siguiente punto: concretar canal, momento y valor probatorio de las preguntas individuales post-entrega, ya decididas. Sin publicación ni apertura de test.
- **Perfiles progresivos llamados «ampliación» sin rúbrica ni puntos.** El acuerdo del 21/12 describe la actualización progresiva de perfiles como «ampliación opcional y escenario separado», pero el reparto acordado 8 + 1 + 1 solo puntúa clasificación y agrupamiento: la de perfiles progresivos no tiene rúbrica ni puntos, y el enunciado no la recoge como ampliación evaluable. Revisar si se mantiene como escenario opcional no puntuable —evitando la confusión con las dos ampliaciones puntuadas— o se define su tratamiento en la nota. **Actualización (22/12, decisión del profesor):** decisión final: perfiles congelados obligatorios como base común y perfiles progresivos como recorrido adicional voluntario, solo después de completar el congelado y con documentación expresa; sin puntos anunciados ni cambios en los criterios del trabajo obligatorio, y con la evaluación concreta pendiente de decisión. La consideración docente sobre un eventual reconocimiento discrecional a quien realice ambos no es decisión ni promesa y solo consta en esta hoja.
- **Ambigüedad de agregados de entrenamiento y temporalidad.** El enunciado pide ajustar «estadísticas, agregados y modelos» solo con entrenamiento y congelar perfiles, y exige justificar la disponibilidad temporal de cada variable; pero no precisa si los agregados de entrenamiento (p. ej., la media por película del paso 4) se calculan con todo el conjunto de entrenamiento —incluidas valoraciones posteriores a la que se predice dentro del propio entrenamiento— o solo con lo estrictamente anterior a cada predicción. La exigencia de autoetiqueta cubre la contribución de la fila propia, no esta diferencia. Revisar y fijar la regla o declarar expresamente la decisión acordada de congelar estadísticas de entrenamiento. **Actualización (22/12, decisión del profesor):** se declara expresamente la decisión en el enunciado y el protocolo: en el escenario obligatorio los perfiles y estadísticas se calculan con todo el conjunto de entrenamiento y quedan congelados, y esos agregados totales no equivalen a una simulación histórica fila a fila; la variante estrictamente anterior a cada predicción queda como recorrido adicional voluntario de perfiles progresivos, después de completar el congelado y con documentación expresa.
- **Viabilidad 32M y Windows sin prueba física completa.** La decisión docente del 21/12 da por válida la viabilidad del 32M sin nueva prueba en Windows; los ensayos registrados (partición 48,71 s; recorridos de ~146–148 s y ~67–80 MB RSS) son de Linux, no miden modelos más exigentes ni representan el aula. Revisar antes de publicar: ensayo en un puesto Windows y una estimación de coste del trabajo completo (recomendable, no bloqueante, según lo ya registrado).
- **Alcance de metadatos en clustering y definición de «sin historial».** La ampliación de agrupamiento dice «características construidas solo con valoraciones de entrenamiento», mientras el protocolo permite metadatos con disponibilidad temporal justificada: no está claro si `movies.csv` (géneros, año) puede entrar en el clustering. Además, «usuario (o película) sin historial de entrenamiento» se usa de forma consistente en enunciado, protocolo y recorrido, pero no se define explícitamente en ningún texto (¿ausencia total de valoraciones en el conjunto de entrenamiento a la fecha del corte?). Revisar ambos términos y, si procede, precisarlos.

**Pendientes operativos añadidos (no son hallazgos):**

- [ ] **Limpiar cachés antes de empaquetar o crear el repositorio plantilla:** `plantilla-capstone` contiene en disco `src/__pycache__/` y `tests/__pycache__/` (excluidos por `.gitignore`, pero presentes localmente). Borrarlos antes de empaquetar el ZIP para el aula o de crear el repositorio plantilla en GitHub, y comprobar que el paquete no arrastra datos, salidas ni cachés.
- [x] **Revisar las referencias internas docentes antes de distribuir:** resuelto el caso principal el 22/12, tarde: la remisión a `00-planificación/RA_CE-Programacion_IA.md` del borrador del enunciado se retiró (trazabilidad registrada en la entrada «Referencias docentes internas revisadas»), conservando el contenido evaluativo. Queda para la pasada de publicación retirar o reformular las cabeceras de estado («Borrador para revisión docente», nota de previsión docente), junto con la autorización de distribución.

## Taller transversal de IA — 18/12/2026

- [x] **PIA · preparación y ensayo técnico (21/12/2026):** [guion docente de 90 min](03-machine-learning/99-profesor/20-GUION_PILOTO_IA_TICKETS.md) y [material de tickets](03-machine-learning/03-practicas/taller-ia-tickets/ACTIVIDAD.md), con CSV sintético reproducible, cuaderno base, bitácora y preguntas individuales escritas. Vuelo es solo recordatorio. Ensayado en `ud3` desde carpeta plana: 768 filas, 72 h de maduración, F1 0,504 sin fuga y 0,848 al añadir la valoración posterior al cierre en una copia de prueba. Sin fecha de aula, publicación al alumnado ni calificación.
- **Cierre individual ampliado (21/12):** pregunta explícita sobre por qué rechazar el modelo con F1 0,848 al abrir los tickets y dónde se comprobó la disponibilidad de la valoración; incorporada a la ficha y al guion.
- [ ] **PIA · siguiente paso:** revisión docente y decisión de fecha y canal de distribución. El material preparado no cambia el avance confirmado de PCA, clustering y Digits.
- [ ] **Adaptaciones acordadas (18/12/2026, profesor):** concretar ejercicio y comprobación en SBD (repetición de un delta) y DWES (contrato del alta del catálogo PHP), según el [relevo del 19/12](03-machine-learning/99-profesor/relevo-talleres-ia-2026-12-19.md). Ciclo común: decisión inicial sin IA → delegación acotada → verificación reproducible → transferencia individual sin IA.

## Seguimiento inmediato SBD → PIA — 01/12/2026

- **Relevo PIA, 16/12:** teoría de PCA y clustering vista; modificaciones de los cuadernos 17 y 18 encargadas, finalización por comprobar. Digits: siete entregas comunicadas por el profesor y cuestionario 09 abierto según su confirmación. Ampliación opcional Wine publicada en GitHub del alumnado (`2f3751c0`); capstone de Películas revisado en el repositorio docente (`5d2d28b1`), no abierto en Moodle. Al retomar, revisar las modificaciones y el avance en Digits; para el capstone, revisar plantillas y cerrar evaluación y entrega antes de publicarlo.

- **PCA y clustering — avance confirmado el 16/12:** se vio la teoría y se encargaron las modificaciones previstas en los cuadernos 17 y 18. Pendiente comprobar el avance del alumnado, sin dar las modificaciones por completadas.
- **Digits — avance comunicado el 16/12:** se planteó la tarea «Agrupar miniaturas para preparar una revisión visual», basada en `load_digits()` y documentada en `03-machine-learning/03-practicas/clustering-digits/`. No constan ejecución, entregas ni un nuevo cotejo de visibilidad en Moodle.
- **Cuestionario 09 «Clustering con Digits» (16/12):** el profesor confirma que lo abrió en Moodle (`517829`). Las preguntas se refieren al trabajo de la tarea de Digits. Esta confirmación sustituye el estado histórico de «oculto» del 9/12 para el cuestionario; no acredita intentos, entregas ni cambios de visibilidad en otros recursos.
- **Ampliación opcional (16/12):** el profesor comunica siete entregas de Digits. Para quienes han terminado, publicada «Selección frente a PCA» en GitHub del alumnado (`2f3751c0`), individual, 25–30 minutos y sin nota ni envío a Moodle. Se ejecutaron en `ud2` el cuaderno 18 y las tres variantes de referencia de la ampliación; queda que el alumnado haga la comparación.
- **Convención de tareas nuevas (profesor, 16/12):** `nombre_tarea.md` para el enunciado (no `README.md`), `entregable_nombre_tarea.md` para los entregables y `rubrica_nombre_tarea.md` para la rúbrica y los RA/CE. Primera aplicación en `03-machine-learning/03-practicas/seleccion-vs-pca-wine/`.
- **Capstone Películas — revisión preparada el 16/12:** enunciado, entregable y rúbrica separados en `03-machine-learning/03-practicas/midterm-capstone/Peliculas/`. Permite snapshot docente o dataset propio validado; añade clustering, selección frente a PCA, lista corta PyCaret y comprobación de dos finalistas antes de un único test. Antes de abrirlo al alumnado: validar ponderaciones (rúbricas históricas incompatibles) y fecha, concretar el documento individual y revisar las plantillas existentes con el recorrido nuevo. La modalidad y el canal del enlace quedaron acordados el 22/12; no abierto en Moodle.

- **Sesión del 9/12 impartida:** el profesor confirma que se trabajó la tarea de selección de modelos con Wine y que parte del alumnado aún debe terminarla. No constan el número de personas ni los apartados pendientes. Siguiente paso: comprobar las entregas pendientes, sin repetir la sesión con todo el grupo.
- **14/12, sesión ocupada y aplazamiento:** franja de PIA del lunes 14/12 ocupada por un hackathon de David (externo, no actividad de PIA); no se impartieron PCA/clustering en esa franja; pasan al martes 15/12 por la tarde. Cierre técnico confirmado por el profesor en la noche del 14 al 15: Unison actualizado y Syncthing sincronizado.
- **Publicación de alumnado 15/12 (`61f0e863`, `origin/main`):** versión docente de 13 materiales ya presentes en el repo público (05j y cuaderno 16 de Wine con la ampliación de eliminación sucesiva, 05f, índices de UD3, `docs/unidades/ud03` y `ud10`, notebooks de pandas/pyarrow, seaborn-Spotify y Altair, comparativa de motores Titanic y cuDF en Colab), con los cuadernos en limpio y `mkdocs build --strict` correcto.
- **Correcciones tras esa publicación:** excluido inicialmente `13_houseprices_seaborn.ipynb` por una ruta absoluta local en su celda de datos; restaurada la ruta relativa `DATA_DIR / "house_prices"` en docente (`bd09038b`, `teacher/main`) y publicada en limpio. Retirados además los enlaces públicos a materiales aún no publicados (05e, cuaderno 10 de Ames y 05i) y restauradas las líneas de Recursos de `ud03`/`ud10` (commit de alumnado `b23cc9e3`, `origin/main`).

- **Cotejo 9/12 en Moodle, fase PIA (511270):** 17 envíos de 20 participantes, los 17 pendientes de calificar. No se abrieron entregas ni se comprobó su contenido. No repetir el cuaderno 15 con todo el grupo.
- [x] **Sesión 9/12 (120 min), preparada localmente:** selección de modelos con Wine. Guion `03-machine-learning/99-profesor/17-GUION_SELECCION_MODELOS_WINE.md`: 15 min de explicación y 15 min de lectura con `03-machine-learning/01-teoria/05j-seleccion-modelos-wine.md`; 90 min con `03-machine-learning/04-evaluacion/08-tarea-seleccion-modelos-wine.md` y cuaderno 16. Cuaderno probado sin red, incluida la variante `N_ITER` de 6 a 3; fuente sin salidas y render comprobado. Cuestionario 07 local e independiente, para después de la tarea.
- [x] **Moodle 930, UD3 (9/12):** creado [UD3-07: Selección de modelos con Wine](https://educacionadistancia.juntadeandalucia.es/centros/cadiz/mod/quiz/view.php?id=518711), oculto desde el primer guardado. Verificadas las cinco preguntas importadas del GIFT y añadidas al cuestionario, el máximo de 10 y la visibilidad oculta en el curso.
- [x] **Wine en Moodle (9/12):** cuestionario 07 mostrado al alumnado; visibilidad comprobada tras recargar el curso. El profesor confirma que publicó los demás materiales. No se modificó Titanic.
- [x] **Ampliación opcional de Wine (9/12):** eliminación sucesiva en la guía 05j y el cuaderno 16, ejecutado con `ud2`: 6, 3 y 2 candidatos con recursos de 35, 70 y 140 muestras, respectivamente; 55 ajustes de validación, sin contar el reajuste y sin usar la reserva en la ampliación. Incluye referencias a búsquedas externas sin dependencias nuevas. No se modificaron la tarea ni el cuestionario, ni se sustituyeron los archivos en Moodle.
- [ ] **Primero, cerrar la búsqueda de hiperparámetros (acordado con el profesor, 9/12):** preparar una ampliación GPU opcional para la guía 05j y el cuaderno 16. Cotejar qué modelos, pipelines, búsquedas y métricas funcionan con las versiones de cuML/RAPIDS del aula, probar en una GPU real y distinguir lo que debe permanecer en CPU. Mantener el recorrido CPU y la reserva final sin cambios.
- [x] **Lectura previa GPU:** publicada en GitHub del alumnado (`77f8dee2`), `00-recursos-comunes/guia_instalacion_cuda.md`. Solo comprobaciones antes de clase, sin instalar nada; rutas Windows/WSL2 y Linux. Sintaxis de la prueba cuDF/cuML comprobada, sin ejecución en GPU.
- [x] **Martes 15/12 por la tarde:** impartir PCA y clustering en UD3. **Confirmado el 16/12:** se vio la teoría (fecha de aula no indicada) y se encargaron modificaciones de los cuadernos 17 y 18; finalización por comprobar. La previsión del lunes 14/12 (15:30–18:30, clustering + GPU) quedó desplazada: esa franja quedó ocupada por un hackathon de David (externo, no actividad de PIA) y no se impartieron PCA/clustering. Precauciones GPU que siguen aplicando: antes de clase, ensayar en un puesto Windows del aula con los permisos del alumnado si procede; contrastar el recorrido para portátiles Linux por separado; comprobar GPU y controlador antes de reinstalar nada, validar CUDA Toolkit/runtime y ejecutar la prueba mínima de la guía. Si el aula no está lista, continuar clustering en CPU. Según confirmación del profesor el 16/12, la teoría se vio (fecha de aula no indicada); quedan las modificaciones encargadas y su finalización por comprobar.
- [ ] **Después de cerrar hiperparámetros:** preparar detección de anomalías y aprendizaje semisupervisado como dos bloques independientes. Sin fecha ni avance de aula atribuido.
- [ ] **Comparativas de modelos (acordado el 9/12, sin fecha):** preparar 10 clasificadores (incluido k-NN), 10 regresores y una selección amplia de algoritmos de clustering, aprovechando el cuaderno 17 existente. Para cada uno, explicar cuándo conviene, qué supuestos tiene y cuándo descartarlo; comparar con el mismo protocolo dentro de cada problema, sin convertir la tabla en un ranking universal. No se empieza hoy ni se añade a la sesión del lunes 14/12.
- [ ] **ACORDADO (15/12/2026, profesor) — Ampliar el no supervisado para el curso que viene (2027-28):** preparar un bloque algo mayor que el actual PCA + clustering. Primero, un mapa por familias —clustering, reducción de dimensionalidad/representación, densidad y anomalías, reglas de asociación y tópicos/estructura latente— con ejemplitos pequeños por familia; ampliar en profundidad más adelante. Sin empezar ahora: no altera la sesión de PCA/clustering del 15/12 ni los pendientes ya anotados de detección de anomalías y aprendizaje semisupervisado arriba.
- [x] **GitHub del alumnado (9/12, `5e6c8bf2`):** publicadas las lecturas 05j–05l, los cuadernos 16–18 y el enunciado y cuaderno de Digits. Verificados `origin/main`, `mkdocs build --strict` y los cuatro cuadernos de la copia pública. Guiones, GIFT y borrador de tarea Wine solo en el repositorio docente.
- [x] **Continuación UD3 preparada (09/12):** dos sesiones independientes de clustering y PCA. Guiones `03-machine-learning/99-profesor/18-GUION_CLUSTERING.md` y `03-machine-learning/99-profesor/19-GUION_PCA.md`; cada una con lectura amplia y cuaderno con notas breves junto a las celdas.
- [x] **Moodle 930, UD3 (9/12):** carpeta «Clustering y PCA — guías y cuadernos» (`517827`), tarea Digits (`517828`) y cuestionario 09 (`517829`), ocultos desde el primer guardado y con visibilidad verificada. Seis archivos cotejados por SHA-256. Tarea y cuestionario sobre 10, sin fechas ni límite de tiempo; diez preguntas del GIFT en la categoría `159621`. No se tocaron actividades ni pesos existentes. Mostrar al alumnado solo cuando se decida.
- [x] **Comparativa de clustering:** `03-machine-learning/02-ejemplos/17-clustering-comparativa.ipynb` y `03-machine-learning/01-teoria/05k-clustering.md`. Once métodos de agrupación de scikit-learn y GaussianMixture sobre los mismos 334 puntos; dos ejemplos de biclustering aparte. Probado sin red en `ud2`; tabla con cobertura y ARI sobre un conjunto común de puntos. Rutas cuML documentadas y ejemplos comentados; sin prueba GPU.
- [x] **Silueta y ARI explicados en clustering (15/12/2026):** la guía `05k-clustering.md` (§6.1–6.3, sin renumerar §§1–10) y el cuaderno 17 (§10, antes de la tabla; §10 bis con el cálculo de ambas métricas) ahora definen silueta y ARI —qué pregunta responde cada una, quién necesita etiquetas, fórmula e interpretación— y conectan con los tres avisos de lectura y el contraste KMeans (0,482 / 0,248) frente a DBSCAN (0,329 / 1,000). El cuaderno incluye los gráficos de silueta punto a punto de los doce métodos (small multiples 4×3, solo puntos asignados, dibujados a mano con `silhouette_samples` + matplotlib: en sklearn 1.9.1 no hay función de dibujo verificada, Context7 consultado). Verificación: cuaderno ejecutado completo en copia temporal con el kernel `pia-ud2` (entorno `ud2`, sklearn 1.9.1), sin errores y con la tabla de referencia intacta (KMeans 0,482/0,248; DBSCAN 0,329/1,000; AffinityPropagation 3 grupos; métodos de densidad con `−1` excluidos de la silueta); `nbformat` válido, fuente sin salidas y render HTML comprobado. Material preparado, **no impartido**; sin cambios de datos, constantes ni cifras.
- [x] **Elegir k por silueta media en clustering (15/12/2026):** la guía `05k-clustering.md` (§6.4 nuevo, tras §6.3 y antes de §7, sin renumerar §§7–10) y el cuaderno 17 (§10 bis, mini-sección nueva tras los gráficos de silueta y su lectura, sin renumerar §11–§14) ahora enseñan el procedimiento completo sin etiquetas para elegir k en un método con-k: pasos 1–4 (mismo método/datos/escalado, `s̄(k)` por k, curva frente a k, `k* = argmax s̄(k)`), lectura explícita de los dos gráficos (perfiles por método —remisión breve a §6.3/celda «Cómo leer un panel»— y curva silueta-media–k: ejes, subida, pico, caída, plataforma y pico plano) y los avisos conectados con los tres de la §7 y el contraste KMeans/DBSCAN (k=1 sin silueta, sesgo a grupos compactos/convexos y k pequeños, ruido `−1` con conjuntos distintos por k, no aplica a métodos sin k, comprobar el k* mirando los grupos y con otro criterio). Demo del cuaderno: bucle `KMeans(n_init=10, random_state=SEED)` k=2..8 sobre `make_blobs` (300 puntos, 3 centros, `cluster_std=1.0`, semilla 42 del cuaderno; Context7 consultado y contrastado con `ud2`, sklearn 1.9.1), sin usar las etiquetas para elegir (ARI en k* solo como comprobación final). Verificación ejecutada: cuaderno completo en copia temporal con el kernel `pia-ud2` sin red y sin errores, tabla de §10 intacta (KMeans 0,482/0,248; DBSCAN 0,329/1,000; HDBSCAN 0,327/0,975; Spectral 0,333/0,987), `argmax` calculado en k=3 (siluetas 0,705/0,848/0,664/0,490/0,517/0,358/0,363; ARI de comprobación en k* = 1,000), gráfico nuevo generado solo en la copia ejecutada, `nbformat` válido y fuente sin salidas (`outputs == []`, `execution_count` None). Sin cambios en datos, constantes, métodos ni cifras del experimento de las lunas. Material preparado, **no impartido**; no cambia el estado de la sesión del 15/12.
- [x] **Tarea Digits y cuestionario 09 preparados:** `03-machine-learning/03-practicas/clustering-digits/` y `03-machine-learning/04-evaluacion/09-clustering-digits.gift`. Cuaderno ejecutado sin red en `ud2`, incluidos cambio `eps=12→16` y auditoría opcional; fuente limpia. Diez preguntas vinculadas a secciones concretas, tres a la variante. GIFT solo docente.
- [x] **PCA con Wine preparado:** lectura `03-machine-learning/01-teoria/05l-pca-wine.md`, cuaderno `03-machine-learning/02-ejemplos/18-pca-wine.ipynb` y guion independiente 19. Ejecución completa sin red en `ud2`; `nbformat` y HTML comprobados, fuente sin salidas. Las dos primeras componentes escaladas explican el 55,41 % de la varianza; 95 % requiere 10 y 90 % requiere 8. El anexo predictivo es opcional, con escalado y PCA dentro del pipeline y sin evaluar en test.
- [x] **Huecos conceptuales de PCA completados (15/12/2026, decisión del profesor):** fórmulas solo en un **apéndice opcional** al final de la guía 05l (sin demostraciones; el cuerpo va en palabras y ejemplos numéricos simples). Guía: §2 «PCA centra siempre pero NO escala», §3 definiciones de componente/varianza explicada/acumulada/cargas/scores, ortogonalidad ampliada y máximo min(n−1, p)=min(177,13)=13, §4 remite a los loadings escalados del cuaderno, §5 nombra *scree plot*/codo/Kaiser (autovalor > 1: en Wine daría 3, con cautela) y la regla del menor *k*. Cuaderno 18 (fuente sin salidas, sin cambiar datos/constantes/métodos/resultados): glosa SVD, frase del `ratio_` antes de leerlo, `explained_variance_[:3]` (4,7324/2,5111/1,4542) con comprobación ratio = absolutos/suma, nota centrar≠escalar, `coords_vino` etiquetado como scores/proyecciones, **§7 bis** con tabla de loadings escalados ordenada por |PC1| e interpretación con valores reales (PC1: `flavanoids` 0,4229, `total_phenols` 0,3947, `od280/od315_of_diluted_wines` 0,3762; PC2: `color_intensity` 0,5300, `alcohol` 0,4837, `proline` 0,3649), gráfico etiquetado «scree + acumulada» con la regla del menor *k*, y reconstrucción en §6 (`inverse_transform`, MSE 0,4459/0,0798/0,0383/0,0000 para *k* = 2/8/10/13). Guion 19: checklist verbal inicial y remisión al apéndice. Verificación: cuaderno completo ejecutado en copia temporal con el kernel `pia-ud2` (sklearn 1.9.1, Context7 consultado y contrastado con el entorno), sin errores y con todas las cifras de referencia intactas (178×13, 59/71/48, correlación 0,865, PC1 crudo 99,81 %/proline 0,9998, escalado 36,20 % y 55,41 %, 95 %→10/0,9617, anexo CV 0,9865±0,0167 / 0,9726±0,0252 / 0,9865±0,0167); `nbformat` válido, fuente sin salidas, render HTML comprobado. Material preparado, **no impartido**: el estado de la sesión del 15/12 (línea «Martes 15/12 por la tarde») no cambia con esta tarea.

- **Moodle:** publicadas, visibles y verificadas las tareas Titanic SBD UD02 `511271` y PIA UD03 `511270`: entrega 02/12 de 15:30 a 17:30 peninsular, sobre 10, hoja sin conexión, rúbricas y `entrega.md`; PIA adjunta el cuaderno 15. El cuestionario 05 es independiente y no se publicó en esta operación; sus demás estados comprobados no cambian.
- **Próximo paso, aún no impartido:** el miércoles 02/12, SBD dedica una hora a bucket privado, subida y descarga del CSV y comprobación SHA-256; en PIA se reutiliza el CSV en el cuaderno 15 para preprocesado, pipeline y modelo. AWS es la vía principal; si falla, continuar en PIA con la copia de respaldo verificada.
- **Pendientes de SBD:** simulación HDFS y Parquet; Boto3 es opcional.
- **Candidato local:** RustFS 1.0.7 reemplaza a MinIO como candidato, no como requisito. En manwe se validaron Docker y API S3: bucket, PUT/GET Titanic con SHA-256 coincidente y acceso anónimo 403; salud de consola OK. No se probó la interfaz ni el puesto de aula y no está desplegado.

## Recogida de entregas Moodle — 23/11/2026

- **29/12 · Auditoría UD2 01–06 preparada en copia.** Cotejadas 113 propuestas con los seis enunciados y rúbricas, las justificaciones, las hojas offline y los originales (113 huellas comprobadas, 0 descuadres y 7 filas sin archivo); contraste directo de celdas en una muestra de 26. **104 listas para validación docente ordinaria y 9 para revisión manual; ninguna validada.** Resumen y registro privado: `02-tratamiento-datos/99-profesor/correcciones/auditoria-local-2026-12-29/`. Sin ejecutar entregas, acceder a Moodle, descargar, publicar ni modificar originales. Los nueve casos incluyen cuatro posibles excepciones de plazo y cinco decisiones de rúbrica o evidencia.

- **Inventario de correcciones locales (28/12; retomar a la vuelta por indicación del profesor).** Comprobadas 22 tareas con capturas locales (5 UD1, 16 UD2 y 1 UD3); sin entrar en Moodle, descargar, corregir ni cambiar calificaciones. **UD1:** el CSV consolidado `01-fundamentos-python/99-profesor/00-entregas-y-correcciones/RESUMEN_PROPUESTAS_UD1_2026-11-08.csv` registra 38 notas ya publicadas en esa copia (19 Básico y 19 POO), y 58 propuestas sin validar: 19 NumPy, 19 EDA NumPy, 18 Comparativa y dos revisiones puntuales (una Básico y una POO). **UD2, tareas 01–10:** `02-tratamiento-datos/99-profesor/correcciones/tarea-*/revision-local-*/RESULTADOS.md`, 176 propuestas sin validar: 113 de 01–06 y 63 provisionales de 07–10, con novedades de entrega históricamente detectadas que habrá que cotejar. **Siete tareas con captura y sin corrección localizada en sus carpetas:** cuatro «Hazlo tú» (76 filas con archivos), Titanic I y II (29) y Primer clasificador (2), total 107 filas; aclarar atribución de equipo en Titanic II. LFM3 seleccionó el inventario en CPU (0 VRAM); Jev contrastó los estados agregados sin recibir identificadores ni entregas. **Reanudación:** empezar por validar las 113 propuestas de 01–06 sobre lo disponible, sin publicar; tratar las siete tareas descargadas y las 58 propuestas de UD1; separar el refresco de 07–10 y cualquier descarga restante para otra sesión autorizada.

- [x] **UD1:** comparadas las hojas offline actuales con las del 08–09/11. **No hay entregas nuevas** de las cinco tareas; solo cambian los contadores de retraso de quien no entrega y los comentarios de feedback publicados en EDA. Hojas nuevas en `01-fundamentos-python/99-profesor/00-entregas-y-correcciones/*/originales/consulta-20261123/`.
- [x] **UD2 y UD3:** descargadas las 17 tareas con entregas que no tenían captura local (16 de UD2 y «Primer clasificador: Titanic» de UD3), con **308 archivos originales** además de las hojas e inventarios. Cada tarea tiene su carpeta `99-profesor/correcciones/<tarea>/` con `originales/hoja-actual-20261123.csv` y `capturas-moodle/<marca-UTC>/`, todo verificado por SHA-256. No se ha extraído ni ejecutado código del alumnado. Caso especial: una entrega de los seguimientos venía agrupada en cuatro carpetas y Moodle solo mostraba «12 archivos»; se descargó aparte y se completó su inventario (26 → 38 archivos en esa tarea).
- [x] **Hojas de calificación offline activadas:** faltaban en Tarea 02 (`460885`), Tarea 03 (`460887`), Tarea 04 (`460890`) y Tarea 06 (`491507`). Se activaron replicando el formulario completo y cambiando solo `assignfeedback_offline_enabled`; verificado antes/después que no cambian fechas, nota máxima, visibilidad ni tipo de envío, y sin enviar aviso de actualización de contenido. Evidencias en `02-tratamiento-datos/99-profesor/correcciones/<tarea>/evidencias/`. Tras activarlas se descargaron sus hojas y originales.
- [x] **Resumen de entregas:** `02-tratamiento-datos/99-profesor/correcciones/RESUMEN_ENTREGAS_2026-11-23.md` y `03-machine-learning/99-profesor/correcciones/RESUMEN_ENTREGAS_2026-11-23.md`, con entregas, fechas, retrasos, archivos, escala y ausencias por tarea.
- [x] **Tarea 06 (`491507`):** máximo cambiado de **100 a 10**, sin enviar aviso de contenido. Verificados el importador y la nueva hoja offline, con 20 filas sin nota. Se conservan ambas hojas y la evidencia antes/después. Criterio docente: máximo 10 para calificaciones numéricas.
- [ ] **Escalas de seguimiento:** «Hazlo tú — pandas» (`454552`) usa IN/SU/BI/NT/SB y «Hazlo tú — seaborn» (`470527`) usa No apto/Apto. Sin cambios en estas actividades; confirmar criterio antes de corregirlas.
- [x] **Entregas en equipo:** detectadas por archivos idénticos. Titanic II: cinco personas comparten el ZIP de DuckDB y tres el material de cuDF; la ficha de DuckDB **no declara integrantes** y la de Polars sí, e incluye a una persona sin entrega individual. También hay archivos compartidos en «Hazlo tú — matplotlib» y Titanic I. Documentado en `02-tratamiento-datos/99-profesor/correcciones/NOTAS_ENTREGAS_EQUIPO_2026-11-23.md`. No se atribuyen entregas de equipo sin confirmar.
- [x] **Tarea 01, corrección local:** 20 propuestas pendientes de validación en `02-tratamiento-datos/99-profesor/correcciones/tarea-01-conocer-los-datos/revision-local-2026-11-23/RESULTADOS.md`; verificados el cruce de originales y los cálculos, incluidas dos penalizaciones por retraso. No se ha ejecutado código del alumnado.
- [x] **Tarea 02, corrección local:** 19 propuestas pendientes de validación y una ausencia sin calificar. Se aceptan ambas lecturas razonables del umbral de pases y no penaliza el test erróneo de la media de amarillas; detalle privado en `02-tratamiento-datos/99-profesor/correcciones/tarea-02-filtrar-y-ordenar/revision-local-2026-11-23/RESULTADOS.md`.
- [x] **Tarea 03, corrección local:** 19 propuestas pendientes de validación y una ausencia sin calificar. El CSV docente está versionado también en `origin/main`; `NA` significa Norteamérica y la carga predeterminada pierde 23 países al agrupar. Se valoró esa incidencia una sola vez. Detalle privado en `02-tratamiento-datos/99-profesor/correcciones/tarea-03-agrupamiento/revision-local-2026-11-23/RESULTADOS.md`.
- [x] **Tarea 04, corrección local:** 19 propuestas pendientes de validación y una ausencia sin calificar. Se aceptan equivalentes de `apply`, `map` y asignación directa cuando cumplen el enunciado. Detalle privado en `02-tratamiento-datos/99-profesor/correcciones/tarea-04-apply/revision-local-2026-11-23/RESULTADOS.md`.
- [x] **Tarea 05 (Unir datos), corrección local:** 19 propuestas verificadas y una ausencia sin calificar. Hay una entrega con la plantilla sin resolver, pendiente de confirmar con el docente. Detalle privado en `02-tratamiento-datos/99-profesor/correcciones/tarea-05-merge/revision-local-2026-11-23/RESULTADOS.md`.
- [ ] **Tarea 07 (Visualización):** 16 propuestas provisionales sobre la captura del 23/11, en `02-tratamiento-datos/99-profesor/correcciones/tarea-07-visualizacion/revision-local-2026-11-24/RESULTADOS.md`. El último cotejo mostraba 17 envíos: recuperar el adicional y verificar posibles cambios de versión antes de cerrar. Cuatro filas de la captura sin nota.
- [ ] **Tarea 08 (Creación de datos):** 16 propuestas provisionales sobre la captura del 23/11, en `02-tratamiento-datos/99-profesor/correcciones/tarea-08-creando-datos/revision-local-2026-11-24/RESULTADOS.md`. Falta el envío adicional que mostraba Moodle, cotejar cambios y validar; las filas sin archivo no se califican.
- [x] **Feedback común de Tareas 01–10:** `FALLOS_FRECUENTES.md` junto al informe de cada tarea, con error, explicación y solución. Sin datos individuales ni publicación. Repetir el formato en las próximas correcciones.
- [ ] **Tarea 09 (Series temporales):** 16 propuestas provisionales en `02-tratamiento-datos/99-profesor/correcciones/tarea-09-series-temporales/revision-local-2026-11-24/RESULTADOS.md`. Falta descargar el envío adicional y cotejar cambios; cuatro filas de la captura sin nota.
- [ ] **Tarea 10 (Borrado e indexado):** 15 propuestas provisionales en `02-tratamiento-datos/99-profesor/correcciones/tarea-10-borrado-indexado/revision-local-2026-11-25/RESULTADOS.md`. El último cotejo mostraba 16 envíos. Las cinco filas sin archivo en la captura siguen sin nota.
- [ ] **UD2 07–10:** 63 propuestas provisionales, aplazadas hasta un cotejo de las capturas con Moodle expresamente autorizado. Las descargas quedan para otro turno. No publicar sin validación y autorización expresa.
- [ ] **Siete tareas sin informe localizado:** 107 filas con archivos, recuento ratificado el 29/12. Pendiente corregir las copias disponibles. **Titanic II:** 13 adjuntos, 6 archivos únicos; se puede valorar el material idéntico una vez, pero el docente debe confirmar equipos antes de atribuir notas.
- [ ] **UD1:** recuento local ratificado el 29/12: revisar 58 propuestas sin validar y concretar la rúbrica de NumPy/EDA. Conservar separadas las 38 notas que constan como publicadas en la copia.


## Moodle y seguimiento RA/CE — orden aprobado el 30/11

1. Cotejar en solo lectura el curso PIA 930: inventariar tareas antiguas y recientes y distinguir entregas nuevas, modificadas y sin base fiable. Separar actividades reales, previstas pero ausentes y sobrevenidas.
2. Conservar en la hoja docente el catálogo de actividades, el registro de notas originales y las pestañas de seguimiento y resumen RA/CE. Para identificar lo que evalúa cada actividad, usar los RA/CE del enunciado; si faltan, usar el RA completo de la unidad cuando sea inequívoco y marcar el origen. No repartir automáticamente la nota global entre los CE.
3. Configurar y verificar el calificador real en Moodle, respetando notas existentes, máximos y escalas; no duplicar ítems automáticos. No configurar competencias, resultados ni ítems por RA/CE. El total de Moodle es informativo y no sustituye a Séneca.
4. Exportar las notas reales de tareas y cuestionarios y volcarlas en la hoja privada, conservando las notas originales y distinguiendo cero de ausencia de calificación.

Cierre del 30/11: cotejo de entregas realizado en solo lectura y máximos comprobados. No volver a abrir Moodle hoy. Retomar el 1/12 por las categorías y ponderaciones; exportar y volcar las notas solo después de verificar el calificador. Plan local en `99-profesor/seguimiento/PLAN_CALIFICADOR_PIA.md`; el reparto interno de cuestionarios de UD1 sigue como propuesta.

- **Cotejo del 30/11:** acceso al curso 930 operativo. Localizadas 24 tareas y 9 cuestionarios. En 22 tareas comparables, 39 entregas nuevas respecto a las hojas locales, repartidas en 12 tareas; ninguna fecha de entrega previa cambió. UD1 sin novedades; UD2 aporta 25 entregas y Primer clasificador de UD3, 14. Sin captura previa: Lab1 Películas, 1 envío (2 archivos), y Cuadernos 10–13, 2 envíos (2 archivos). Pendiente aclarar el conteo de adjuntos de Entornos Python (las fechas cotejadas coinciden). No se han descargado archivos de entregas ni volcado notas.
- **Hoja RA/CE (paso 2):** plantilla privada en `99-profesor/seguimiento/seguimiento-ra-ce-pia-2026-2027.xlsx`, ignorada por Git, con 33 actividades y sin notas reales. El profesor confirma que se conservan las siete pestañas, incluido el seguimiento por CE y el resumen por RA; no trasladar esta estructura a Moodle. Antes de cambiar el calificador, cotejar ítems, máximos, escalas y visibilidad reales.
- [x] **Máximos de Moodle (30/11):** las 22 tareas numéricas y cinco cuestionarios ya tenían máximo 10. Los cuatro cuestionarios de UD3 (499029–499033, excepto 499032) pasaron de 0 a 10; se reabrió cada formulario y se verificaron máximo, preguntas y visibilidad sin cambios. Pandas y Seaborn conservan sus escalas. No se editaron calificaciones individuales ni se configuraron ponderaciones.
- **Matrícula:** cruzar Moodle con el listado oficial de PIA en Séneca antes de cerrar alumnado de la hoja. El profesor confirma dos bajas y dos incorporaciones a las 2 y 3 semanas: no usar falta de entregas iniciales como señal de matrícula incorrecta ni como cero.
- **Calificador (paso 3; auditoría en solo lectura):** cotejar categorías, ítems, agregación, pesos, máximos, escalas y visibilidad. El profesor aprueba el reparto propuesto de UD1 (15 % para cada una de las cuatro tareas de Python/POO/NumPy/EDA, 20 % Comparativa, 20 % Cuestionario de Fundamentos), con la salvedad de que todos los cuestionarios son evaluables y deben puntuar sobre 10; máximo y peso se deciden por separado, por lo que falta encajar los demás cuestionarios en el reparto. Poner sobre 10 las tareas con máximo numérico diferente. Distinguir las escalas cualitativas (confirmar si se van a convertir); si ya hay calificaciones o intentos, verificar el efecto del reescalado y conservar la equivalencia antes de aplicar el cambio. Para pesos no decididos, la cobertura explícita de CE es un criterio auxiliar, no un multiplicador automático. Sin ítems por CE.

## UD3 — avance confirmado el 29/11 y siguientes pasos

- **Cambio de dinámica aprobado el 1/12 (desde ahora):** el material nuevo de PIA se prepara como cuadernos ejecutables y autocontenidos para el alumnado. El profesor indica qué cuaderno abrir y qué resultado comprobar; el alumnado lee y ejecuta a su ritmo, y el profesor interviene cuando surjan preguntas, sin explicación expositiva como paso previo. La teoría, los parámetros, las instrucciones de entorno/datos y las comprobaciones van junto a las celdas que los necesitan. Los guiones docentes, si hacen falta, son breves y no sustituyen al cuaderno. Antes de dar un cuaderno por listo, verificar que la copia del alumnado se puede seguir y ejecutar sin explicación oral.

- [x] **Confirmación docente del 29/11 (sin fecha exacta de impartición):** el cuaderno 09 se ejecutó, el 10 se vio y se hizo la demo de fuga del 13. Quedan como repaso autónomo, no como bloques de clase. No implica que todo el alumnado ejecutara los tres ni que tenga acceso a Kaggle.
- [x] **Lunes 30/11 (180 min), impartido:** Lab1 Películas presentado; vistas las guías de datasets propios y de películas, 05d y 05f, y los cuadernos 11 y 12. No consta la ejecución por parejas ni el inicio del laboratorio en el aula.
- [x] **Martes 1/12, 03/04:** vistos ambos cuadernos. La ejecución en GPU fue parcial: durante buena parte de la sesión no hubo instancias disponibles y al final se pudo ejecutar algo. No consta qué celdas ni el avance individual. La incidencia de documentación y su revisión se registran aparte.
- [x] **Par de preprocesado y pipelines preparado localmente:** `03-machine-learning/02-ejemplos/15-preprocesado-pipelines-titanic.ipynb` y `03-machine-learning/04-evaluacion/05-preprocesado-pipelines-titanic.gift`, con ficha docente `03-machine-learning/99-profesor/16-ENLACE_SBD_PIA_Y_CUESTIONARIO_PIPELINES.md`. Cuaderno sin salidas, ejecutado con `ud2` desde la raíz, desde `02-ejemplos` y con el CSV al lado; comprobado también el cambio de `median` a `mean` del cuestionario. Evaluación del par: hasta 9 por cuestionario y 1 por el enlace SBD → PIA (o acreditación alternativa si falla la plataforma).
- [ ] **Miércoles 2/12 (120 min):** usar el cuaderno 15 en la fase PIA publicada (511270), con el CSV verificado de SBD o la copia de respaldo sin penalización. La tarea tiene rúbrica propia sobre 10; el cuestionario 05 es independiente y sigue sin importar. No se modifica la entrega 10–13; 06→05→07 aplazado.
- [ ] **Después de la sesión:** registrar el avance real y las incidencias de acceso. Decidir cuándo configurar el cuestionario 05 independiente y continuar por selección de modelos más allá de Grid Search, antes de clustering y PCA.
- [x] **Revisión prioritaria:** cuadernos PyCaret 03 (Ames) y 14 (Bank Marketing) revisados, probados y publicados para el alumnado en GitHub y Moodle. El 04 de cuML queda aparte. No cambia la entrega 10–13.
- [ ] **Evaluación a partir del 1/12: un par cuaderno–cuestionario.** Preparar un cuestionario por cada cuaderno trabajado esta semana y por cada cuaderno nuevo, con calificación sobre 10 en Moodle. Evaluar el trabajo del cuaderno mediante preguntas que exijan ejecutar, interpretar salidas y, cuando proceda, cambiar un parámetro y volver a ejecutar. Los cuadernos ya vistos se trabajan a ritmo propio; los siguientes pares se empiezan en clase. Aplicar el formato a pipelines, selección de modelos, clustering y PCA. Inventariar primero qué cuadernos se trabajaron realmente y qué actividades ya existen; la entrega 10–13 sigue vigente mientras no se decida expresamente otra cosa.
- [x] **Guion del lunes:** `03-machine-learning/99-profesor/09-GUION_PREPARACION_DATOS_CODIFICACION_DESBALANCEO.md` (180 min). Hoja del alumnado `03-machine-learning/01-teoria/05f-ruta-trabajo-con-datos.md`, con guías y cuadernos por paso. 09/10/13 quedan para consulta, sin alterar la tarea existente.
- [x] **Guion del martes:** `03-machine-learning/99-profesor/10-GUION_AUTOML_PYCARET_Y_CUML.md` (120 min). PyCaret aislado con respaldo probado sin red; para el 04 se comprobó en `ud3` el tramo CPU de regresión logística (exactitud 0,965), sin importar RAPIDS ni descargar California Housing.
- [x] **Caso aprobado para el cuaderno 03:** Ames Housing en vez de `diamond`, con `SalePrice` y MAE en dólares. `03-machine-learning/05-recursos/datos/house-prices-advanced-regression-techniques.zip` contiene un `train.csv` idéntico al extraído en la práctica de Kaggle (SHA-256 comprobado). No versionar el ZIP ni el CSV.
- [x] **Cuaderno 03 validado localmente sin red:** lectura del CSV y del miembro `train.csv` del ZIP sin extraerlo, con 1 021 viviendas para entrenar/validar y 439 de reserva. Ridge: MAE medio de validación 19 916,95 USD; MAE en reserva 18 923,89 USD. La regresión lineal sin regularizar dio un MAE anómalo en validación; no extraer una conclusión general sobre ambos modelos.
- [x] **Incidencia docente confirmada (1/12):** al sustituir `diamond` por Ames en `f0190368`, se reescribió el cuaderno 03 y se perdieron las secciones separadas de opciones de `setup` y comparación automática, además de la organización legible del material histórico. Quedó algo de Markdown, pero no la referencia utilizable de antes. El 04 no cambió en ese commit; en el historial comprobado ya era una demo con poco texto. Se dio por hecha la preparación antes de comprobar qué veía el alumnado y el profesor tuvo que recuperar documentación en plena clase. Fuente para comparar: `f0190368^`.
- [~] **Recuperación provisional, no aceptada como definitiva (1/12):** añadidas dos celdas Markdown en el 03 y nueve en el 04; `nbformat` válido y código intacto. El profesor considera que, aunque parte de la información se haya recuperado, el formato actual es sensiblemente peor que el anterior en legibilidad y uso en clase. La guía 05h es una referencia aparte, no un sustituto de las explicaciones junto al código. Revisiones solo locales.
- [x] **Revisión local del 03:** recuperada la estructura del histórico: secciones separadas, opciones de `setup` y `compare_models` junto a las celdas, comprobaciones tras cada paso, ejercicio y ampliación opcional. Ejecutado íntegramente sin red desde copia temporal con el ZIP de Ames junto al cuaderno. Ridge: MAE medio de validación 19 916,95 USD y de reserva 18 923,89 USD; la anomalía de la regresión lineal se explica sin atribuirle una causa no verificada. Fuente sin salidas; las tablas se renderizan correctamente.
- [x] **Revisión PyCaret publicada en GitHub del alumnado (`1b3a702b`):** 03, 14 y guía 05g, sin datasets ni salidas. Se comprobó que la copia de publicación coincide con las fuentes revisadas, `nbformat` válido, código compilable y MkDocs estricto correcto.
- [x] **Moodle 930:** sustituido el cuaderno 03 y añadido el 14 en «Notebooks-Ejemplos» (495027), dentro de `02-ejemplos/`; añadida la guía 05g en «Documentación UD03» (491559). Las tres descargas se verificaron por SHA-256. Se conservaron la visibilidad, los demás adjuntos y el ZIP existente; sin cambios en actividades ni calificador.
- [ ] **Antes de usar la revisión de PyCaret en el aula:** confirmar el kernel `ud3-pycaret`; las pruebas usaron un kernelspec temporal porque los registrados apuntan a otro curso. PyCaret puede dejar `logs.log` aun con `system_log=False`. Mantener guiones breves y el detalle junto al código.
- [x] **Guía detallada de parámetros de los cuadernos 03 y 04 (1/12):** `03-machine-learning/01-teoria/05h-parametros-pycaret-cuml.md` recoge los valores empleados, qué cambia al modificarlos, opciones generales de PyCaret 3.3.2 y límites de las demos CPU–GPU. Enlaces locales e inventario verificados. Solo en local; no modifica código ni acredita ejecución en GPU.
- [x] **Borrador de casos de uso de AutoML (1/12):** `03-machine-learning/01-teoria/05i-casos-de-uso-automl.md`, enlazado desde la comparativa. Incluye regresión, clasificación, búsqueda con presupuesto y ajuste de un pipeline, más una pauta para leer tablas. Borrador local; primero se muestra al profesor, después se integra en la documentación y los cuadernos de AutoML. La conversión de la comparativa a cuaderno queda para el segundo bloque.
- [x] **Demo histórica de clasificación PyCaret localizada (1/12):** `03-machine-learning/03-practicas/actividades/EDA-Titanic-Clasificacion.ipynb`, celda `Classification Functional API Example`. Usa `juice`, objetivo `Purchase`, y `compare_models()` sin restringir candidatos. Conserva una tabla HTML con 14 filas de modelos y estilos de color. No se volvió a ejecutar ni se cambió el notebook 14.
- [x] **GPU remota para el 04, consulta del 1/12:** el cuaderno no necesita CSV local; `fetch_california_housing()` puede descargar datos, pero no se usa en la regresión logística. Además de Colab, VS Code admite [Jupyter remoto](https://code.visualstudio.com/docs/datascience/jupyter-kernel-management#_existing-jupyter-server) para ejecutar las celdas conservando abierto el cuaderno local, o [Remote SSH](https://code.visualstudio.com/docs/remote/ssh/) para abrir el proyecto remoto (p. ej., [Lightning Studio](https://lightning.ai/docs/platform/build/ai-studio/connect-local-ide) o [Runpod](https://docs.runpod.io/pods/configuration/connect-to-ide)). Sin ensayos GPU en esos servicios. Verificar compatibilidad CUDA/RAPIDS y un ajuste pequeño antes de clase. No dar por garantizados los créditos GPU; Lightning no se suspende automáticamente con VS Code conectado y Runpod puede cobrar almacenamiento con el pod parado.
- [ ] **Antes de reutilizar las demos opcionales del 04 como comparación:** corregir en KNN la colisión del nombre `KNeighborsClassifier` (ambas ramas usan cuML), arreglar la sintaxis del diccionario de XGBoost y verificar su configuración GPU según versión. Igualar los parámetros de Random Forest si se quiere comparar las dos implementaciones (la demo usa 200 frente a 300 árboles). No afecta al tramo CPU de regresión logística.
- [ ] **En el aula:** comprobar el intérprete `ud3-pycaret` y que la copia actualizada del cuaderno 03 puede abrir el ZIP o el `train.csv`; si no, proyectar o usar el respaldo probado. Verificar RAPIDS y GPU solo si se va a ejecutar cuML.
- [x] **Portátil `numenor` (1/12):** antes de la instalación no existía el intérprete local de `ud3-pycaret`; VS Code registró que no podía resolverlo y no llegó a lanzar el kernel. Tras la instalación iniciada por el profesor, comprobado desde terminal que `.pixi/envs/ud3-pycaret/bin/python` importa PyCaret 3.3.2 e ipykernel 6.31.0. Falta confirmar la selección efectiva en el cuaderno 03.
- [x] **Continuación posterior (sin fecha):** guía `03-machine-learning/01-teoria/05g-clasificacion-bank-marketing-pycaret.md` y cuaderno independiente `03-machine-learning/02-ejemplos/14-pycaret-clasificacion-bank-marketing.ipynb`, validado de principio a fin sin red con PyCaret 3.3.2 y guardado sin salidas. En validación: la logística gana por F1 (0,3257 frente a 0,3204) y el árbol tiene mayor `recall` (0,3371 frente a 0,2164). En reserva, solo la logística: F1 0,3280, `recall` 0,2155 y 300 de 1 392 contrataciones detectadas. Referencia «siempre no»: exactitud 88,74 % y F1/`recall` cero. Las prácticas existentes no se han modificado.
- [x] **Copia de alumnado (1/12, `ed09290b`):** cuaderno 03 de PyCaret con Ames, cuaderno 14 y guía 05g de Bank Marketing, con índice actualizado. Cuadernos sin salidas, datos no incluidos; se enlazan las fuentes oficiales. Compilación estricta del portal comprobada. Sin cambios en Moodle.
- [ ] **Antes de impartir Bank Marketing:** comprobar disponibilidad del CSV y del kernel `ud3-pycaret` en el aula. La prueba local usó un kernelspec temporal porque los registrados apuntan al entorno del curso anterior; no se modificó la configuración.
- [x] **Revisión del 14 y de la guía 05g (1/12):** seis tipos de modelos y clasificador trivial, tabla ordenada y resaltada, opciones explicadas junto al código y práctica de ordenar por exhaustividad sin reevaluar en reserva. Probado sin red en PyCaret 3.3.2: naive Bayes gana por F1 medio de 0,4175; en reserva, F1 0,4256 y exhaustividad 0,4612 (642 de 1 392 contrataciones). Las cifras de la versión anterior quedan como histórico.
- [x] **Esbozos docentes preparados:** `03-machine-learning/99-profesor/15-ESBOZOS_HUECOS_SCIKIT_LEARN.md`: pipelines/preprocesado, selección más allá de Grid Search, clustering y PCA. Incluye casos, comprobaciones y herramienta propuesta. Sin fechas.
- [ ] **Prioridad aprobada el 1/12:** cerrar scikit-learn antes de pasar a otras herramientas. Convertir los esbozos en cuadernos autocontenidos: pipelines y preprocesado → selección de modelos más allá de Grid Search → clustering → PCA. CuML solo como extensión opcional y no bloqueante si hay un equivalente útil y se verifica su ejecución en GPU. AutoML y sus ampliaciones, así como el recorrido Open-Meteo → Hopsworks → FastAPI, quedan para después. Aún no están preparados los cuadernos nuevos.
- [x] **Guion del miércoles:** `03-machine-learning/99-profesor/11-GUION_OPENMETEO_HOPSWORKS_FASTAPI.md` (120 min). Hopsworks, solo demo con cuenta y entorno verificados; FastAPI local sirve datos, no predicciones.
- [ ] **Al retomar 06→05→07 (aplazado, sin fecha):** ejecutar Open-Meteo → CSV → FastAPI, preparar CSV de respaldo y alinear rutas; verificar Hopsworks solo si se va a usar. Guion revisado por lectura, sin prueba integral.
- [x] **Guía 05f en Moodle (30/11):** añadida a «Documentación de la Unidad 03» (491559). Descarga verificada por SHA-256; se conservan las guías 05c y 05d. Los cuadernos 11 y 12 ya estaban publicados y no requieren datasets aparte.
- [ ] **Resto de materiales en Moodle:** cotejar lo necesario para las próximas sesiones y los cuestionarios de UD3; reutilizar antes de crear y completar solo lo que falte.
- [x] **GitHub del alumnado (`c2c120b7`):** publicadas la ruta 05f, la comparativa AutoML (README y script) y los enlaces de navegación de UD3; `mkdocs build --strict` superado. El ejemplo y su README coinciden con los docentes. La ruta 05f remite a Moodle para los cuadernos 10 y 13. No se incluyeron guiones, planificación ni las revisiones locales de los cuadernos.
- [x] **Actualización de GitHub del alumnado (`31ff9d8f`):** publicado el cuaderno 13 sin salidas y el enunciado 10–13 ya distribuido; la ruta 05f enlaza al 13 en el repositorio y sigue remitiendo a Moodle para el 10. Verificados el contenido del cuaderno, la igualdad del enunciado y `mkdocs build --strict`; el 13 se ejecutó sin red con el CSV público. Sin cambios en Moodle.

- [x] Creada en Moodle UD3 «Cuadernos 10–13: ejecución y conclusiones» (504246): un ZIP, sin fecha límite fijada, sin adjuntar CSV. Enunciado `03-machine-learning/03-practicas/entrega-cuadernos-10-13.md`, descarga verificada por SHA-256. Reabierta la configuración: máximo 10 puntos y «Hoja de calificaciones sin conexión» activada. Criterio para nuevas tareas: usar ambos ajustes.
- **Distribución de datos en Moodle:** según indicación docente, los datasets descargables que se puedan redistribuir y se publiquen aparte de las entregas van en **General → Datasets**, accesibles sin desplegar la unidad. No duplicar ni mover archivos ya publicados sin comprobar antes su ubicación y referencias.

- [x] Creada la microdemostración `03-machine-learning/02-ejemplos/13-fuga-de-datos-vuelos.ipynb`, con revelación tras elegir A/B. Ejecutada en `ud2` desde `02-ejemplos` y en carpeta plana con el CSV, sin salidas guardadas. Con el mismo test cronológico (25–31 de enero, 3 686 vuelos), añadir `arr_delay` sube F1 de 0,415 a 0,763 y exactitud equilibrada de 0,619 a 0,880.
- [x] **Estado de Lab1 confirmado el 25/11:** presentado, pero aún sin arranque oficial en clase. Parte del alumnado ya trabaja por su cuenta; no consta hasta dónde ha llegado.
- [x] **Complemento IMDb de Lab1 (30/11):** `03-machine-learning/03-practicas/laboratorios/Lab1/Lab1-IMDb-descargas-y-atribucion.md`, publicado en Moodle UD03 como [archivo independiente](https://educacionadistancia.juntadeandalucia.es/centros/cadiz/mod/resource/view.php?id=509102). Prioriza las descargas, la atribución y los límites de uso, y desaconseja activar la prueba. DOCX de 12 077 B cotejado por SHA-256 (`f5e8ba03…7a10`). El ZIP y la tarea existentes no se modificaron.
- [x] **Ensayo docente de Lab1 (30/11):** cruce real TMDB + OMDb por título con dos páginas de TMDB; 17 filas y 6 columnas, 3 duraciones y 3 notas IMDb ausentes, sin títulos exactos repetidos. Las tres pruebas locales de Lab1 pasan. CSV temporal en `/tmp/opencode/peliculas.uWNcsm/dataset_peliculas.csv`; no sustituye al original ni acredita avance del alumnado. Siguiente paso: comprobar casos sospechosos de homonimia y medir cuántas películas quedan sin emparejar.
- [ ] **Tarea 10–13:** confirmar si se presentó y concretar el plazo. El 13 ya se proyectó; su ejecución individual sigue siendo parte del enunciado existente. No consta un avance de Lab1 posterior a la confirmación del 25/11; el guion 08 queda disponible, no asignado aún a la semana.
- [x] **Moodle:** cuaderno 13 publicado en UD03 → Ejemplos (495027) → `02-ejemplos`. Descarga de 5 966 B verificada por SHA-256 (`b594a2b4…f7dd1a`). Carpeta visible; no se resubió el CSV ni se modificaron otros archivos o actividades.

- [x] **Avance del 24/11:** 05d vista aproximadamente hasta la mitad, con bastantes ausencias por una charla. El diario no fijó ese día el alcance del 09; la ejecución se confirmó el 29/11.
- [x] **Apoyo para la recuperación:** añadido al cuaderno 09 un glosario de columnas y un antes/después con tres horas; validado con `nbformat`, sin tocar código. Creado `03-machine-learning/99-profesor/FAQ_CODIFICACION_ESCALADO_DESBALANCEO.md` como referencia docente.
- [x] Cuadernos autónomos 11 (codificación y escalado) y 12 (desbalanceo) en `03-machine-learning/02-ejemplos/`: ejecutados íntegramente en `ud2` sin avisos, guardados sin salidas y publicados en Moodle junto al 09 actualizado. Descargas comprobadas por SHA-256. FAQ solo docente. Sin entrega nueva.
- [x] **Ampliación del 30/11:** el cuaderno 11 añade un mapa de alternativas de codificación y aclara `TargetEncoder` con los recuentos del ejemplo (media por tejido, suavizado y cálculo fuera de pliegue), sin cambiar el código. Sustituido en Moodle → UD03 → «Notebooks-Ejemplos» → `02-ejemplos`; descarga de 27 439 B verificada por SHA-256 (`169a28f2…215eef`).
- [x] **Cuaderno 12, ampliación didáctica (30/11):** añadido un ejemplo antes del código para explicar submuestreo, sobremuestreo y ponderación. Se distingue la variante habitual de sobremuestreo de la implementación del cuaderno, que muestrea ambas clases con reemplazo. Código intacto. Sustituido en Moodle → UD03 → «Notebooks-Ejemplos» → `02-ejemplos`; descarga de 22 299 B verificada por SHA-256 (`f07b49db…084713`).

- [x] **Guía 05c:** incorporado un apartado de calibración tras las curvas ROC y PR, con ejemplo de vuelos, diagrama de calibración y puntuación de Brier. Fórmula de F1 con nombres completos y distinción entre AP y área trapezoidal de PR. Versión publicada y verificada en Moodle el 24/11.

- [x] **Continuación publicada:** `teacher/main` recibió el material docente en `97723f2`; `origin/main` recibió solo la guía 05c y el cuaderno 09 actualizados más los cuadernos 11/12 (`d09090af`), idénticos a los docentes. Compilación estricta de MkDocs y navegación pública comprobadas; 11/12/13 reejecutados en `ud2`. La 05d ya coincide con la copia pública. El 13 y el FAQ quedan solo en el remoto docente; 05e/10 siguen reservados hasta confirmar el acceso del alumnado a Ames. No se cambió Moodle en esta publicación.
- [x] **Moodle, materiales del 24/11:** añadidos 05d en «Documentación de la Unidad 03» y 09 en «Ejemplos → 02-ejemplos»; ambas descargas coinciden por SHA-256 con los archivos locales. 05c ya coincidía. Los cuadernos 02 y 08 están presentes en versiones anteriores; no se sustituyeron en este cotejo de ausencias.

- [x] **Plan original del 24/11 (120 min, no equivale a lo impartido):** `03-machine-learning/99-profesor/07-GUION_METRICAS_E_INGENIERIA_VUELOS.md` (0–40; guía 05c, 05d de consulta, cuaderno 09 hasta §5) y `03-machine-learning/99-profesor/08-GUION_ARRANQUE_LAB1_PELICULAS.md` (40–120; parejas con el ZIP de Moodle). Selección (05e/10) y ampliación de evaluación fuera de esa sesión; retomar métricas en UD4.
- [x] **Copia de alumnado del 24/11 (`18a6229e`):** guías de métricas e ingeniería (05c/05d) e índice, cuaderno 09 con los CSV de vuelos ya versionados, aclaraciones de los cuadernos 02/08 (sin cambios de código) y las dos guías de Lab1, idénticas al ZIP de Moodle. Excluidos guiones docentes, selección de variables (05e/10), correcciones y archivos de trabajo. Verificados el build estricto del portal, el cuaderno 09 completo sin red y las tres pruebas locales de Lab1. Sin cambios en Moodle.
- [ ] **En Lab1, cuando se retome:** registrar el punto alcanzado por cada pareja. No se crea una entrega nueva.

## Sesión de UD3 del 23/11 — CRISP-DM y creación de datasets

- [x] **Vistos**, según el diario del 23/11, los guiones `04-GUION_CRISP_DM_TITANIC.md`, `05-GUION_CRISP_DM_AMES.md` y `06-GUION_CONSTRUIR_DATASET_VUELOS_METEO.md` (180 min previstos con descansos). Se publicó el cuaderno 08 con sus CSV y se presentó Lab1. No consta la ejecución por parejas. El primer clasificador ya se había presentado; no se da por ejecutado por todo el grupo.
- Cuaderno `03-machine-learning/02-ejemplos/02-bloque2-scikitlearn-modelos-basicos.ipynb` actualizado y ejecutado con `ud3`: 05/05a/05b junto al código, Titanic y Ames en recorridos independientes y con CSV locales. Titanic: referencia 61,5 %, logística 77,1 % en la partición de ejemplo. Ames: MAE de 62 576 a 27 508 USD, diferenciando la ausencia de garaje y la medida desconocida de la fachada. GridSearch queda como ampliación. Películas se reserva al Lab1; no cambia la práctica ya distribuida del primer clasificador.
- **Vuelos y meteorología:** cuaderno `03-machine-learning/02-ejemplos/08-construir-dataset-vuelos-meteo.ipynb` ejecutado con `ud3` con los dos CSV reales, sin llamadas de red. Unión validada: 17 111 vuelos, 1 484 observaciones meteorológicas y 30 vuelos sin correspondencia; exporta CSV y manifiesto sin sobrescribir las entradas. Cuaderno, ambos CSV, fuentes y regeneración en el repositorio del alumnado desde `3b974a00`.
- **Moodle UD3:** publicados como recursos, no como tareas evaluables: Lab1 Películas (498926, visible), Lab2 Meteorológico (498927, oculto) y Lab3 Dataset Propio (498929, oculto). Sin cambios de entregas ni calificador. Evidencia privada en `03-machine-learning/99-profesor/moodle-recursos/evidencias-ud3-labs-20261122.json`.
- [x] **Cuestionarios:** importadas y verificadas 32 preguntas de los cuatro GIFT de `03-machine-learning/04-evaluacion/` en las actividades Moodle ya existentes: CRISP-DM y primeros modelos (499029, 8, visible), Construcción de datasets (499030, 6, visible), scikit-learn (499031, 10, oculto) y cuML (499033, 8, oculto). Se crearon con máximo 0 y se cambiaron a 10 el 30/11, sin cambiar preguntas ni visibilidad. Bank Marketing sigue sin actividad publicada y sus dos entradas mal agrupadas en el banco por defecto siguen pendientes de revisión.
- [x] **Publicación en GitHub del alumnado (23/11, `3b974a00`):** cuadernos CRISP-DM (Titanic/Ames) y vuelos/meteorología con sus dos CSV, guía de AWS Academy y panorama de herramientas de ciencia de datos y ML. No incluye guiones, bancos GIFT, entregas ni correcciones. `mkdocs build --strict` superado y ejemplos verificados con `ud3`.
- **Si se vuelve a practicar Ames:** confirmar el acceso del alumnado al `train.csv` de Kaggle (el cuaderno enlaza la fuente; el CSV no se publica).

## Ampliación de UD3 — ingeniería y selección de características

- [x] Preparadas las guías `03-machine-learning/01-teoria/05d-ingenieria-de-caracteristicas.md` y `05e-seleccion-de-variables.md`, enlazadas desde el índice de teoría con sus cuadernos `09-ingenieria-caracteristicas-vuelos.ipynb` y `10-seleccion-variables-ames.ipynb`. Ambos ejecutados de principio a fin en `ud2` con datos locales, y guardados sin salidas.
- En vuelos, el agrupamiento de destinos se ajusta dentro de cada pliegue y se excluyen los datos posteriores a la salida. El caso con meteorología observada y partición aleatoria es retrospectivo, no una validación operativa. En test: F1 0,364 y exactitud equilibrada 0,626. En Ames, los seis enfoques usan los mismos cinco pliegues: Lasso retuvo 110 de 285 columnas y dio el mejor MAE medio (17 968 USD); en test, 17 554 USD frente a 59 568 de la referencia.
- [x] **Cuaderno 10 en Moodle (25/11):** publicado por indicación docente en UD03 → Ejemplos → `02-ejemplos`. Descarga de 21 983 B verificada por SHA-256 (`2074e893…5368b1`). Incluye enlace a Kaggle e instrucciones para colocar `train.csv` junto al cuaderno; no se publicó el CSV. El 13 ya estaba publicado y se verificó sin duplicarlo.
- [ ] **Selección de variables:** comprobar que el alumnado puede descargar `train.csv` tras aceptar las [reglas de House Prices](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/rules). No redistribuir el CSV de la competición. `origin/main` ya incluye una versión de la guía `05e`; su ampliación y la revisión del cuaderno 10 quedan en el repositorio docente hasta confirmar el acceso. El CSV del 13 sí está en Moodle y se volvió a verificar por SHA-256 el 25/11.
- [x] **Selección de variables, explicación teórica:** ampliadas la guía 05e y las secciones 6–7 del cuaderno 10: cálculo e interpretación del filtro lineal `f_regression`, ranking ilustrativo, y qué es regularizar antes de introducir `alpha`, Lasso (L1), Ridge (L2) y selección. Solo texto; el cuaderno en Moodle sigue en la versión anterior.
- [ ] Más adelante: preparar un ejemplo único que recorra construcción del dataset, ingeniería, selección y evaluación final.
- Grafo de código actualizado con `graphify update .`; la verificación de los cuadernos se hizo por ejecución, no mediante el grafo.

## Cursos de AWS Academy para el alumnado — 2026-11-22

- [x] Creado `00-recursos-comunes/CURSOS-AWS-ACADEMY-ALUMNADO.md`: documento para el alumnado con la invitación (Canvas/Instructure, revisar spam, app *Canvas Student*), el Learner Lab como entorno libre y el curso principal del módulo (Machine Learning Foundations), con los opcionales en una línea cada uno.
- Equivalentes: `SBD/00-recursos-comunes/CURSOS-AWS-ACADEMY-ALUMNADO.md` (Data Engineering) y `DWES/00-recursos-comunes/CURSOS-AWS-ACADEMY-ALUMNADO.md` (Cloud Developing).
- Decisión: al alumnado se le apunta al **Learner Lab + un curso troncal por módulo**; el resto solo si lo piden.
- Pendiente: enviar las invitaciones. Recordar que las de cuentas suspendidas se rechazaron y hay que reenviarlas.

## Bóveda del día a día y sincronización — 2026-11-22

- [x] `AGENTS.md` del repositorio: sección «Día a día (bóveda compartida)» que obliga a leer `../00-dia-a-dia/` al empezar la sesión, con el aviso de que esa carpeta va por **Syncthing** (tres equipos, conflictos) y que manda `HORIZONTE.md` si hay contradicción. El mismo bloque está en `SBD/AGENTS.md` y en `DWES/AGENTS.md` (creado ahora: el módulo no tenía).
- [x] `00-dia-a-dia/README.md`: sección «Nota para el agente» con las reglas de escritura en carpeta sincronizada.
- Pendiente: portátil del instituto (`INSTALAR-SYNCTHING-PORTATIL.sh`) y excluir `00-dia-a-dia` de Unison en los dos equipos.

## Guía nube/local y cursos de AWS Academy — 2026-11-21

- [x] Creado `00-planificación/GUIA_NUBE-LOCAL-Y-CURSOS-AWS-ACADEMY.md`: equivalencias entre servicios de AWS y herramientas locales (con enlaces y con lo que se pierde en cada caso), convención de marcado `[NUBE]` / `[AMBOS]` / `[LOCAL]` para guiones y prácticas, y cursos recomendados de AWS Academy para PIA (Machine Learning Foundations como troncal, Generative AI Foundations, NLP) y para SBD (Data Engineering y Cloud Data Pipeline Builder).
- Copia espejo en `SBD/00-planificacion/`: si se modifica una, hay que copiar a la otra.
- [x] **Decisión:** Azure queda descartado para prácticas de aula; no hay equivalente usable a AWS Academy Learner Lab y las licencias por *partner* no se han podido activar en ningún intento.
- [x] Creado `00-planificación/REUTILIZACION_MATERIAL_25-26_UD5.md`: inventario valorado de UD5 (33 ficheros ya copiados en `05-cloud-mlops/`, idénticos a 25-26), con dependencia de nube, recomendación por fichero y los restos de la carpeta antigua `UD5/` (dos cuestionarios `.gift`, notebooks de Hopsworks). Equivalente de SBD: `SBD/00-planificacion/REUTILIZACION_MATERIAL_25-26_UD2.md`.
- **Decisión confirmada:** la convención `[NUBE]`/`[AMBOS]`/`[LOCAL]` se aplica **solo a los guiones nuevos**, no se reescribe lo ya impartido.
- [x] Creado `HORIZONTE.md` en la raíz del módulo (equivalente en `SBD/HORIZONTE.md`): vista rápida de visto / inmediato / más tarde, con enlaces relativos a cada material y a las reformas pendientes de UD5. Es un índice de consulta rápida, no sustituye a esta hoja de ruta.
- Pendiente: al desarrollar UD5, usar el inventario como punto de partida y resolver los duplicados señalados (`chuleta_contenedores.md` es C++, no Docker).

## Consolidación y publicación selectiva — 2026-11-17

- [x] **Lab1 adaptado a entornos propios y publicado (23/11):** `CreacionDataset.md` y el `README` del proyecto dejan de exigir el entorno Pixi `ud3-datasets`; ahora explican cómo crear un entorno con `venv` (o conda/uv) e instalar `pandas`, `requests` y `python-dotenv`, ejecutar con `PYTHONPATH=src python -m mi_dataset_peliculas.build_dataset` y usar `cuDF` solo como ampliación opcional. El ZIP de Moodle se rehízo con la guía, la plantilla de entrega y el proyecto sin `.env` ni CSV generados; subido a «Lab1 – Dataset de Películas» (498926, revisión content/2, 11 585 B, SHA-256 `c63f192f…27f7ad` verificado tras descargarlo). `mi_dataset_peliculas.zip` antiguo queda como histórico local; `Lab2` y `Lab3` siguen con instrucciones de Pixi.

- [x] **Ejemplo de vuelos y meteorología publicado (23/11):** subidos a «Ejemplos» → `02-ejemplos` el cuaderno `08-construir-dataset-vuelos-meteo.ipynb` y la subcarpeta nueva `datos-vuelos-meteo/` con los dos CSV, el `README.md` de procedencia y `extract.R`. Verificados los cinco archivos descargándolos de Moodle y comparando SHA-256 (cuaderno `6b19e0af…`, vuelos `978cee11…`, meteo `29dd07ae…`, README `947aa81d…`, extract `0d6ae788…`). El cuaderno incorpora al principio una tabla con las columnas de las dos fuentes, sus unidades y el aviso de husos horarios: `hour` va en hora local y `time_hour` en UTC, comprobado fila a fila. `02-ejemplos.zip` sigue desactualizado.

- [x] **Medidas de error de UD3 (23/11):** no existía documento propio de la unidad para clasificación y regresión. Se revisó `02-tratamiento-datos/90-archivo/ud3-content/01-UD3-s07-Modelado-Entrenamiento_EvaluacionML.md` (tablas útiles, pero archiva el error de acotar R² a [0,1]) y las guías de `04-deep-learning/01-teoria/03-metricas-evaluacion/` (extensas y orientadas a PyTorch/Keras). Creado `03-machine-learning/01-teoria/05c-medidas-de-error.md`: matriz de confusión, exactitud, precisión, exhaustividad, F1, umbral, MAE/MSE/RMSE/R²/MAPE, código mínimo verificado con scikit-learn 1.9.1 en `ud2` y lista de errores frecuentes. Añadido al índice `01-teoria/README.md`, que tampoco listaba `05b`. **Publicado en Moodle el 23/11:** curso PIA 930, sección UD03, recurso «Documentación de la Unidad 03» (carpeta id=491559), junto a `05b-primeros-clasificadores.md`. Archivo subido con 7323 bytes y SHA-256 `8f41e48e93f98eed901f9743720368eb1391ff6a8a5bf40e96f0e70eb1017f28` verificado. Accesible desde pluginfile.php/856378/mod_folder/content/0/05c-medidas-de-error.md?forcedownload=1. **Ampliación del 23/11 (no publicada aún):** el documento crece a 263 líneas y 12 727 B (SHA-256 `3a8cb267…11bd85`) con nomenclatura accuracy/exactitud frente a precisión, exhaustividad/sensibilidad, especificidad, exactitud equilibrada, promedios macro/micro/weighted, curvas ROC y precisión-exhaustividad con sus áreas (AUC y AP), el compromiso entre precisión y exhaustividad, análisis de residuos y un protocolo de evaluación completo (reserva de test, validación cruzada y variantes GroupKFold/TimeSeriesSplit, validación anidada, comparación con la base, curvas de aprendizaje). Sustituida en Moodle el mismo día: 12 727 B y SHA-256 `3a8cb267…11bd85` verificados tras descargarla.

- [x] **Añadidas celdas markdown explicativas de la API de scikit-learn**: se han insertado 12 nuevas celdas markdown con estructura `### 🔧 Comandos de este bloque` inmediatamente antes de cada celda de código en `03-machine-learning/02-ejemplos/02-bloque2-scikitlearn-modelos-basicos.ipynb`. Cada celda explica las funciones/clases usadas, sus parámetros clave y errores típicos sin modificar el código existente. Se incluyen menciones a equivalencias en cuML en 2-3 bloques. El notebook (36 celdas) valida con `nbformat.validate` y mantiene todas las celdas de código idénticas a `HEAD`.
- [x] **Cierre del 18/11:** publicación Moodle verificada, checklist y guion actualizados; piloto privado documentado con las evidencias de la operación. Los 15 archivos estudiantiles publicados en `d66ec816` siguen idénticos a `origin/main`: no hay novedades públicas en este turno y no se publican scripts/evidencias docentes. Queda registrar ejecución real del alumnado y comprobar sus entornos, no subir otra vez el ZIP.
- [x] Trabajo del instituto y ajustes de guiones/ML consolidados y subidos a `teacher/main` en `bc142669`, preservando archivos ajenos.
- [x] Publicación estudiantil subida a `origin/main` en `d66ec816`: 15 archivos, con FAQ de pandas, enlace Titanic corregido del ejercicio de visualización, documentación inicial de ML/datasets, ejemplo de modelos corregido, primer clasificador y CSV original, versión estudiantil del apéndice de grafos con su ficha y manifiesto/lock de entorno.
- [x] LEEME sin logística docente y ZIP local regenerado con sus cuatro fuentes. Recorrido autónomo reejecutado; estructura/sintaxis de notebooks revisados, enlaces de los recursos seleccionados, build estricto de la copia pública y diff-check correctos. Los 15 archivos coinciden con el docente.
- [x] **Moodle comprobado y actualizado (18/11):** curso PIA 930, tarea existente «Primer clasificador: Titanic» (492248). ZIP actualizado en sus adjuntos conservando la configuración; descarga posterior con SHA-256 idéntico al local y cuatro archivos verificados. FAQ (493228) ya disponible y fuentes coincidentes; manuales Pixi/Conda en «Entornos Python» (455701) idénticos a los locales. Sin duplicar recursos, crear tareas ni operaciones de calificación. Evidencias privadas en `03-machine-learning/99-profesor/moodle-recursos/evidencias-20261118T001842Z/`. Esto no acredita ejecución por el alumnado.
- No se incluyen en alumnado guiones, copias ejecutadas docentes, correcciones individuales, hoja de ruta, grafo ni cambios de la actividad de motores ya finalizada. La skill global vive fuera del repositorio PIA.

## Criterio para futuros guiones — 2026-11-18

- **Decisión docente:** los próximos guiones deben ser más pequeños, centrados en un solo tema, más compactos, dinámicos y ligeros. Un guion largo con varios bloques (FAQ + entornos + práctica + demo + teoría + cierre) dificulta saber qué se ha visto y qué falta.
- **Ventaja buscada:** al ser guiones de un tema, se pueden reordenar si la clase lo requiere. La excepción es cuando uno es continuación directa de otro (por ejemplo, secciones 3–4 de un mismo cuaderno respecto de 1–2); en ese caso el orden se mantiene, pero el control del avance sigue siendo más fino.
- **Implicación práctica:** registrar por guion qué queda hecho y qué no, en lugar de una única entrada de sesión de 2–3 h. Al dividir, repetir solo el mínimo contexto necesario para que cada guion se lea de forma autónoma.
- **Navegación entre guiones en MarkText:** los enlaces se abren con **Ctrl+clic** sobre el texto (el popover de hover falla con enlaces apilados, bug #5313, corregido solo en `develop`). Por eso un `00-COMUN_UD3.md` y un índice con enlaces relativos son viables, pero enlazando solo `.md`; notebooks, ZIP y CSV se dejan como ruta en texto para no salir del editor.
- **Alcance confirmado el 19/11:** aplicar este formato a los guiones nuevos y a los existentes que todavía no se hayan usado. Los ya impartidos se conservan; no dividirlos ni rehacerlos por esta decisión. Confirmar el estado de uso antes de adaptar uno existente.
- [x] **Trabajo traído del instituto (19/11):** FAQ y decisiones de planificación consolidados y subidos al docente en `75d56da6`. El contenido de las celdas del FAQ coincide con lo publicado en `origin/main` (`d66ec816`); sin novedades didácticas que trasladar al alumnado. Se conservan las salidas de clase solo en docente, sin redistribuirlas.

> **Protección de datos:** esta hoja está versionada y no debe contener nombres, correos, identificadores Moodle ni notas individuales de alumnado. Esos datos permanecen exclusivamente en carpetas `99-profesor/` ignoradas por Git. No se publican en GitHub ni en servicios no controlados.
>
> **Decisión 09/11/2026:** se conserva por ahora el historial docente existente con el commit `0eea2ba8`; no se reescribe ni se hace *force-push*. Si se considera necesario, se abordará de forma coordinada. El repo público `origin/main` no contiene identificadores.

## IA para corregir errores en notebooks — 2026-11-09

- [x] Activado el chat en línea con agente para notebooks mediante `inlineChat.enableV2` y `inlineChat.notebookAgent` en `.vscode/settings.json`.
- **Uso:** con el notebook abierto, enfocar la celda y pulsar `Ctrl+I` para pedir que diagnostique o corrija el error; revisar la propuesta antes de aceptarla. También se puede adjuntar la salida de error al Chat.
- **Requisito:** tener habilitadas las extensiones Jupyter y GitHub Copilot e iniciar sesión en Copilot. La IA no ejecuta ni acepta cambios sin la intervención del usuario.

## Entrada a UD3: revisión rápida y frontera con UD2 — 2026-11-09

- [x] Acordado el reparto inmediato: hoy mayormente pandas, Seaborn, Plotly y EDA; solo apertura breve de UD3 con `05a` si da tiempo. Mañana se inicia la práctica de ML en su unidad. Creada `03-machine-learning/99-profesor/00-CHECKLIST_ENTRADA_UD3.md`, con orden, cambios imprescindibles y bloque posterior; guion 04 de UD2 remite expresamente a esa transición.
- [x] Detectada otra corrección prioritaria para preparar el enlace: la teoría `02-tratamiento-datos/01-teoria/05-preparacion-datos-ml.md` deja la partición al final después de escalar/codificar. Usar hoy el orden anti-fuga de la guía 05 de UD3; queda pendiente corregir el documento antiguo, sin confundirlo con material ya saneado.
- [x] **Decisión docente:** si se empieza scikit-learn, se hace dentro de `03-machine-learning`, no como prolongación de UD2. UD2 cierra visualización y EDA; el pipeline/preprocesado con scikit-learn se retoma como entrada de UD3. La parte opcional de sklearn del cuaderno Titanic de UD2 queda como material reutilizable pendiente de encaje, no como otra tarea que activar allí.
- [x] Revisados README, índice/introducción, preparación de datos, CRISP-DM, notebook `02-bloque2-scikitlearn-modelos-basicos.ipynb` y entrada de las prácticas de Titanic. Hay material suficiente para reutilizar, pero la introducción teórica empieza por la comparación con GPU y no es la mejor apertura para quienes empiezan ML; priorizar problema → X/y → split → preprocesado → fit/predict → evaluación, en CPU.
- [x] Detectados puntos concretos antes de ejecutar todo el notebook 02: Titanic usa descarga de Seaborn; Ames descarga de OpenML; `GridSearchCV(RandomForestClassifier())` aparece tras sobrescribir `X_train`/`y_train` con regresión y recibiría precios continuos como clases. El entorno `ud3` declara sklearn/Matplotlib/XGBoost, pero no Seaborn, que el notebook importa. La guía 05 parte de `datos/titanic_limpio.parquet`, un artefacto que no se debe presumir generado.
- [x] Hay CSV Titanic locales con el esquema esperado en `03-machine-learning/05-recursos/datos/`, pero no están versionados actualmente. El material de prácticas incorpora Polars y más pasos: no presentarlo como primer ejercicio sin seleccionar el tramo inicial.
- [x] Entrada corta CPU preparada y ensayada el 16/11 en práctica autónoma con CSV, pipeline y base; GridSearch histórico corregido/ensayado aparte. ZIP disponible y actualizado en Moodle el 18/11. Pendientes reales: comprobar entorno/avance del alumnado y revisar el resto del notebook 02 histórico, no validado completo.
- **Siguiente paso:** abrir CRISP-DM y la guía 05 para contextualizar, preparar el primer recorrido supervisado en UD3 y mantener CuML/GPU, AutoML y búsquedas de hiperparámetros para después.
- **Nota para el trabajo posterior de UD3:** considerar SuperGradients (biblioteca de entrenamiento basada en PyTorch, centrada en visión artificial) cuando se llegue al tema de visión. El profesor quiere revisar a continuación una posible reorganización de la teoría de UD3; falta recoger su propuesta antes de decidir cambios.
- **Auditoría y versión para alumnado (16/11):** `03-machine-learning/01-teoria/apendice-dataset-grafos.md` mezcla explicación y consultas con logística docente; se creó `03-practicas/actividades/grafo-peliculas/apendice-alumnado.md`, centrado en conceptos, uso del fixture, Cypher y la mini-tarea. Esta última ahora enlaza la versión estudiantil. En la misma actividad, `grafo-peliculas/README.md` es un kit docente y `demo-profesor.md` un guion; no distribuir. Paquete estudiantil recomendado: apéndice, `mini-tarea-alumnado.md`, fixture y los cuatro scripts Cypher 00–03; excluir README docente, demo y solución 04. Otros materiales a separar o revisar antes de distribuir: `03-practicas/01-primer-clasificador-LEEME.md` (incluye una sección «Para el profesor: distribución»); `03-practicas/midterm-capstone/Peliculas/00-CapstonePeliculas-Profe.md` (borrador/guion docente, no entregar); `03-practicas/actividades/house-prices-kaggle/README.md` (mixto/histórico). Los documentos `00-CapstonePeliculas.md`, tarea07 y Lab3 sí están redactados para alumnado, aunque hay que comprobar que el paquete/contexto corresponda a la tarea concreta. Pendiente: revisar/limpiar los documentos mixtos y validar el paquete de grafos antes de subirlo a Moodle.
- **Auditoría específica de `03-machine-learning/01-teoria/` (16/11):** no subir la carpeta completa como documentación de estudio. Para el recorrido actual, los documentos más aprovechables para alumnado son `05a-marco-crisp-dm.md` → `05-preparacion-datos-ml.md` → `05b-primeros-clasificadores.md`; `README.md` propone primero `00–04` y deja `05/05a` después, por lo que sirve de índice de materiales, no de secuencia didáctica actual. `00-indice-ml-scikit-cuml.md` es referencia de navegación; `01–04` son capítulos amplios de scikit-learn/CuML/RAPIDS y GPU para referencia avanzada/docente. `06-guia-creacion-datasets-propios.md` se revisó y reescribió como guía estudiantil enfocada en definición, fuentes, procedencia, calidad, esquema y almacenamiento; puede integrarse después del primer recorrido, enlazando 05a/05. `08`, `09` y `11` siguen necesitando edición antes de darlos como teoría; `07` es un catálogo de fuentes fechado y requiere actualización/contexto; `10` depende del repositorio y de manuales/entornos Pixi. El apéndice antiguo de grafos es docente/operativo; la versión de alumnado está en `03-practicas/actividades/grafo-peliculas/apendice-alumnado.md`. Para este curso, seguir el guion; depurar la selección de estudio y corregir el orden del índice para el curso próximo.
- **Diagnóstico docente sobre la secuencia de UD3:** la numeración/orden visual actual no acompaña bien el recorrido didáctico: marco CRISP-DM y preparación de datos → primeros clasificadores mediante la primera tarea → herramientas y contenidos posteriores (scikit-learn/cuML). Para el curso actual se seguirá el guion, que ya ordena razonablemente la sesión y no depende del número de los documentos. **Para el curso que viene es obligatorio revisar y alinear la numeración, el orden de la teoría y el guion**, facilitando encontrar visualmente el punto del itinerario. No renumerar ahora de forma apresurada ni cambiar materiales hasta concretar la propuesta docente.
- **Revisión de `03-machine-learning/02-ejemplos/` para Moodle (16/11):** para la sesión/guion actual, subir solo `02-bloque2-scikitlearn-modelos-basicos.ipynb`; sus ejemplos Titanic/Ames necesitan acceso a red o caché, mientras que la sección GridSearch con Wine es autónoma. No añadir más ejemplos por ahora: `01` necesita `weather.csv` ausente; `03` requiere PyCaret; `04` GPU/CuML; `05` cuenta, credenciales y `dataset_meteo.csv`; `06` y `07` forman una cadena de clima/API no autocontenida (07 además usa el placeholder `uvicorn nombre_modulo:app`); FastAPI/Streamlit necesitan un modelo generado que no se incluye; FLAML es experimental y el ejemplo de grafo requiere Neo4j/Pixi. No se modificaron estos ejemplos.

## Revisión final de la sesión Titanic — 2026-11-09

- [x] **Sincronización solicitada tras la comprobación:** verificados por contenido los ocho recursos públicos esenciales (cuaderno, entrega, Titanic, manifiesto, lock, README de UD2, guía de inicio y guía 10a): ya coinciden exactamente con `origin/main` (`ef0f9163`), sin archivos ausentes ni nueva publicación necesaria. El cierre docente reúne la corrección de la nota de datos del guion, esta hoja de ruta sin identidades individuales y el grafo actualizado. El documento suelto de herramientas sigue pendiente de ubicación, fuera de esta publicación; los datos individuales de corrección permanecen en las carpetas privadas ignoradas.
- [x] **Comprobación de disponibilidad tras la publicación:** fetch de ambos remotos; rama docente sincronizada con `teacher/main` (`a18b5361`) y alumnado en `ef0f9163`. Verificados seis recursos locales, entorno `ud2`, nbformat (19 celdas), Titanic 891×12/714 puntos representables y horario continuo 0–180. Cuaderno, ficha, Titanic y configuración de entorno coinciden con los publicados en `origin/main`. Corregida la nota obsoleta del guion que todavía decía que Titanic no estaba versionado. No se han contactado ni modificado recursos de Moodle en esta comprobación.
- [x] Revisados y alineados guion 04 (renombrado a `04-GUION_SESION_SEABORN_PLOTLY_EDA_3H.md`), `03-practicas/04_sesion_titanic.ipynb`, `entrega-titanic.md` y solución privada. El lunes se usa el horario completo 0–180 del §5b, no la concatenación del horario de 2 h con otra hora: dos demos principales de 18/15 min, prácticas de 37/25, EDA en parejas, dos descansos y ML opcional con encuadre de 7 min. Evitada la acumulación de explicaciones y los cierres duplicados.
- [x] Las demos del profesor reutilizan Penguins local/`11a-penguins-seaborn.ipynb` como referencia y el alumnado aplica las técnicas a Titanic. La base exigida es Seaborn/Plotly/EDA; ML queda como ampliación guiada si se llega. Añadida plantilla para completar columnas en vez de exigir de golpe las APIs de preprocesado; instrucciones de entrega y registro admiten apartados pendientes.
- [x] Corregidos detalles de representación: `errorbar=None` explícito en tasas, mismo `hue_order` para conservar colores entre recuentos y medias, color Plotly categórico, tarifa en libras, 714 puntos Age–Fare disponibles de 891 registros. Se distingue asociación de causalidad y no se afirma un sesgo concreto sin evidencia.
- [x] Carga de datos probada desde raíz, UD2, prácticas y carpeta plana de Moodle; mensaje útil si falta CSV. El HTML se comprueba por contenido/ausencia de scripts externos, no por un umbral de tamaño. Incluido registro real de hover/leyenda/zoom.
- [x] Solución y plantilla ejecutadas con `ud2`: split 712/179, 12 columnas, matrices finitas, objetivos original/duplicado fuera de X, índices disjuntos y medianas aprendidas solo con train. Advertido que el EDA global previo es descriptivo y que una evaluación independiente requeriría reservar test antes de explorar/decidir.
- [x] Paneles Seaborn inspeccionados y colores contrastados. HTML probado en navegador con HTTPS externo bloqueado: 714 puntos, ocultar grupo No (290 visibles), restaurar 714, hover y zoom/restauración. Horarios continuos 0–120/0–180, enlaces locales, nbformat y `mkdocs build --strict` correctos. Grafo actualizado solo AST: 4106 nodos/5399 aristas, backup `graphify-out/2026-11-09/`; sin nueva extracción semántica.
- [ ] **Antes de impartir:** confirmar visibilidad en Moodle de `04_sesion_titanic.ipynb`, `entrega-titanic.md` y **`titanic.csv`** para quien no trabaje con el repositorio completo. Titanic ya está publicado en `origin/main`; Penguins solo se necesita para las demos y está en el docente. Revisar tarea Matplotlib existente sin duplicarla y preparar/verificar tarea Titanic sin nota numérica, permitiendo continuar y un ZIP con HTML de varios MB. La publicación GitHub está hecha; no se confirma Moodle sin consulta o confirmación específica.
- [x] **Publicación:** `teacher/main` en `0eea2ba8` (material docente, entorno `ud2`, notebooks, presentaciones y hoja de ruta) y `origin/main` en `ef0f9163` (13 archivos: cuaderno y ficha Titanic, `titanic.csv`, README, guía de inicio, guía 10a, `pixi.toml`/`pixi.lock` y explicaciones de notebooks 07/08/10/11/12). No se publican guion, soluciones, presentaciones, ESTADO, grafo, `11a-penguins` ni `penguins.csv`.
- **Siguiente paso:** confirmar Moodle, impartir el §5b y registrar el último apartado real; no dar por terminado ML ni saltar automáticamente a alternativas si faltan gráficos o EDA. La preparación está publicada en GitHub; los ajustes documentales de esta comprobación corresponden al cierre autorizado del repositorio docente, sin cambios nuevos en los materiales públicos.

## Corrección de tareas de UD1 — 2026-11-08

- [x] Localizado y consultado el procedimiento privado de automatización de Moodle de DWES; acceso de lectura comprobado a PIA, curso **930**. Las cinco actividades de UD1 son `404688` (Python básico), `404698` (POO), `404707` (NumPy), `404710` (EDA NumPy) y `449359` (comparativa). Las cinco muestran acciones de descarga e importación de hoja offline.
- [x] Leída la skill `/home/jmsa/.codex/skills/correccion-tareas/SKILL.md` y sus cuatro referencias: roles, comprobaciones, formatos y política de puntuación. Es adecuada como base: conservar originales, identificar por IDs, justificar por evidencias, separar propuesta/validación y feedback público/observaciones privadas. No figura en el catálogo de skills de esta sesión de OpenCode; se aplica mediante lectura directa, sin modificar la configuración compartida.
- **Decisión docente:** empezar por las entregas sin corregir de esas cinco actividades; UD2 después. Descargar y comprobar importador y máximo **10**. Si falta importador o el máximo es 100, avisar y esperar el cambio del profesor. Corregir localmente, sin enviar notas, comentarios ni cambios a Moodle.
- [x] Descargadas las cinco hojas offline actuales (`originales/hoja-actual-20261108.csv`), enunciados/adjuntos (`originales/consulta-20261108/`) y capturas independientes de las cinco tareas. Verificados originales: Python básico 26 archivos/20 participantes con archivos; POO 19/19; NumPy 19/19; EDA 25/19; comparativa 19/19. Las descargas fallidas parciales se conservan como tales; usar exclusivamente inventarios `descarga_completada`.
- [x] Python básico y POO ya tienen **19 calificaciones publicadas cada una** y sus notas/feedback coinciden exactamente con los CSV corregidos locales del 25/10. Las otras tres tareas no tienen notas. **Las cinco hojas tienen máximo 10 en sus 20 filas** y permiten consultar el formulario de importación offline.
- [x] Contrastadas y revisadas las dos entregas actualizadas de una misma persona en básico y POO, sin repetir la corrección del resto: propuestas **9,0** y **8,7** frente a 8,4 y 7,4 publicadas. Ejecutadas aisladamente sin red; en POO persisten llamadas obsoletas a `__rep__` en c8/c10, tratadas como una única causa. Propuestas pendientes, notas publicadas intactas. Informes/JSON en `resultados/2026-11-08-revision/` y copias/comandos en `trabajo/revision-2026-11-08/` de ambas tareas.
- [x] En básico, una entrega sigue aportando los mismos cuadernos del 25/10 y falta el cuaderno de prácticas solicitado; conserva ausencia de nota y feedback previo, sin propuesta nueva ni cero. En POO otra persona no tiene entrega. Verificada conservación de 137 archivos previos de básico y 104 de POO.
- [x] Completada la corrección local de **19 entregas de NumPy, 19 de EDA NumPy y 19 de comparativa** siguiendo los roles de la skill: rúbrica/evidencias individuales, inventarios y correspondencias explícitas por correo único exacto, propuestas JSON y CSV de informe local, feedback separado y comprobaciones de integridad. Resultados en `resultados/2026-11-08-r01/` dentro de cada actividad y copias/registros en `trabajo/correccion-2026-11-08/`. **Todas las propuestas siguen pendientes de validación**, sin CSV importable con notas nuevas y sin publicación en Moodle.
- [x] NumPy: 18 ejercicios por entrega (342 valoraciones), ejecución aislada sin red ni instalaciones y revisión de código/salidas; pesos base UD1 40/25/20/15 con concreción provisional. **Alcance confirmado por el profesor:** todo ejercicio no marcado expresamente como opcional es obligatorio. Puede darse por cubierto un ejercicio anterior ausente si una resolución posterior más compleja demuestra las competencias que exigía; registrar la correspondencia concreta y no inferir cobertura por dificultad genérica. Revisar especialmente ejercicios sin fuente, errores propios y salidas guardadas obsoletas. Una ausencia sin cero automático. Integridad de 46 archivos fuente verificada.
- [x] EDA: contrastados los dos adjuntos reales, revisados 28 documentos de 19 entregas y ejecutados con aislamiento; pesos base 40/25/20/15 con concreción provisional. **Decisión docente definitiva:** son obligatorios **los dos cuadernos** (empleados y edificios); el profesor rectificó su primera impresión y no queda nada por identificar. Una ausencia sin cero. Integridad de 53 archivos fuente verificada.
- [x] Recalibradas las 19 propuestas de EDA en `UD1-eda-numpy/resultados/2026-11-08-r02/` (r01 conservada byte a byte): 50 % por contexto con rúbrica 40/25/20/15 dentro de cada uno, reparto provisional pendiente de aprobación. Cálculo exacto sin redondeos intermedios y redondeo final HALF_UP a dos decimales. 9 entregas tienen ambos contextos, 9 carecen de edificios y 1 de empleados; 14 propuestas cambian respecto a r01 y 10 quedan por debajo de 5 (4,49–4,96). El contexto ausente puntúa cero en sus criterios sin convertirse en ausencia completa; los aciertos de un dataset no cubren respuestas del otro. Media r02: 7,06. Generador `recalibrar_r02.py`, comparativa r01→r02, 19 JSON por contexto, feedback actualizado con avisos de cuaderno faltante y verificación de 212 archivos previos intactos. Sin reejecutar entregas; la publicación posterior de feedback se registra en la entrada siguiente.
- [x] Índices globales consolidados con EDA r02 y NumPy r02: la cifra sigue siendo **58 propuestas numéricas** (no se añade lote nuevo); `RESUMEN_CORRECCION_UD1_2026-11-08.md`, `RESUMEN_PROPUESTAS_UD1_2026-11-08.csv` y `VERIFICACION_CONSOLIDACION_UD1_2026-11-08.json` reflejan los informes vigentes r02 de NumPy y EDA.
- [x] **Política de entrega tardía:** el alumnado con un cuaderno pendiente todavía puede entregarlo; fuera de plazo se aplica la penalización gradual de las normas comunes (5 % de la calificación obtenida por cada periodo de 24 h iniciado, máximo 35 %). Las propuestas de esas personas quedan **provisionales** hasta la posible reentrega. Documento `UD1-eda-numpy/resultados/2026-11-08-r02/politica-entrega-tardia-y-feedback.md`.
- [x] **Feedback publicado en Moodle (solo comentarios, sin notas):** tarea `404710`, 09/11/2026. Verificado tras nueva descarga: **0 calificaciones modificadas y 10 comentarios** publicados. Nueve avisos por falta del cuaderno de edificios y uno por falta del de empleados; todos indican que aún pueden entregar y la penalización por retraso. Propuestas numéricas sin publicar ni validar. Evidencias en `UD1-eda-numpy/subidas-moodle/fase-feedback-20261109/subidas-moodle/20261109T011254275680Z/` y registro `publicacion-feedback-moodle-20261109.md`. Se usó `--permitir-fechas-internas` porque la vista previa inicial omitía filas sin registro de calificación, tras comprobar que notas y feedback seguían intactos.
- [ ] Recalcular, cuando el profesor lo indique, las propuestas de quienes reentreguen el cuaderno pendiente, aplicando la penalización por retraso correspondiente; después validar las notas definitivas. No publicar notas automáticamente.
- [x] Comparativa: aplicada la rúbrica publicada de cuatro criterios al 25 %, con lectura individual y contraste visual de PDF cuando la extracción no recoge imágenes/tablas. El notebook R es referencia, no la comparativa pedida. Una entrega contiene solo la práctica R: **sin nota por posible entrega errónea**, por decisión docente del 08/11 (empezó tarde y puede haberse equivocado). Retirado el cero provisional, incluidos los criterios; aviso local preparado y pendiente de aclaración o reentrega. Otra persona no tiene entrega, sin propuesta. Integridad de 47 archivos fuente verificada.
- [x] Consolidación local actualizada tras la decisión sobre esa entrega: **58 propuestas numéricas pendientes** (56 primeras correcciones y dos revisiones puntuales), 20 personas y 100 filas actividad/persona en informe local. Índice con tabla completa y enlaces a los cinco informes: `01-fundamentos-python/99-profesor/00-entregas-y-correcciones/RESUMEN_CORRECCION_UD1_2026-11-08.md`; informe tabular `RESUMEN_PROPUESTAS_UD1_2026-11-08.csv` y comprobación `VERIFICACION_CONSOLIDACION_UD1_2026-11-08.json`, en la misma carpeta. JSON, resumen, feedback, informe y generador de comparativa actualizados para mantener sin nota la posible entrega errónea. Verificados IDs, conteos, rango 0–10, máximos 10 y notas validadas vacías. Este CSV es solo un informe, no una hoja importable. Moodle queda intacto en notas; el feedback de EDA publicado después consta en su entrada.
- [x] Ejecutado `graphify update .` tras los scripts de preparación/corrección y el ajuste del generador para la posible entrega errónea sin nota: 4099 nodos, 5393 aristas y 463 comunidades; actualización AST y copia automática en `graphify-out/2026-11-08/`. Las etiquetas de comunidades necesitan actualización si se desea regeneración semántica; no afecta a las evidencias de corrección.
- [x] Resuelta la duda de obligatoriedad de NumPy: todos los ejercicios sin marca opcional son obligatorios, con posible cobertura por evidencias posteriores más complejas.
- [x] Revisadas las siete entregas de NumPy con huecos/respuestas ajenas aplicando la cobertura posterior. Nueva revisión vigente `UD1-ejercicios-numpy/resultados/2026-11-08-r02/`, con r01 conservada íntegra: una entrega pasa de **7,45 a propuesta 8,40**; E3 se acredita por E16 (cuadrado vectorizado) y E5 por E11/E15 (creación/asignación por subregiones y damero). Se dispensa repetir los datos/dimensiones de E5, sin afirmar que entregó su borde literal. E1/E2/E4 de esa entrega siguen sin acreditar diagonal/desviación/z-score. Las otras 18 propuestas no cambian. Auditoría completa en `revision-cobertura-docente.md`, evidencias posteriores con celdas/hashes en los JSON; verificación de 342 valoraciones, 46 fuentes intactas y notas pendientes superada.
- [x] Recalibradas las 19 propuestas de EDA exigiendo ambos cuadernos, conservando r01 como histórico e indicando por alumno cuáles se entregaron y qué evidencia falta. (Detalle en las entradas anteriores de este bloque; la tabla completa está en `UD1-eda-numpy/resultados/2026-11-08-r02/comparativa-r01-r02.md`.)
- [ ] Resolver con el profesor la concreción de rúbrica de NumPy/EDA (40/25/20/15 y reparto 50/50 de EDA, ambos provisionales) y validar sus propuestas tras los ajustes r02. Resolver incidencias y validar o ajustar también las dos propuestas de revisión; solicitar a la persona con el cuaderno incorrecto la reentrega correcta. No publicar automáticamente.
- **Rutas:** `01-fundamentos-python/99-profesor/00-entregas-y-correcciones/` (resumen y cinco actividades), `graphify-out/` y esta hoja de ruta. Siguiente paso: revisar el resumen con el profesor y confirmar rúbrica/alcance de NumPy y EDA antes de validar propuestas. La corrección solicitada queda local y Moodle intacto; UD2 se abordará después.

## PDF de las presentaciones del piloto — 2026-11-03

- [x] Generados localmente `02-tratamiento-datos/99-profesor/presentaciones/01-elegir-grafico.pdf` y `02-construir-comunicar.pdf` desde sus fuentes Markdown mediante Marp CLI 4.5.1. Los PDF están ignorados por Git y quedan solo en este equipo; se conservaron los archivos preexistentes.
- [x] Validados ambos PDF con `pdfinfo` (10 páginas cada uno), extracción de texto con `pdftotext` y comprobación de apertura/renderizado con `qpdf --check`/`pdftoppm`.
- Siguiente paso: ninguno para esta generación; la activación o distribución en Moodle sigue siendo una decisión docente aparte.

## Horario semanal confirmado — 2026-11-08

- [x] **Lunes: sesiones de 3 h. Martes y miércoles: 2 h.**
- [x] Los guiones de 2 h encajan martes/miércoles. El guion 04 conserva una alternativa reducida de 120 min y un horario completo de 180 min para el lunes, que se sigue por separado.
- [x] Sesión del lunes: Seaborn/Plotly/EDA con recordatorio de Matplotlib; ML como ampliación condicionada al avance. Se usa el §5b revisado el 09/11, sin añadir otra hora al cierre del horario corto.

## Piloto de formato práctico — Matplotlib 2 h (2026-10-28)

- [x] Diseñado el piloto con caso conductor **«informe de personal»** (240 empleados sintéticos + tabla mensual), **demo del profesor con datos distintos** (librería, 8–10 min, un solo gráfico de principio a fin), dos presentaciones cortas, práctica por situaciones y galería final.
- [x] Creado `02-tratamiento-datos/99-profesor/03-GUION_PILOTO_MATPLOTLIB_2H.md`: orden de sesión 0–120, checkpoints, entregables, evaluación, contingencias y métricas del piloto. El guion anterior `02-GUION_DECIMA_CLASE_PIA_MATPLOTLIB.md` queda como referencia detallada de celdas y precauciones.
- [x] Creado `02-tratamiento-datos/03-practicas/caso-informe-personal.md`: contexto, decisión, diccionario de datos, orden de las cinco situaciones (cuatro gráficos + panel), entregables, checklist y reglas de entrega.
- [x] **Reutilización decidida:** teoría 06/07/08 y notebooks 07/08/09/10 se mantienen como referencia; 08/09 se usan solo como fuente de celdas; `02_matplotlib_hazlo_tu.ipynb` ya está adaptado al caso; el material avanzado queda fuera del piloto. No se tira nada.
- [x] **Cuaderno adaptado:** `03-practicas/02_matplotlib_hazlo_tu.ipynb` pasa a 22 celdas con 240 empleados, 12 meses, cinco situaciones, checkpoints con `assert`, panel `panel_personal.png/.svg`, interpretación, reto y ticket. Las soluciones docentes se actualizaron y los cinco checkpoints se validaron contra ellas.
- [x] **Presentaciones cortas creadas:** `99-profesor/presentaciones/01-elegir-grafico.md` y `02-construir-comunicar.md` (10 diapositivas cada una, incluida portada), más un README de uso. La teoría 06/07/08 permanece como referencia.
- [x] `entrega-graficas.md` redirige la entrega estática a `caso-informe-personal.md`; la parte de Plotly se conserva para otra clase.
- [x] **Publicación:** `teacher/main` en `525b43ca` (guion, presentaciones, soluciones y hoja de ruta) y `origin/main` en `2b76c84c` (solo ficha, cuaderno, `entrega-graficas.md` y README). Validación: JSON del cuaderno, cinco checkpoints contra las soluciones, PNG/SVG y `mkdocs build --strict`; publicación selectiva verificada sin material docente.
- [ ] **Pendiente:** publicar/activar ficha, cuaderno y tarea en Moodle; ensayar tiempos.
- **Métricas:** minutos reales de explicación, parejas que terminan la práctica base y parejas que llegan al panel o al reto.

## Guion 3 h — Seaborn, Plotly y EDA — 2026-10-28

- [x] Creado `02-tratamiento-datos/99-profesor/04-GUION_SESION_SEABORN_PLOTLY_EDA_3H.md`, con horario principal de 180 min (§5b, lunes) y alternativa reducida de 120 min (§5); §5b reorganizado en la revisión final del 09/11 para ampliar práctica y condicionar ML al avance real.
- [x] **Decisión de alcance:** una sola sesión con esos bloques; **pandas avanzado** queda como lectura previa/clínica y **Polars, DuckDB, cuDF y Altair** para otra clase. No se intenta meter todo.
- [x] **Dataset único local:** `05-recursos/datasets/titanic.csv` (891 filas). No se usan Kaggle, `sns.load_dataset` ni descargas en clase. `12/13/14` quedan como referencia, no como sesión completa.
- [x] Revisado el uso de scikit-learn: los ejemplos `12/13/14` incluyen entrenamiento y evaluación de modelos; el puente de esta sesión usa sklearn **solo para preprocesado** (split, imputación, one-hot y escalado), sin entrenar ni evaluar. El modelado sigue siendo contenido posterior de UD3.
- [x] **Entorno `ud2` creado y verificado:** `pixi.toml`/`pixi.lock` con Python 3.12.16, Matplotlib 3.11.2, Seaborn 0.13.2, Plotly 6.9.0, scikit-learn 1.9.1, PyArrow 21.0.0, pandas 2.3.3 y NumPy 2.5.4. `pixi install --environment ud2` completado. El `pixi.lock` crece unas 10,5k líneas por los paquetes multiplataforma de `ud2`; no se eliminan paquetes existentes, solo cambian metadatos de tamaño/timestamp.
- [x] **Cuaderno y solución creados/validados:** `03-practicas/04_sesion_titanic.ipynb` (19 celdas, checkpoints y sección ML), `03-practicas/entrega-titanic.md` y `99-profesor/practicas/04_sesion_titanic_SOLUCIONES.py`. Validado con `ud2`: 712/179 filas, 12 columnas, cero NaN y HTML de 4,9 MB.
- [x] **Documentación pública actualizada:** `docs/guia-inicio.md` incluye el entorno `ud2`; el README de UD2 y `10a-guia-proyecto-python-pixi.md` indican `pixi run --environment ud2` y sus dependencias.
- [ ] **Pendiente:** publicar tarea de Matplotlib, cuaderno/ficha/tarea de Titanic y materiales en Moodle; registrar el avance real tras la clase.
- **Continuidad:** retomar primero lo que quede de gráficos/EDA/ML; después clínica pandas y alternativas ligeras. cuDF/Altair como demo opcional o autoestudio. UD3 retoma modelado y evaluación independiente.

## Revisión de pandas avanzado y Polars — 2026-11-09

- [x] Revisado y corregido `02-tratamiento-datos/02-ejemplos/06_pandas_avanzado_con_graficos.ipynb`: se sustituyó la comparativa Polars por una integración autocontenida de pandas avanzado con gráficos, sin reenumerar archivos.
- [x] Identificados como materiales de pandas avanzado sin Polars `04_pandas_avanzado_demo.ipynb` y `05_pandas_avanzado_extendido.ipynb`; ambos importan pandas/NumPy y no contienen referencias a Polars.
- [x] Antes de la transformación se detectó además `27_pandas_vs_polars.ipynb`, ya enlazado desde `18-guia-polars-duckdb.md`: era prácticamente un duplicado del 06 Polars (50 celdas y 30 menciones); 27 corregía con comillas triples el literal multilínea mal delimitado en la versión antigua de 06.
- [x] Verificado que `16-guia-pandas-visualizacion.md` puede seguir enlazando el 06: ahora el notebook sí corresponde a pandas avanzado con visualización integrada; 27 permanece como comparativa Polars–Pandas.
- [x] Ejecutadas las nueve celdas de código con el Python directo del entorno `ud2`: dataset reproducible de 180 filas, gráficos sin red, `Axes` comprobado y guardado temporal eliminado. `nbformat` válido y sin menciones/importaciones de Polars o Seaborn.
- **Siguiente paso:** mantener 04, 05 y 06 como secuencia de pandas avanzado; usar 27 para la comparativa Polars–Pandas.

## Revisión de cuadernos Polars — 2026-11-09

- [x] Comprobado que la comparación Pandas–Polars corresponde a `27_pandas_vs_polars.ipynb`; no hace falta mezclarla en la introducción ni en la práctica de Polars.
- [x] Estado inicial auditado: 24 solo construía datos con pandas sin ejecutar operaciones Polars; 25 solo importaba librerías sin ejemplos operativos; 26 mezclaba pandas/NumPy/sklearn con Polars; 28 era un ejemplo pandas incompleto.
- [x] Confirmado que Polars puede crear y leer sus propios `DataFrame`/`Series` sin pandas (`pl.DataFrame`, `pl.Series`, `pl.read_csv`/`pl.scan_csv`). Los imports pandas de 24/25 son una elección del material actual, no un requisito de Polars; la configuración Pixi sí incluye pandas en `base` y Polars como dependencia global.
- [x] Rehecho `24_polars_intro.ipynb` como introducción progresiva con `Series`, `DataFrame`, esquema, selección, filtros, expresiones, nulos, ordenación y agregación; sin pandas/NumPy. Ejecutadas sus ocho celdas con Polars 2.1.0.
- [x] Rehecho `25_polars_operaciones.ipynb` como práctica intermedia con expresiones, limpieza, agrupaciones, joins validados y consulta lazy; sin pandas/NumPy. El autor verificó las ocho celdas; IDs añadidos a todas las celdas.
- [x] Rehechos `26_polars_avanzado_con_graficos.ipynb` y `28_transformaciones_avanzadas.ipynb` como cuadernos autónomos de Polars; 26 usa gráficos Matplotlib con listas nativas y 28 cubre LazyFrame, ventanas, `join_asof` y agregaciones temporales.
- [x] Alineadas las guías 12 y 18 con la progresión 24–26 Polars, 27 comparación y 28 avanzado; la interoperabilidad Pandas queda en 27.
- [x] Corregidos los fallos de integración: cast categórico de 26 compatible con Polars 2.1.0 y etiqueta ajustada para identificar el dataset como sintético; comprensión temporal de 28 corregida y ordenación/`join_asof` explícitos sin warnings.
- [x] Ejecutadas secuencialmente todas las celdas de 24 (8), 25 (8), 26 (14) y 28 (6) con Polars 2.1.0. JSON/nbformat validado sin warnings; los imports de código son Polars, biblioteca estándar y Matplotlib solo para los gráficos de 26; sin pandas, NumPy ni sklearn.
- [x] Validación final: `mkdocs build --strict` correcto (73,17 s), `git diff --check` correcto y `graphify update .` correcto (4139 nodos/5467 aristas). Guías enlazan la progresión; 27 permanece como comparación bilateral.
- **Siguiente paso:** ninguno para esta revisión. Los cuadernos Polars usan exclusivamente sus APIs sin importar pandas; el entorno general Pixi conserva pandas en `base`, por lo que un entorno aislado sin pandas quedaría como decisión opcional futura.

## Propuesta acordada: actividad cooperativa de EDA con motores alternativos — 2026-11-09

- [x] **Guiones estandarizados:** creada skill global `guiones-clase` en `/home/jmsa/.agents/skills/guiones-clase/`, con plantilla y reglas de orden, tipos de bloque, rutas visibles, demos contextualizadas y seguimiento real. Instrucción de uso añadida al AGENTS global de OpenCode para cualquier módulo; no se modifican tareas ni evaluación por este cambio.
- [x] **Avance real confirmado por el profesor:** actividad de motores terminada y presentaciones realizadas; CRISP-DM y preparación para ML trabajados. Práctica del primer clasificador presentada, pendiente de ejecución por el alumnado en la siguiente clase. No volver a planificar mezcla/exposiciones como pendientes.
- [ ] **Evidencias:** cuando se descarguen las entregas, el profesor incorporará en su carpeta de descarga las presentaciones recibidas por correo. Aún no descargadas/archivadas ni corregidas en este turno.
- [x] **Guion siguiente ordenado:** `03-machine-learning/99-profesor/03-GUION_SIGUIENTE_CLASE_PRIMER_CLASIFICADOR_2H.md`, 120 min con rutas visibles, archivo/sección/acción por tramo y un solo notebook principal (01 de prácticas UD3). El 04 de prácticas UD2 es antecedente, no tarea posterior; preparación/inspección integrada en 01. Teoría 05b como apoyo, modelos básicos/GridSearch después. Demo antifuga ampliada con contexto, comparación correcta/incorrecta (200/250) y alcance de la demostración. Guion lunes marcado histórico.
- [x] **Último repaso para la clase del 16/11:** ZIP de ML verificado contra sus cuatro fuentes, extraído y ejecutado con kernel nuevo `ud2`; CSV intacto, 712/179 filas y resultados coherentes. Retirado de la guía el enlace a un capítulo ausente del paquete. Guion ampliado con arranque rápido del equipo docente, comprobación de kernel/CSV y recordatorio de usar la práctica corta, no GridSearch. Confirmado kernelspec `ud2` con ruta existente, horario continuo de 180 min y enlaces del guion correctos. No se modifica ni redistribuye la tarea activa de motores. Sigue pendiente facilitar ZIP de ML al alumnado por el canal autorizado y comprobar sus entornos.
- [x] **Primer recorrido CPU de UD3 preparado el 16/11:** `03-machine-learning/03-practicas/01-primer-clasificador-titanic.ipynb`, README y CSV original de UD2; ZIP autónomo local `01-primer-clasificador-titanic-moodle.zip` con los tres. Practica X/y, split estratificado, pipeline sin fuga, base `DummyClassifier`, regresión logística, matriz y checkpoints; reconoce que el EDA previo de todo el conjunto limita la independencia de la evaluación. Sin nueva entrega ni porcentajes. Guía 05 adaptada al CSV; microdemo con datos distintos y copia ejecutada en `03-machine-learning/99-profesor/`. ZIP extraído y ejecutado con kernels nuevos de `ud2` y `ud3`; microdemo ejecutada, enlaces y horario del guion preservados. Exactitud demostrativa base 0,615/modelo 0,804 en `ud2`, no garantía de calidad.
- [x] **Distribución del primer recorrido verificada (18/11):** ZIP de cuatro archivos disponible y actualizado en Moodle, tarea existente 492248; descarga verificada contra el local. Solo se sustituyó el LEEME sin logística docente dentro del ZIP; notebook, CSV y teoría ya coincidían. El ejemplo de modelos básicos es posterior y no se añade ahora. Publicación GitHub previa en `d66ec816`; Moodle confirmado en este turno.
- [x] **Alternativa por caída de Moodle (18/11):** publicado y luego actualizado en el tablón de Classroom del curso `Programacion_IA-26_27` el anuncio «Práctica de hoy: primer clasificador con Titanic». Adjunta `01-primer-clasificador-titanic-moodle.zip` (notebook, CSV, LEEME y 05b) y `Moodle/02-UD2/03-practicas/00-FAQ-Repaso-pandas-classroom.zip` (FAQ, instrucciones y los ocho datasets usados). El ZIP del FAQ pesa 9,47 MB y pasó CRC. Se verificaron anuncio y ambos adjuntos en el tablón; las instrucciones explican extraer cada paquete, mantener `datasets/` para el FAQ y ejecutar el cuaderno desde la carpeta extraída. El aula no requiere descargar datos ni instalar paquetes si ya está configurado el entorno.
- [ ] **Continuación:** comprobar entorno/avance del alumnado. El kernelspec local `ud3` apunta a ruta antigua; el ensayo empleó uno temporal correcto. El cuaderno histórico 02 conserva pendientes fuera de GridSearch.
- [x] **Handoff de teoría UD3 (16/11):** `06-guia-creacion-datasets-propios.md` revisada y reescrita para alumnado; subirla junto a `05a` y `05` para conservar los enlaces relativos. Las revisiones de `08`, `09` y `11` quedan para continuación, en ese orden y de una en una; después se abordará `10`, que depende del repositorio/Pixi. No se ha subido todavía ninguna de estas guías a Moodle.
- [x] **Handoff a otro ordenador:** el árbol local de la rama `teacher` contiene cambios sin consolidar, incluido el ZIP de primera clasificación (ignorado por Git). El profesor trasladará el árbol completo con Unison y hará los commits desde el otro ordenador. **No alternar commits entre ambos equipos**: mantener un único ordenador como autoridad para commit evita divergencias/conflictos al sincronizar el árbol. No se ha hecho commit/push en este equipo ni se ha publicado el ZIP en Moodle; esto es independiente de `origin/main`.
- [x] **Teoría y GridSearch (16/11):** añadido `01-teoria/05b-primeros-clasificadores.md` y resumen al notebook inicial: Dummy, regresión logística, probabilidades, preparación y errores. ZIP local actualizado con guía y reejecutado; copia docente actualizada. GridSearch del cuaderno 02 sustituido por ejemplo independiente `wine`, pipeline y CV estratificada de entrenamiento, test reservado; ejecutado aisladamente. El resto del cuaderno histórico sigue sin validarse íntegramente (carga Titanic/Seaborn, Ames/OpenML). No adelantar GridSearch a la primera sesión.
- [x] **Titanic histórico sin fuga de codificación (16/11):** `02-ejemplos/02-bloque2-scikitlearn-modelos-basicos.ipynb` separa X/y y train/test antes de imputar/codificar; pipeline con mediana/moda/OneHotEncoder y RandomForest ajustado solo con entrenamiento. El propio cuaderno explica la fuga y categorías no vistas. Ensayado el bloque aislado sin red con CSV original y nombres equivalentes; verificados mediana de entrenamiento y categoría desconocida. Se conserva la carga Seaborn sin comprobar acceso real y no se valida Ames.
- [x] Actualizado el grafo AST con `graphify update .` (4172 nodos y 5476 aristas; copia `graphify-out/2026-11-16/`); `git diff --check` correcto. No se ha hecho extracción semántica.
- [x] **Guion del lunes 16/11 preparado:** `03-machine-learning/99-profesor/01-GUION_LUNES_CIERRE_MOTORES_ENTRADA_ML_3H.md`: primera hora de grupos mixtos, puesta en común de baja presión desde el sitio y entrada práctica a ML. Incluye horario de 180 min, preguntas/checkpoints, alternativa con exposiciones completas y plan sin ejecución si el recorrido técnico no está preparado. No cambia la tarea distribuida ni cancela su presentación prevista. La adaptación/validación del primer recorrido CPU sigue pendiente; el guion no equivale a un notebook probado.
- **Avance actualizado tras la clase:** motores y presentaciones terminados; CRISP-DM y preparación trabajados. Recorrido CPU preparado y presentado; alumnado pendiente de ejecutar 01 y su cierre en la siguiente sesión. El plan del 15/11 queda superado por este estado real.
- [x] **Revisión tras lo comunicado por el profesor (10/11):** la actividad se ha planteado en clase como trabajo por herramientas sobre el mismo problema y posterior exposición de conclusiones. Leídos el enunciado `actividad-comparativa-motores-titanic.md` y los tres cuadernos; se confirma el diseño equipos expertos → grupos mixtos → presentación, CSV/preguntas comunes y exclusión explícita de benchmarks/causalidad. No se presuponen terminadas las entregas o exposiciones ni iniciado todavía el modelado de UD3.
- [x] **Contrato de resultados unificado (10/11):** los tres cuadernos producen claves comunes y `total` (del grupo), `supervivientes` y `tasa`; retiradas las columnas `n`/totales globales repetidos. Fijado el orden de sexo, clase/cruce y edad (`<18`, `>=18`); se imprime SHA-256 del CSV. Polars y DuckDB reejecutados con nbconvert en `ud2`; las cinco tablas coinciden en claves, orden, conteos y tasas, con denominadores 314/577 por sexo y 113/601 por edad; original intacto.
- [x] **Entregas y exposición concretadas (10/11):** creado `03-practicas/entrega-comparativa-motores-titanic.md`, con un ZIP experto (cuaderno + ficha) y un ZIP mixto (informe + PDF), códigos/nombres de archivo, plantillas y checklists. Exposición de 5 min + 2 de preguntas, máximo cinco diapositivas y aportación de todos; horario de 180 min y alternativa de 2 h con exposición posterior. Grupos mixtos de 3–4 con los tres motores representados. Enunciado y README enlazan la entrega.
- [x] **Pregunta propia incorporada:** cada cuaderno incluye enunciado/celda de trabajo adicional, filtro y población/denominador explícitos, interpretación y limitación. Los resultados propios no se confunden con la paridad del núcleo común; sin GPU se entrega código/pregunta cuDF pendiente sin cifras inventadas. No se añaden porcentajes ni benchmarks a la valoración.
- [x] **Decisión docente:** añadir DuckDB junto a Polars y cuDF en una actividad práctica comparativa, sin impartir una clase expositiva separada por herramienta. El alumnado aprenderá cada API resolviendo una parte común del EDA de Titanic.
- [x] **Estructura prevista:** equipos expertos por motor (Polars, cuDF/RAPIDS en Colab y DuckDB/SQL); después, grupos mixtos de tres con una persona experta de cada equipo que comparte resultados y limitaciones. Cada estudiante profundiza en una herramienta, no tiene que completar las tres.
- [x] **Cierre previsto:** una persona de Polars, una de DuckDB y una de cuDF presentan el trabajo del grupo mixto al resto de la clase. Se puede plantear como reto amistoso entre equipos, puntuando calidad de evidencia, claridad de explicación y criterio para elegir herramienta. **No se puntúan rapidez, tiempo de ejecución ni un “motor ganador”.**
- [x] **Pregunta guía:** explorar qué variables del Titanic se asocian con la supervivencia y cómo cambia la tasa observada entre grupos; describir asociación, no causalidad.
- [x] **Continuidad con ML:** reutilizar el dataset y las hipótesis en los primeros pasos de modelado. `Survived` será el objetivo `y`, nunca una característica `X`; reservar split antes de ajustar/preprocesar y evitar fuga de información.
- [x] **Decisión de entorno:** cuDF se trabajará en Colab con comprobación inicial de GPU/import; no exigir instalación local de RAPIDS. DuckDB se presentará como paradigma SQL, no como API DataFrame directamente intercambiable.
- [x] Verificados el CSV local (891 × 12; `Age` 177 nulos, `Cabin` 687, `Embarked` 2) y el entorno `ud2` (Python 3.12, pandas 2.3.3, Polars 2.1.0, DuckDB 2.0.0). Los ejemplos existentes de Polars/DuckDB son sintéticos; el notebook `04_sesion_titanic.ipynb` es la referencia real.
- [x] Revisado el plan por @oracle: aprobación condicionada a limitar el núcleo a carga, esquema/nulos, supervivencia por sexo/clase/cruce y edad; fijar contrato exacto, resultados de referencia, fallback etiquetado como “no ejecución de cuDF”, citas NVIDIA y asserts de paridad.
- [x] Crear `03-practicas/actividad-comparativa-motores-titanic.md` con consigna jigsaw, tiempos, criterios, plantilla de informe y puente a ML; enlazarla desde la guía de unidad y la ficha Titanic existente.
- [x] Crear y ejecutar `03-practicas/eda_titanic_polars.ipynb` en Pixi `ud2`: shape, columnas/nulos y resultados sexo/clase/cruce/edad verificados por asserts; salida correcta.
- [x] Crear `03-practicas/eda_titanic_cudf_colab.ipynb` con carga local/Drive, detección de dispositivo CUDA, estados separados y assertions. JSON/nbformat válidos; no se pudo ejecutar cuDF aquí porque `nvidia-smi` devuelve 127 y no hay GPU.
- [x] Crear y ejecutar completamente `03-practicas/eda_titanic_duckdb.ipynb` en Pixi `ud2`. Se corrigieron dos gotchas de DuckDB 2.0: `DuckDBPyRelation` no ofrece `fetchone()` y los resultados parciales bloquean nuevas consultas hasta consumirlos.
- [x] Validar notebooks Polars y DuckDB en Pixi `ud2` con `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=120`; ambos finalizaron con exit status 0 y sus asserts de recuentos/tasas superaron.
- [x] Validar los tres notebooks con nbformat y parseo de celdas Python; Colab cuDF tiene rutas separadas de GPU/no GPU/error, comprobación `nvidia-smi`/CuPy, columnas/nulos/recuentos y fallback **NO EJECUCIÓN DE CUDF**. Se ejecutó el preflight y la celda de referencia en el entorno sin GPU: estado explícito y tabla disponible.
- [x] `mkdocs build --strict`, `git diff --check` y `graphify update .` superados; grafo actualizado (4151 nodos/5481 aristas).
- [x] **Guarda cuDF corregida (10/11):** comprobar dispositivo y asignación CUDA antes de permitir la carga; distinguir `LISTO PARA EJECUTAR CUDF` de lectura realmente realizada, no solicitar archivo ni llamar a `read_csv` si el estado no es válido. Fallos de carga dejan el error explícito y los siguientes cálculos se saltan; referencias precomputadas y pregunta propia pendiente claramente etiquetadas. Agregación cuDF con `size`/`sum`, salida ordenada y el mismo contrato de columnas que los otros motores.
- [x] **Validación de los cuatro arreglos:** Polars y DuckDB ejecutados en `ud2` (2.1.0/2.0.0), comprobadas sus cinco tablas y paridad exacta de conteos/orden y tasas con tolerancia 1e-6; misma huella CSV y carga también desde carpeta plana. Tres notebooks válidos/sintaxis correcta, preguntas propias presentes, enlaces y horario 0–180 continuos; `mkdocs build --strict` y `git diff --check` correctos. Siete escenarios cuDF simulados verifican solo el control de flujo (sin GPU, import sin GPU, CUDA no utilizable, cuDF ausente, error de lectura, archivo incorrecto y transición de carga correcta); **no acreditan cálculos reales en GPU**. Preflight local real: `ERROR DE INSTALACIÓN`; sin ejecutar el análisis cuDF.
- [x] **Bloqueo de entorno resuelto:** Pixi rechazaba `environments.ud2.dependencies` y `environments.ud2.target...`; movidas DuckDB y su CLI Linux a las tablas de `feature.ud2`. `pixi install --locked --environment ud2` acepta el manifiesto y lock actuales. Se conservan las otras dependencias y cambios previos del profesor; no se instala RAPIDS localmente.
- [x] **Corrección de distribución:** como el alumnado no dispone del árbol del repositorio, no se dependerá de `pixi.toml`/`pixi.lock` ni de GitHub Pages. El entorno Pixi queda como herramienta de validación docente; el alumnado recibe archivos autónomos por Moodle.
- [x] Creado `03-practicas/requirements-titanic-multimotor.txt` con versiones fijadas de Python 3.12: DuckDB 2.0.0, Polars 2.1.0, pandas 2.3.3 (conversión `.df()`), JupyterLab 4.6.6 e ipykernel 6.31.0. La consigna incluye venv/instalación para Windows y macOS/Linux.
- [x] Creado localmente `03-practicas/actividad-titanic-multimotor-moodle.zip` para entrega directa: consigna, requirements, los tres notebooks y el CSV original; verificados los seis miembros y su contenido contra los archivos fuente. El `.zip` coincide con la regla global de exclusión y no se versiona.
- [ ] Subir manualmente ese ZIP a Moodle y comprobar que el alumnado puede descargarlo y extraerlo; no se ha realizado ninguna acción en Moodle.
- [x] Confirmado por el profesor: cuDF/cuML funcionan en Colab si se ejecuta el runtime sin instalación adicional; los errores aparecen después de que el alumnado instala RAPIDS manualmente. El instalador no forma parte del flujo normal.
- [x] Retirada la celda ejecutable del instalador del notebook para que `Run all` no sobrescriba ni mezcle el RAPIDS preinstalado. Retiradas también las recetas de instalación en texto (15/11); el flujo habitual es GPU → preflight → continuar si cuDF está listo.
- [x] Corregida la celda 6 de assertions para evitar pandas: las filas se buscan con máscaras booleanas cuDF por clave, incluso en agrupaciones compuestas int/string; agregados y validaciones siguen en cuDF.
- [x] Validado `pixi install --locked --environment ud2` (exit 0), `nbformat.validate` del notebook Colab (17 celdas, IDs únicos tras retirar el instalador ejecutable) y `mkdocs build --strict` (exit 0; solo aviso general del tema sobre MkDocs 2.0).
- [x] Grafo actualizado tras los cambios: `graphify update .`, solo AST, 4157 nodos/5461 aristas y copia `graphify-out/2026-11-10/`; sin extracción semántica nueva.
- [x] **Confirmación docente (15/11):** cuDF funciona en Colab y no bloquea la actividad. Las incidencias de clase aparecieron al instalar RAPIDS sobre el entorno disponible. Retirados del notebook del alumnado los comandos/enlaces de instalación y la recuperación mediante instalador; la consigna solo permite GPU → comprobación → ejecución. Si falla, parar y consultar al profesor; si se alteró el entorno, volver a un runtime limpio, sin nuevas instalaciones.
- [x] Tras el reporte de errores de bibliotecas en Colab, corregido un ID duplicado entre celdas del notebook. Esto era un defecto de estructura y no se asume como causa de la carga de bibliotecas nativas.
- [x] Documentado el workaround operacional: ejecutar cuDF preinstalado, no reinstalar. El error exacto de `libcudf.so` no se recogió; no se afirma una causa nativa concreta.
- [x] **Consolidación y publicación autorizadas:** material docente y revisiones de UD2 subidos a `teacher/main` en `362da5ff`. Publicación selectiva al alumnado en `origin/main`, `9d18483a`: 19 archivos (actividad, tres cuadernos y entrega cooperativa; guías de unidad/Polars/DuckDB; ejemplos pandas avanzado 04–06 y Polars 24–26/28; enlace desde entrega Titanic, README y manifiesto/lock corregidos). Build estricto en la copia pública, estructura/sintaxis de 10 notebooks y `git diff --check` correctos; no se incluyen guiones/soluciones/checklist privado de UD3, hoja de ruta ni grafo docente.
- **Siguiente paso:** seguir el guion de 2 h del primer clasificador y registrar su ejecución real; descargar entregas de motores cuando se solicite, incorporando después las presentaciones recibidas por correo. No redistribuir la tarea de motores ya terminada: los cambios sin instaladores quedan para futuros cursos.

## Auditoría de transformaciones avanzadas — 2026-11-09

- [x] Auditado `02-tratamiento-datos/02-ejemplos/28_transformaciones_avanzadas.ipynb`: solo contiene un `groupby().sum()`, usa `pd` sin `import pandas as pd` y no aporta una transformación exclusiva frente a 04/05/06.
- [x] No se encontraron referencias documentales activas a 28; no es necesario conservarlo para mantener la numeración de los notebooks.
- [x] El archivo original `28_transformaciones_avanzadas.ipynb` se retiró por ser incompleto y duplicado de pandas; a petición del profesor se recreó en la misma ruta como contenido avanzado nativo Polars, manteniendo la numeración.

## Revisión tras la sesión con charla — 2026-10-28

- [x] El profesor indica que la charla redujo el trabajo de clase; no se da por completado el guion de la décima clase ni los notebooks 08/09. Falta concretar el último apartado realmente trabajado para ajustar la continuación.
- [x] Revisados los commits desde `94f6bb97`: ampliaciones de Markdown en los notebooks 01, 02, 03, 09, 10, 11 y 12 de UD2 con propósito, parámetros y ejemplos. Comparadas las celdas: código ejecutable y salidas conservados en los siete notebooks; no se trata de nuevas ejecuciones ni de correcciones funcionales. El dataset local `drinks.csv` y sus referencias ya figuran en el bloque específico de esta hoja de ruta.
- [x] Leído el nuevo `herramientas-ciencia-datos-ml-empresas-investigacion.md`: panorama de herramientas empresariales/académicas, itinerario de aprendizaje, reproducibilidad y fuentes. Permanece sin seguimiento en Git, en la raíz y sin integración en el itinerario; no se mueve ni publica en esta revisión. Sus fuentes fechadas son principalmente de 2024/2025: es un mapa cualitativo, no una medición actual de cuota de mercado.
- [x] Comprobada la sincronización con `git fetch origin` y `git fetch teacher`: rama docente local `3ba4ccb6`, seis commits por delante de `teacher/main` (`94f6bb97`) y ninguno por detrás; `origin/main` sigue en `b3071990`. No se han realizado commits ni pushes en esta comprobación.
- [x] Subidos los seis commits docentes a `teacher/main` (hasta `3ba4ccb6`). Publicadas selectivamente las ampliaciones de los siete notebooks y el dataset local con sus referencias en `origin/main`, commit `01c8d19d` (10 archivos). Para los notebooks se aplicaron solo los cambios explicativos recientes: código y salidas públicos previos conservados, sin incorporar el bloque Arrow pendiente de revisión. Validados los JSON, las celdas de código/salidas, la procedencia de los nuevos textos, la sintaxis del generador y el CSV (193 registros/seis columnas); `git diff --check` correcto.
- El documento nuevo de herramientas profesionales permanece local, sin seguimiento: no formaba parte de esta publicación autorizada. Siguiente paso docente: concretar el punto desde el que continuar Matplotlib y preparar Moodle si procede.

## Continuidad confirmada y siguiente clase — 2026-10-28

- [x] El profesor confirma que ya se impartió la clase de entornos, después de trabajar el guion de la octava clase. También están vistos EDA, EDA visual y fundamentos de Matplotlib. No se vuelven a programar esos bloques completos.
- [x] El siguiente punto es `08_matplotlib_parte1.ipynb` y después `09_matplotlib_parte2.ipynb`, en una sesión de 120 min con recordatorio breve de entornos y de lo último visto.
- [x] Creado `02-tratamiento-datos/99-profesor/02-GUION_DECIMA_CLASE_PIA_MATPLOTLIB.md`: 120 min continuos con recordatorio de entorno/EDA, selección de ejemplos de 08, panel y entrada condicional en 09. El guion distingue las partes internas de 08 del segundo fichero 09 y registra el punto real para continuar sin forzar el cierre.
- [x] Creados `03-practicas/02_matplotlib_hazlo_tu.ipynb` y `03-practicas/03_plotly_hazlo_tu.ipynb` dentro de UD2: mismo conjunto de datos sintéticos, sin descarga; cierre estático (PNG/SVG) y cierre Plotly para otra clase (HTML autónomo). Seguimiento individual hecho/no hecho, sin nota de acierto.
- [x] Añadido `03-practicas/entrega-graficas.md` con dos tareas y ZIP separados, listas de archivos, registro de completitud y declaración de ayuda. Soluciones privadas en `99-profesor/practicas/02_matplotlib_hazlo_tu_SOLUCIONES.py` y `03_plotly_hazlo_tu_SOLUCIONES.py`. Enlazados los cierres desde el README de UD2.
- [x] Validación: dos notebooks conformes a nbformat y plantillas ejecutables; soluciones contrastadas con datos idénticos en ambos cuadernos; medias 2600/2850/2450 €, mediana 2450 €, máximo id 12. PNG/SVG generados y panel inspeccionado; HTML probado en navegador con recursos HTTPS externos bloqueados: hover id 12, ocultar Web (12→8 puntos), restaurar (12), zoom y restablecer rangos. Horario continuo 0–120, 17 enlaces locales y `mkdocs build --strict` correctos.
- [x] Validación aislada con Python 3.12, pandas 2.3.3, Matplotlib 3.11.2 y Plotly 6.9.0; estáticas también ejecutadas con Matplotlib 3.9.2. El Python local tiene un Plotly antiguo incompatible con NumPy 2 (`np.bool8`): no se modifica esa instalación; verificar Plotly en el entorno elegido al preparar la clase interactiva.
- [x] Reestructurado `02-tratamiento-datos/02-ejemplos/09_matplotlib_parte2.ipynb` para que cada bloque siga el patrón de 08: qué es y para qué se usa, parámetros principales y ejemplo, aplicado a personalización, anotaciones, leyendas, cuadrículas, exportación y estilos.
- [x] Reestructurado `02-tratamiento-datos/02-ejemplos/10_matplotlib_avanzado.ipynb` con el mismo patrón en sus cinco bloques: dataset sintético, histograma, boxplot, dispersión con ajuste y anotaciones/guardado.
- [x] Reestructurados `11_seaborn_spotify.ipynb` (7 bloques) y `12_eda_guiado.ipynb` (5 bloques EDA/visualización pertinente) con explicaciones de propósito, parámetros y ejemplos; se mantienen intactos código, salidas, carga, preparación, modelos, evaluación y ejercicios.
- [x] Revisados los notebooks de pandas: adaptados `01_pandas_fundamentos.ipynb` (6 bloques), `02_eda_pandas.ipynb` (10 tareas) y `03_pandas_eda_visualizacion.ipynb` (5 secciones). `04_pandas_avanzado_demo.ipynb`, `05_pandas_avanzado_extendido.ipynb` y `06_pandas_avanzado_con_graficos.ipynb` ya contienen explicaciones, propósitos y firmas/parámetros suficientes, por lo que no se modifican.
- [x] Ejecutado `graphify update .` tras añadir las soluciones: actualización AST, 4007 nodos/5285 aristas; sin regeneración semántica de documentos. El comando conserva copia de seguridad fechada del grafo.
- [x] **Publicación alumnado autorizada y realizada:** `origin/main` en `b3071990`, con los dos cierres de gráficas, `entrega-graficas.md`, README de UD2, corrección de estilo en fundamentos Matplotlib, manuales/taller de entornos vigentes, `entrega-entornos.md`, guía de proyecto UD2, guía de novedades pandas 3 y enlaces relacionados. Los notebooks 08/09 ya estaban en el repositorio público. Publicación selectiva sobre el historial público; sin guiones, soluciones, hoja de ruta ni grafo docente. `mkdocs build --strict` y comprobación de rutas publicadas superados.
- [ ] Preparar/confirmar en Moodle los recursos 08/09 y activar el cierre estático al terminar el bloque. El cierre interactivo está disponible en el repositorio, pero se reserva para otra clase y no se activa como tarea hoy. No se regenera el paquete PDF aplazado.
- **Siguiente paso recomendado:** impartir el guion de la décima clase, anotar el último encabezado realmente trabajado y terminar 08/09 antes de activar el cierre estático. Mantener la elección del entorno/feature Matplotlib como decisión aparte.
- **Cierre docente:** preparación y grafo consolidados en `45a4c7c7` y subidos a `teacher/main`; publicación posterior del alumnado en `b3071990`. Solo queda confirmar/activar Moodle y registrar el avance real de la clase. La revisión Arrow del notebook de fundamentos pandas permanece pendiente y no se incluye en esta publicación.
- La clase de entornos está impartida; eso no confirma que todos los equipos hayan completado los cuatro gestores ni que se haya publicado su nuevo paquete Moodle. Esas comprobaciones se conservan aparte.

## Equipo del profesorado: instalación de uv — 2026-10-27

- [x] **uv (0.13.6) está instalado vía pipx, no con el instalador oficial (curl/astral.sh).** Ruta: `~/.local/bin/uv` es un symlink a `~/.local/pipx/venvs/uv/bin/uv`. El paquete vive en un venv aislado de pipx y usa Python 3.12.3, sin depender de librerías de conda base.
- [x] **Reparada la instalación el 2026-10-27:** el venv anterior había perdido `pip` y `pipx upgrade uv` fallaba; `pipx reinstall uv` lo recreó correctamente. `pipx upgrade uv` queda verificado.
- [x] Decisión: **se mantiene vía pipx**, independiente de conda/Pixi. Si algún día se quisiera migrar a la instalación oficial: `pipx uninstall uv` y después `curl -LsSf https://astral.sh/uv/install.sh | sh`.
- Siguiente paso: ninguno. Anotación únicamente para recordar cómo se instaló (el equipo del alumnado usará la vía oficial del taller `00-entornos-hazlo-tu.md`).

## Dataset local de ejercicios seleccionados de pandas — 2026-10-28

- [x] Añadido y versionado `02-tratamiento-datos/03-practicas/ejercicios_seleccionados/datasets/Alcohol_Consumption/drinks.csv`, que faltaba pese a usarse en `03_Grouping.ipynb`.
- [x] Actualizados `03_Grouping.ipynb` y `generar_todos.py` para indicar la ruta local, sin depender de GitHub durante la práctica.
- [x] Verificado el CSV: 193 registros de países más la cabecera, seis columnas y lectura con pandas.

## FAQ de pandas para el alumnado — 2026-11-17

- [x] Creado y ampliado `02-tratamiento-datos/03-practicas/ejercicios_seleccionados/00-FAQ-Repaso-pandas.ipynb`: 35 consultas representativas de los 10 cuadernos, con pregunta → razonamiento → pasos ejecutables → uso real → parámetros → trampa. Incluye las dudas centrales de slicing/indexado, alineación de índices, asignación encadenada y casos prácticos de cada grupo de operaciones.
- [x] Repaso global contra los ejercicios de los 10 notebooks: cobertura y consultas representativas revisadas; se añadieron `sum`/`nunique`, `assign`, GroupBy (`agg`/`transform`/`size`/`count`), `map`/`apply`, `concat`/`merge`, estadística, visualización/correlación numérica y series temporales. Se anotan distinciones y trampas relevantes dentro de cada sección.
- [x] APIs comprobadas para 2.x/3.x: sin `inplace`, `applymap`, `DataFrame.append` ni `fillna(method=...)`; `append` se sustituye por `concat`, `applymap` por `DataFrame.map`, las mutaciones usan `.loc` en un único paso y los métodos que devuelven copia se reasignan. En series temporales se usa `resample("MS")`; se explica el alias `ME` y se evita el antiguo `M`.
- [x] Validación de 108 celdas de código: ejecutadas sin errores ni warnings con pandas 2.3.3 (entorno Pixi `ud2`) y pandas 3.1.1 (venv Python 3.12), con warnings tratados como error. El notebook quedó ejecutado y guardado con salidas de pandas 2.3.3. La auditoría de APIs detectó y documentó el cambio `M`→`ME` y `BM`→`BME`; se usa `MS` en el ejemplo ejecutable para evitar un warning interno NumPy/pandas del entorno 2.x.
- [x] Enlazado desde `02-tratamiento-datos/README.md` y desde el cuaderno a `01-teoria/20-pandas-3-novedades.md`. Añadida al principio una nota para clase sobre `applymap` en el ejercicio 04 y el título “Append” del 05; se aclaran las alternativas vigentes sin modificar los notebooks ya entregados.
- [x] **Trabajado en clase (17/11):** el profesor confirma que se llegó casi al final del FAQ, sin precisar el último apartado. El tramo restante queda para trabajo autónomo del alumnado; no se da por completado por todos.
- [ ] **Pendiente separado del FAQ:** `04_Apply.ipynb` aún tiene una pista que propone `applymap` (deprecado desde pandas 2.1) y un ejercicio titulado “Apply inplace”; `05_Merge.ipynb` conserva el título “Append”, aunque su pista ya usa `pd.concat`. El FAQ muestra las alternativas vigentes; revisar esos materiales fuente antes de recomendarlos sin contexto para pandas 3.
- [x] **Cambio de planificación aplicado (17/11):** se trabajó el FAQ en lugar del primer clasificador. Se llegó casi al final; el resto se deja como trabajo autónomo. **No se llegó al repaso de Pixi/Conda.** El guion del primer clasificador queda aplazado, no cancelado.
- [x] **Avance recogido al retomar en casa:** registrado el punto aproximado del FAQ y que no se repasaron los entornos. No se inventan apartados concretos ni dudas no comunicadas.
- [x] **Siguiente sesión reprogramada:** actualizado el último guion `03-machine-learning/99-profesor/03-GUION_SIGUIENTE_CLASE_PRIMER_CLASIFICADOR_2H.md`: 0–7 cierre breve de FAQ (resto autónomo), 7–30 repaso práctico Pixi/Conda con entornos existentes, 30–120 primer clasificador con demo antifuga, descanso y cierre. Tipos de bloque y rutas visibles; no se crean dos entornos por estudiante ni se repite el taller completo.
- [ ] **Después de la próxima clase:** registrar avance real del 01 y del trabajo autónomo del FAQ, así como incidencias de entornos. Aún no consta ejecución de la práctica ML por el alumnado.
- [x] **Handoff consolidado en casa (17/11):** FAQ incluido en el commit docente `bc142669` y publicado selectivamente al alumnado en `d66ec816`. Conservar la sincronización del árbol completo con Unison y no repetir commits en otro equipo.

## Documento de pandas 3 para el alumnado — 2026-10-27

- [x] Creado `02-tratamiento-datos/01-teoria/20-pandas-3-novedades.md` (material público) explicando pandas 3.0/3.1: dtype `str` por defecto, Copy-on-Write y deprecado de `inplace=True`, con ejemplos adaptados al material del módulo, receta de migración en 4 pasos y enlaces a las guías oficiales de pandas (Migration Guides, string migration, PDEP-7/8/14).
- [x] Añadida la entrada `20` al índice de `02-tratamiento-datos/01-teoria/README.md`.
- [ ] **No migrar el material todavía:** el módulo sigue con pandas 2.3.x. Queda pendiente decidir cuándo (y en qué entornos) se sube a pandas 3 y aplicar la receta del documento a los notebooks con `inplace=`/filtros mutables (`01_pandas_fundamentos`, prácticas 04_Apply, notebooks EDA de UD3, chuletas).

## Decisión docente: AutoML en UD3 — añadir AutoGluon y scikit-learn+Optuna — 2026-10-27

- [x] Se **añadirán** **AutoGluon** y **scikit-learn+Optuna** como alternativas de AutoML/prueba-y-mejora de modelos en UD3. **No se elimina nada de lo existente**: PyCaret (entorno aislado `ud3-pycaret`, Python 3.11) y FLAML (`ud3-flaml`) se conservan.
- [x] PyCaret era el cuello de botella por quedar atrasado en versiones de Python (3.11, NumPy <1.27). Motivo de las nuevas opciones: tener herramientas al día con Python 3.12+ sin depender de un solo camino.
- [x] Reparto previsto: **en clase** se verá una parte (a concretar cuando se prepare el bloque; los candidatos más alineados con el flujo manual de scikit-learn se enseñan en clase; el resto queda como **autoaprendizaje optativo**). La comparación automático vs manual (pipelines de scikit-learn) sigue siendo el eje docente.
- [ ] Añadir al `pixi.toml` un entorno con AutoGluon (soporta Python 3.10–3.13) y la dependencia Optuna para el flujo manual, cuando se prepare el bloque de AutoML de UD3. Revisar tamaños/dependencias antes de componer el entorno.
- [x] **Comprobación del 29/11:** existe el entorno Pixi aislado `ud3-pycaret` en este equipo: Python 3.11.15, PyCaret 3.3.2, NumPy 1.26.4, pandas 2.1.4 y scikit-learn 1.4.2. Probados `setup` y `compare_models` (regresión lineal y Ridge, tres pliegues, MAE) sin red con `load_diabetes`; no se probó todavía la descarga `diamond` del cuaderno 03 ni el equipo de aula. No hay que definir otro entorno ni instalar PyCaret en `ud3`. AutoGluon y scikit-learn+Optuna siguen pendientes de preparar como alternativas, no como sustitución aprobada. FLAML conserva el carácter experimental.
- [x] **Sesión posterior, sin fecha:** guion docente `03-machine-learning/99-profesor/12-GUION_COMPARAR_APIS_AUTOML.md`. Compara el flujo de PyCaret, FLAML, scikit-learn + Optuna y AutoGluon con el mismo `load_diabetes` del respaldo de PyCaret, particiones comunes y MAE. Distingue API y coste de uso de un benchmark; sin cambiar P2 ni el plan semanal.
- [x] **Ejemplo común escrito:** `03-machine-learning/02-ejemplos/automl-comparativa/automl_comun.py` y `README.md`. Referencia trivial y cuatro ramas por separado; `load_diabetes` sin escalado global, validación para elegir y test reservado hasta `--test-final`. README con comandos y matriz de decisión. Publicado en GitHub del alumnado sin cambios de dependencias ni de Moodle.
- [x] **Validación parcial de la comparativa:** comprobada la revisión final sin red de la referencia (`ud3`), PyCaret (`ud3-pycaret`) y FLAML (`ud3-flaml`, búsqueda de 4 s). Las tres ramas produjeron MAE de validación y de test con `--test-final` (264/89/89 filas); no se interpretan las cifras como ranking.
- [ ] **Pendiente para impartir:** disponer de entornos adecuados y ensayar Optuna y AutoGluon. No están instalados en los entornos comprobados.

## Convención: entregables con «entrega.md» — 2026-10-27

- [x] **Convención establecida:** toda tarea/actividad del curso que requiera una entrega llevará un documento de entrega **«al estilo de años anteriores»**, que defina **con pelos y señales** lo que se entrega: lista de control y, si procede, plantilla a rellenar. Objetivo: evitar que cada alumno entregue cosas distintas.
- [x] **Primera aplicación — taller de entornos:** creado `02-tratamiento-datos/03-practicas/entrega-entornos.md` (lista de control + plantilla del registro + reglas rápidas) y enlazado desde `00-entornos-hazlo-tu.md`. Estamos **tarde** para esta tarea (pendiente publicar en Moodle), pero el documento queda listo.
- [ ] **Pendiente:** garantizar que **todas** las tareas con entregable tengan su `entrega.md` antes de proponerse al alumnado. Al preparar cada tarea: revisar si ya hay un documento de entrega/criterios y, si no, crear el `entrega.md` (lista o plantilla). Aplicar al resto de tareas del curso.

## Equipo del profesorado: Pixi instalado y uv al día — 2026-10-27

- [x] **Pixi instalado en este equipo** con el instalador oficial (`~/.pixi/bin/pixi`, versión **0.83.0**, `PATH` añadido a `~/.zshrc`). Se instala global a nivel de usuario, no dentro de un entorno conda. Antes de este paso, pixi no estaba presente en esta máquina (las pruebas/doc originales del taller se hicieron en el equipo del instituto).
- [x] **uv actualizado a 0.13.6** vía pipx. La salida intermedia "No module named pip" de `pipx upgrade uv` es ruido de un paso interno; el upgrade completa correctamente (verificado con `pixi`/`uv --version`).
- Siguiente paso: ninguno. Anotación de estado del equipo por si se retoma el taller en esta máquina.

## Decisión docente: R/Titanic como ampliación voluntaria — 2026-10-27

- [x] El profesor deja `02-tratamiento-datos/03-practicas/r_exercises_titanic_with_tests/` fuera del itinerario ordinario por ahora. Se conserva como material guiado de autoaprendizaje para quien quiera aprender más R: código prácticamente resuelto para ejecutar, comprender y modificar, sin entrega obligatoria ni evaluación; actualizado su README.
- [x] `07_entrega_itinerario_R.md` es una propuesta disponible, no una tarea activada. Esta decisión no amplía el bloque breve de R base ni altera el eje pandas de UD2.
- Siguiente paso: ofrecerlo como ampliación voluntaria cuando el profesor lo publique; no incorporarlo a las tareas obligatorias del grupo.

## Cierre de preparación de clase — 2026-10-27

- [x] El profesor da por resuelta la preparación de la próxima clase. Taller de entornos vigente en `02-tratamiento-datos/03-practicas/00-entornos-hazlo-tu.md`; R/Titanic queda como autoaprendizaje voluntario.
- [x] Revisados los cambios pendientes para consolidar esta decisión en la rama `teacher` y sincronizar el repositorio docente. Se mantienen separados los historiales docente y público.
- Se conserva aplazada la reorganización de PDF y material Moodle dentro de cada unidad. La generación del PDF actualizado y la publicación pública/Moodle no se dan por realizadas sin comprobación o confirmación específica.
- Taller ya impartido según confirmación del 2026-10-28. Falta concretar, si procede, los bloques completados por cada equipo; la continuación docente pasa a Matplotlib. La reorganización sigue aplazada.

## Pendiente acordado: todo el material dentro de su unidad — 2026-10-26

- [x] Decisión del profesor: todo el material de una unidad debe localizarse dentro de su carpeta, incluidos fuentes, PDF y archivos destinados a Moodle. La carpeta externa `Moodle/` dispersa el material y dificulta identificar la versión vigente. Buscar coherencia con la organización de los otros módulos.
- [ ] Proponer y acordar una estructura interna sencilla para las versiones publicables de cada unidad; concretar la ubicación de los PDF y cómo mantenerlos sincronizados con su fuente, sin copias divergentes ni necesidad de salir de la unidad.
- [ ] Tras aprobar esa estructura, trasladar el contenido útil de `Moodle/01-UD1/` y `Moodle/02-UD2/` a sus unidades, comprobar versiones y actualizar referencias. Conservar los materiales existentes hasta revisarlos.
- [ ] Revisar en particular `Moodle/02-UD2/03-practicas/00_Entornos_Python_Hazlo_Tu.pdf`: es anterior al taller práctico vigente y necesita regeneración desde `02-tratamiento-datos/03-practicas/00-entornos-hazlo-tu.md`. No dar por publicada la nueva versión en Moodle sin confirmación.
- **Aplazado por indicación del profesor:** ahora solo se registra el pendiente; la reorganización y la generación de PDF se abordarán en otro momento.
- Siguiente paso de este bloque: presentar una propuesta breve de organización dentro de las unidades antes de mover o eliminar archivos.

## Decisión docente: entornos como taller práctico — 2026-10-26

- [x] Sustituido el enfoque anterior por trabajo del alumnado **una herramienta cada vez: instalar/comprobar → configurar → ejecutar ejemplo → probar → modificar y volver a probar**. Se empieza trabajando; las ventajas, inconvenientes y criterios de elección se comparan después de probar.
- [x] Rehechos `02-tratamiento-datos/03-practicas/00-entornos-hazlo-tu.md` y el guion `02-tratamiento-datos/99-profesor/00-GUION_SESION_NOVENA_CLASE_ENTORNOS_PYTHON.md`: **venv + pip → uv → conda → Pixi**, instalación por sistema operativo, carpetas independientes fuera del repositorio, mismo análisis pandas con salidas esperadas y modificación por bloque. Conda deja de ser lectura/simulación; uv deja de ser solo una mención.
- [x] Mantenidos 120 min orientativos, incluidos 10 de descanso; si las instalaciones no caben, se registra el punto real y se continúa la siguiente sesión. No sustituir un bloque pendiente por una demo del profesor. Poetry/pipx/Docker quedan para consulta y uso posterior.
- [x] Entrega: registro de instalación/configuración, intérprete, comandos, salidas y cambios, con bloques completos/en curso/pendientes; valoración binaria de seguimiento, sin penalizar una incidencia como un error de examen.
- [x] Alineados mapa de entornos, manuales Pixi/conda, guía y README de UD2 y README local del paquete Moodle. Los ejemplos pequeños no dependen de ampliar el `pixi.toml` raíz ni de un entorno `ud2` todavía inexistente.
- [x] Validada la nueva versión: ejemplo común ejecutado con total 60 y modificación con total 70, resumen por grupos y `PRUEBA OK`; 46 enlaces locales comprobados; horario continuo 0–120 min verificado; `mkdocs build --strict` y `git diff --check` superados. Esta validación no instala los gestores ni sustituye el ensayo en los equipos del aula.
- [ ] Probar las instalaciones y comandos desde la red/equipos del aula (Windows/macOS/Linux según el grupo), preparar instaladores necesarios y publicar el nuevo enunciado. El paquete Moodle anterior debe regenerarse o sustituirse; no distribuirlo como si ya incluyera este taller.
- Siguiente paso: ensayar la instalación desde los equipos/red del aula, actualizar Moodle desde el nuevo enunciado y recoger qué bloques llegan a completarse realmente en clase.

## Consolidación del trabajo del instituto — 2026-10-26

- [x] Incorporado el traslado del guion de la octava clase a `02-tratamiento-datos/99-profesor/01-GUION_OCTAVA_CLASE_PIA_PANDAS.md`; no se ha eliminado el material.
- [x] Revisados y conservados los cambios importados en los cuatro notebooks pandas: fundamentos incluye nuevas celdas Arrow; EDA sin gráficas y EDA visual conservan las fuentes y añaden salidas; demo avanzada limpia salidas. También se conserva el índice graphify importado.
- [ ] Revisar las nuevas celdas Arrow de `01_pandas_fundamentos.ipynb` antes de usarlas: opción `mode.data_manager` obsoleta, selección de `df`/`df1`, argumento `dtype_backend` y lectura del CSV. Esta consolidación no corrige el trabajo del profesor.
- [x] Consolidado el trabajo importado en `55852a7`, con el traslado del guion reconocido como renombrado.
- Siguiente paso: revisar las celdas Arrow cuando se retome el notebook de fundamentos; la reorganización de entornos se recoge en el bloque siguiente.

## Documentación de entornos centralizada en UD2 — 2026-10-26

- [x] Trasladado `docs/entornos-python.md` a `02-tratamiento-datos/01-teoria/00a-entornos-python.md` y `docs/manual-pixi-pia.md` a `02-tratamiento-datos/01-teoria/00b-manual-pixi-pia.md`. Las rutas antiguas que aparecen en anotaciones de publicación describen el estado histórico, no las fuentes actuales.
- [x] Creado `02-tratamiento-datos/01-teoria/00c-manual-conda-pia.md`: instalación por plataforma, entornos nombrados, canales, YAML, actualización, exportación frente a lockfile, Jupyter/VS Code, pip y resolución de problemas.
- [x] Decisión docente: entornos/Pixi/conda se explican inicialmente en UD2 y se retoman según las necesidades de las unidades posteriores. Pixi sigue siendo la ruta principal; conda es alternativa. La guía específica de ML permanece en UD3 y enlaza a esta base.
- [x] Actualizados los enlaces en README del módulo, inicio web y guía de inicio, README/guía de UD2, guía de proyecto, práctica «hazlo tú», guion de la novena clase y laboratorio de UD3. Actualizado localmente `Moodle/02-UD2/README.md` con las fuentes canónicas; el paquete temporal Moodle permanece ignorado.
- [x] `mkdocs build --strict` superado. Comprobados 22 enlaces locales de los tres manuales, sus tres páginas generadas y presencia en la navegación de UD2. Sin referencias activas a las rutas antiguas en los Markdown versionados (excepto historial de la hoja de ruta e índice graphify).
- [x] Validados los JSON de los cuatro notebooks importados. Ejecutado `graphify update .` (solo AST, sin llamadas LLM): 3961 nodos y 5241 aristas; la extracción semántica de los documentos no se ha regenerado.
- [x] Publicadas las nuevas rutas y manual de conda en el repositorio del alumnado (`origin/main`, `b3071990`), con índices/enlaces actualizados; build estricto validado antes de subir.
- [ ] Actualizar/confirmar los enlaces de Moodle y regenerar el paquete PDF si se reutiliza. Los PDF de `Moodle/02-UD2/` todavía corresponden a la preparación anterior.
- Siguiente paso: decidir la dependencia Matplotlib y confirmar la preparación de Moodle. La publicación pública de las nuevas rutas ya está realizada; no repetirla como pendiente.

## Separación de guías de entornos UD2/UD3 — 2026-10-26

- [x] Separadas las rutas: creada `02-tratamiento-datos/01-teoria/10a-guia-proyecto-python-pixi.md` como guía práctica de proyecto UD2, incluyendo la ruta alternativa conda y su entorno mínimo.
- [x] La guía existente `03-machine-learning/01-teoria/10-guia-proyecto-python-pixi.md` queda identificada como guía específica de ML/UD3; navegación y guion de la novena clase actualizados.
- [ ] Decidir si se declara Matplotlib en `base` o en un entorno/feature específico de UD2 en `pixi.toml`; si se hace, regenerar `pixi.lock`.

## Preparación de Moodle — sesión de entornos UD2 — 2026-10-26

- [x] Alineado el ejercicio con UD2; **actualizado después a taller práctico con proyectos mínimos propios** (venv/pip, uv, conda y Pixi), sin depender de los entornos del repositorio ni de paquetes de ML. La versión anterior basada en preguntas ya está sustituida en la fuente.
- [x] Revisadas la actividad y la documentación de la sesión de entornos UD2 para Linux, macOS y Windows; la ruta `venv` usa activación específica por shell, `python -m pip` y comprobación multiplataforma del intérprete.
- [x] Definido el paquete temporal `Moodle/02-UD2/`: documentación de consulta, guía de proyecto y notebook opcional de ampliación. **Sus PDF/copia de la práctica son anteriores al taller nuevo**: regenerarlos desde las fuentes actuales antes de distribuirlos.
- [ ] Publicar en Moodle el **taller actualizado** y configurar «Entornos Python — hazlo tú» como tarea binaria de registro (hecho/no hecho), permitiendo completar los bloques después de clase. Añadir documentación como consulta y comparación posterior.

## Compatibilidad de estilos Matplotlib — 2026-10-26

- [x] Sustituido el estilo obsoleto `seaborn` por `seaborn-v0_8` en la teoría y el notebook de fundamentos de Matplotlib.

## Revisión de guía de ejemplos pandas — 2026-10-26

- [x] Revisada `02-tratamiento-datos/01-teoria/02-pandas-ejemplos-guia.md`: añadidas explicaciones breves para los bloques de operaciones y advertencias sobre archivos externos, formatos variables y dependencias opcionales.
- [x] Corregido el primer `assign` para conservar `ingresos` en `df` y corregido el cálculo de `crecimiento` para ordenar cronológicamente antes de aplicar `diff()`.

## Ajuste de orden EDA — 2026-10-26

- [x] Corregido el EDA comparativo sin gráficas: Generator reproducible, selección sin repetición de ausentes/extremos, copia original, winsorización bilateral, etiquetas de edad y `observed` explícito, explicación de NumPy y tipos anulables/Arrow sin opciones inexistentes. Salidas antiguas eliminadas.
- [x] Numeración intercambiada: `02_eda_pandas.ipynb` antes de `03_pandas_eda_visualizacion.ipynb`; referencias locales actualizadas. Secuencia: fundamentos → EDA sin gráficas → introducción Matplotlib → EDA visual.
- [x] Moodle: tarea «Hazlo tú — pandas» 454552 publicada con cuaderno, sin nota numérica, entrega el 26-10 a las 18:30 y reentrega. Notebook principal ya disponible. Comparativa visible, fecha 23-10, sin bloqueo de entregas.
- [x] Moodle: ambas copias corregidas y renumeradas publicadas en la carpeta Notebooks (431047); retiradas las versiones anteriores y el ZIP temporal.
- [x] EDA ejecutado completo con pandas 2.3.3 / NumPy 2.2.6, sin FutureWarning: 15 ausentes iniciales, cero tras imputar y todas las edades clasificadas. PyArrow ausente: rama opcional comprobada sin error.
- [x] Cambios públicos consolidados en commit docente `c441d2a`; copia pública limpia preparada en `74a2413d` (worktree `/tmp/pia-public-eda`). Índice graphify actualizado sin llamadas LLM.
- [x] Publicado `74a2413d` en `origin/main` con autorización explícita del profesor; push confirmado (26-10-2026). Solo notebooks y referencias del alumnado.
- Siguiente paso: seguir fundamentos → EDA sin gráficas → Matplotlib → EDA visual. Comprobar el bloque Arrow cuando se disponga de la dependencia.

## Plan inmediato acordado (2026-10-25)

- [x] **Cierre y sincronización:** guion de pandas con R reducido a 10 min, checklist Moodle y sesión de entornos UD2 consolidados en `2f507ebb` y subidos a `teacher/main`. Material público publicado en `origin/main` (`fa74575e`): `docs/entornos-python.md` y `02-tratamiento-datos/03-practicas/00-entornos-hazlo-tu.md`. Los cuadernos «hazlo tú» de pandas y R ya estaban publicados (`79bba3ce`). `mkdocs build --strict` superado. Los guiones y la hoja de ruta permanecen en el repositorio docente.
- [x] **Revisión previa a publicación:** corregida la consulta de versión de Rich con `importlib.metadata`, mantenida la exclusión de dependencias de desarrollo al arrancar el ejemplo Docker y aclarado que manifiestos y lockfiles pueden usarse tanto para experimentar como para desplegar.
- [x] **Clase de pandas / guion de la octava clase:** ya trabajada según confirmación del profesor (2026-10-28); están vistos además EDA, EDA visual y fundamentos de Matplotlib. Las comprobaciones Moodle no se dan por hechas salvo confirmación específica.
- [x] **Taller de entornos / novena clase:** ya impartido según confirmación del profesor (2026-10-28). Conservar el registro individual para concretar qué herramientas completó cada equipo; no repetir la sesión entera como siguiente clase.
- [x] Decidido: el bloque final de R del lunes queda en **10 min** (recordatorio + tabla de correspondencias + filtro/`groupby` en vivo + recordatorio de entrega de la comparativa). **R no es herramienta principal:** se ve para comparar y, más adelante, para gráficas. Los 11 min liberados pasan a ausentes (128–148) y mini-práctica (158–180).

## Resultado real de la sexta clase y preparación de la siguiente (2 h) — 2026-10-21

### Cierre y publicación — 2026-10-21

- [x] Creado el guion de 2 h `01-fundamentos-python/99-profesor/07-GUION_SEPTIMA_CLASE_PIA_R_COMPARATIVA_PANDAS.md`; material consolidado en `359f1924` y subido a `teacher/main`.
- [x] Publicada la guía de instalación R/VS Code y sus enlaces en `origin/main` (`1bfdfd91`). Build estricto de MkDocs superado.
- [x] **Incidencia de publicación resuelta (rama):** se ejecutó por error `git push origin teacher`, subiendo material docente a la rama `teacher` del repositorio público (`359f1924`). Se ha **borrado la referencia `origin/teacher`** (`git push origin --delete teacher`); `origin` queda solo con `main`. El commit `359f1924` sigue recuperable por hash en el almacén de GitHub (no purgado), decisión de purgado de historial quedaría aparte y requiere coordinación. La rama local `teacher` y `teacher/main` (docente) no se han tocado e intactas.

**Siguiente paso de mantenimiento:** revisar si procede una purga mayor del historial de la rama `origin/teacher` borrada (el commit `359f1924` sigue recuperable por hash). El trabajo docente para la próxima clase está preparado; Moodle conserva los pendientes indicados abajo.

### Sesión 6 (20-10) — lo realmente impartido

- [x] **EDA con NumPy visto en su totalidad** usando el recorrido del guion (estructura, ausentes, filtros, IQR y conclusión), sobre el dataset de empleados.
- [x] **Creado un nuevo notebook para que el EDA lo hagan los alumnos:** `01-fundamentos-python/03-practicas/16-eda_numpy_edificios.ipynb`, con dataset sintético de edificios y ejercicios sin soluciones (indexado, máscaras, faltantes, IQR, `np.where`, grupos, escalado, correlaciones, resumen y exportación `.npz`). Está enlazado en el README de prácticas. **Pendiente: decidir su publicación/distribución en Moodle.**
- [~] **R no llegó a verse con las herramientas previstas.** Los alumnos intentaron instalar **RStudio**, pero la página de descarga devolvía un XML en lugar de comenzar la descarga. Como alternativa se pasó a **instalar R directamente desde CRAN** y a **instalar los plugins de VS Code para R**. La introducción a R en sí (sintaxis, `data.frame`, resumen) quedó para esta próxima sesión.
- [x] Pandas: la parte tratada previamente (Series, DataFrame, inicio de indexación) aún no se ha ampliado; sigue pendiente el repaso y la continuación planificada.

### Decisión: R local (RStudio o VS Code) si está listo; si no, Google Colab

- [x] **Estado del alumnado heterogéneo:** algunos ya tienen R instalado y también RStudio; otros eligieron VS Code y siguen con **plugins, kernels y dependencias de R no satisfechas**.
- [x] **Decisión para el lunes:** si el grupo tiene el entorno local resuelto, **tiramos por local** (RStudio para unos, VS Code+IRkernel para otros). Si una parte relevante sigue sin dependencias de R, **no se dedica la clase a instalar**: se usa **Google Colab con kernel R** (`https://colab.research.google.com/notebook#create=true&language=r`) desde el navegador, subiendo el notebook `06_introduccion_R_fundamentos.ipynb`.
- [x] Añadida la vía Colab al guion `99-profesor/07-GUION_SEPTIMA_CLASE_PIA_R_COMPARATIVA_PANDAS.md` (plan local vs. Colab, comprobación con `R.version.string`, pérdida de paquetes/archivos al reiniciar el entorno) y como material respaldo antes de clase.

### Decisión metodológica: notebook en directo con predicción antes de ejecutar (2026-10-21)

- [x] **Problema detectado:** el alumnado se desconecta durante la teoría y los ejemplos; la secuencia actual (explicar teoría → ejemplos → tareas) favorece la atención pasiva.
- [x] **Opción elegida (4): notebook en directo compartido y predicción antes de ejecutar.** Cada alumno ejecuta las celdas a la vez en su equipo; antes de cada celda se formula un «chequeo de predicción» («¿qué salida esperas aquí?») y se ejecuta después, para comparar lo esperado con lo real. La teoría se convierte en una secuencia de pequeños pasos ejecutables.
- [x] **Opción 3 en la recámara:** celdas de código vacías que el alumnado rellena durante la explicación (ya usada en `16-eda_numpy_edificios.ipynb`). Disponible como refuerzo si la opción 4 se agota.
- [x] **Opción 5 descartada por ahora:** reorganizar cada unidad por mini-proyectos. No da tiempo a modificar todo el material preparado en los últimos meses; se valoraría otro curso u otra unidad.
- [x] Aplicar la opción 4 a los guiones de clase (empezando por el de la séptima) anotando los chequeos de predicción en los bloques R, comparativa y pandas.

**Siguiente paso:** ajustar `99-profesor/07-GUION_SEPTIMA_CLASE_PIA_R_COMPARATIVA_PANDAS.md` con los chequeos de predicción; extender el patrón a los próximos guiones sin rehacer el material ya preparado.

## Decisión previa: instalar R y usar notebooks R en VS Code, sin RStudio

- [x] Documentada la ruta de arranque (instalar R desde CRAN, conectar kernel R en VS Code mediante Jupyter/IRkernel) en `01-fundamentos-python/05-recursos/guia-instalacion-r-vscode.md`. Incluye pasos, comprobación, uso de notebooks con kernel R y problemas frecuentes (página de RStudio con XML, `R` sin `PATH`, kernel no visible, `IRkernel::installspec` sin jupyter).
- [x] Enlazada la guía desde `01-fundamentos-python/01-teoria/09-guia-r-complementario.md`, desde la tabla de teoría (`README.md`, fila 15) y desde el README de la unidad.
- [x] **Comprobado el kernel R en VS Code:** el notebook `06_introduccion_R_fundamentos.ipynb` se ejecutó con el kernel `R (r-env)` (`ir-r-env`, versión R 4.3.3) y celdas con `languageId: r`; las de la introducción (variables, operadores, control, funciones, estructuras) quedan con salidas. **Quedan por ejecutar** solo las dos celdas del bloque ampliado: `r-ausentes-codigo` y `r-vectorizadas-codigo`. Añadida la progresión guiada (12 celdas Markdown) y comprobada la versión R Markdown `.Rmd`.
- [ ] **Antes de la próxima clase:** el alumnado debe instalar R y registrar el kernel (la guía va al comienzo de la clase para hacerlo). Quien siga sin resuelto usa Colab.
- [x] Creada la versión `01-fundamentos-python/02-ejemplos/06_introduccion_R_fundamentos.Rmd`, compatible con RStudio/`knitr`, con el contenido ampliado de R base. Se conserva y sigue enlazado el notebook `.ipynb` para VS Code. La guía de instalación explica ahora ambas rutas; el renderizado HTML completo con RStudio/`rmarkdown` queda pendiente porque `rmarkdown` no está instalado en este entorno.

### Próxima clase (2 h) — plan

El tiempo de la sesión previa queda muy repartido: lo que no se llegó a hacer (R, comparativa, repaso inicial de pandas) pasa a esta sesión de **2 horas**, más corta que la de 3 horas planeada.

1. **Arranque (instalar R + VS Code):** seguir `05-recursos/guia-instalacion-r-vscode.md` para instalar R, los plugins de VS Code (R y Jupyter) y registrar IRkernel. Un primer notebook R con kernel seleccionado. Todo el ritmo de esta sesión está en `99-profesor/07-GUION_SEPTIMA_CLASE_PIA_R_COMPARATIVA_PANDAS.md`.
2. **Introducción breve a R** con `01-teoria/09-guia-r-complementario.md` y `02-ejemplos/06_introduccion_R_fundamentos.ipynb`: vectores, `data.frame`, resumen (sin bucles/funciones completas ni paquetes nuevos).
3. **Comparativa de lenguajes y formatos** (entregable): `04-evaluacion/comparativa-lenguajes-formatos-ia.md` (subir/habilitar tarea en Moodle) usando el R recién visto como referencia frente a Python.
4. **Repaso de lo primero de pandas:** Series, DataFrame como conjunto de columnas/Series e inicio de indexación, antes de continuar con `loc`/`iloc`, filtros y transformaciones.

**Siguiente paso:** la comparativa **ya está encargada** al alumnado. El notebook 16 ya está publicado en el repositorio del alumnado; confirmar su distribución en Moodle. Guion corto de 2 h en `01-fundamentos-python/99-profesor/07-GUION_SEPTIMA_CLASE_PIA_R_COMPARATIVA_PANDAS.md` y guion de la octava clase (3 h, pandas + comparación R al final) en `02-tratamiento-datos/99-profesor/01-GUION_OCTAVA_CLASE_PIA_PANDAS.md`.

### Decisión: carpeta de entregas y correcciones (2026-10-21)

- [x] Las entregas del alumnado y su corrección se guardan en `01-fundamentos-python/99-profesor/00-entregas-y-correcciones/`, separadas de los instrumentos de `04-evaluacion/` (cuestionarios GIFT, rúbricas, checklist).
- [x] Se descarta renombrar `04-evaluacion/` y se descarta guardar entregas ahí: mezclaría instrumentos con trabajo interno y esa ruta se usa en preparación/publicación.
- [x] Por estar bajo `99-profesor/`, la carpeta queda fuera del repositorio público (`.gitignore`) y solo vive en `teacher`.
- [x] Estructura: subcarpeta por actividad/entrega (p. ej. `UD1-comparativa/`, `UD1-ejercicios-numpy/`) con `registro-correccion.md` cuando proceda. Documentada en un `README.md` dentro de la carpeta.

### Decisión: guion de la octava clase (3 h) y ubicación de R (2026-10-25)

- [x] Creado el guion de **180 min**, actualmente en `02-tratamiento-datos/99-profesor/01-GUION_OCTAVA_CLASE_PIA_PANDAS.md`: pandas desde cero (Series/DataFrame, selección y `.loc`/`.iloc`, transformaciones, `groupby`, ausentes e I/O) y, **al final**, comparación R ↔ pandas sobre los mismos datos y operaciones.
- [x] **Decisión: R va al final, no al principio.** Pandas es el contenido nuevo y necesita la atención fresca inicial; R se acaba de ver y un recordatorio aislado no tiene referencia con la que compararse; al final, con pandas ya trabajado, la comparación lado a lado tiene sentido y prepara la comparación de gráficas Python/R prevista para UD2.
- [x] **Ajuste 2026-10-25: R no es herramienta principal y el bloque final baja a 10 min.** Se limita a recordar la comparativa, proyectar la tabla de correspondencias y ejecutar filtro y `groupby` en R frente a pandas. El código completo queda como referencia y en `06_R_hazlo_tu.ipynb`; no se recorre el temario de R. R vuelve cuando se vean gráficas.
- [x] Si el grupo llega sin R resuelto, el bloque final se hace como **demostración proyectada o con Colab**, sin dedicar la clase a instalaciones.
- [x] **La comparativa ya está encargada al alumnado y en curso:** en la octava clase no se reabre ni se le dedica tiempo; se recogerá y corregirá después en `00-entregas-y-correcciones/`.
- [x] Se mantiene el método de **notebook en directo con chequeo de predicción** antes de ejecutar; el guion incluye chequeos en los cinco bloques de pandas y en la comparación con R.
- [x] **Teoría breve engarzada:** cada bloque de pandas sigue el patrón **teoría mínima (3–5 min) → notebook en directo (10–15 min) → «hazlo tú» (5 min)**. La teoría es un encuadre corto, no clase magistral.
- [x] **Un cuaderno «hazlo tú» por notebook, preparados de antemano:** `02-tratamiento-datos/03-practicas/01_pandas_hazlo_tu.ipynb` (5 bloques + ticket) y `01-fundamentos-python/03-practicas/06_R_hazlo_tu.ipynb` (R base + comparación). Se usan los que correspondan a los notebooks que se impartan.
- [x] **Valoración del cuaderno: binaria (hecho / no hecho).** Entregarlo en Moodle al final de clase **acredita asistencia**; que esté completo acredita **atención/seguimiento**. No se corrige acierto ni se usa como prueba; sirve para decidir si procede subir nota por participación. Soluciones docentes en `02-tratamiento-datos/99-profesor/01_pandas_hazlo_tu_SOLUCIONES.ipynb` y `01-fundamentos-python/99-profesor/03-practicas-soluciones/06_R_hazlo_tu_SOLUCIONES.ipynb`.
- [ ] **Comprobaciones docentes:** confirmar el punto real alcanzado en la séptima clase respecto a R y ajustar los casos previstos en el guion; comprobar `pyarrow` si se va a enseñar Parquet. La tarea «Hazlo tú — pandas» ya está publicada en Moodle (454552), como consta en el bloque de ajuste EDA; no queda pendiente volver a subirla.

### Decisión: sesión de entornos de Python en UD2 (2026-10-25)

- [x] Creado y después **rehecho como taller práctico** el guion de la novena clase, de **120 min orientativos**: instalar/configurar/ejecutar/probar/modificar venv+pip, uv, conda y Pixi; comparación al final. El reparto anterior con teoría inicial y demos ya no es el vigente.
- [x] Creado el documento público de entornos, actualmente `02-tratamiento-datos/01-teoria/00a-entornos-python.md`, como base de la sesión. **No duplica los manuales:** enlaza al manual de Pixi `00b-manual-pixi-pia.md`, al manual de conda `00c-manual-conda-pia.md`, a la guía de inicio y a las guías específicas de proyecto UD2 y ML/UD3.
- [x] Creado y después sustituido por el taller entregable `02-tratamiento-datos/03-practicas/00-entornos-hazlo-tu.md`: instalación y pruebas de las cuatro opciones, registro de evidencias y comparación posterior. Conserva **valoración binaria (hecho/no hecho)**, como los cuadernos «hazlo tú».
- [x] **Ubicación decidida: UD2, no UD3.** En UD1 el alumnado aún está aprendiendo las herramientas; en UD2 ya ha usado NumPy y pandas y puede ver el conflicto real (NumPy 2/pandas 2.2 del curso frente a NumPy <1.27/pandas <2.2 de PyCaret), además de herramientas distintas para tareas parecidas.
- [x] Decisión de alcance: se conserva el manual general de Pixi y se crea una guía breve específica de proyecto UD2, sin duplicarlo; la guía existente queda para ML/UD3.
- [x] Añadido el eje **experimentar / desplegar** al documento de consulta: las herramientas pueden participar en ambos según su uso. En el guion práctico vigente solo se sitúan Poetry/pipx/Docker brevemente al cerrar; el antiguo bloque expositivo de despliegue se ha retirado para dar tiempo a ejecutar.
- [x] Aclarado en el material que `poetry export` es plugin desde Poetry 2.0 y que `pip freeze` de un entorno de clase no es un lock de producción.
- [x] Actualizada la explicación de conda/mamba: conda 23.10+ usa `conda-libmamba-solver` por defecto; `mamba` y `micromamba` se mantienen como interfaces alternativas, sin exigir su instalación al alumnado.
- [x] Fecha prevista para la sesión de entornos: martes 2026-10-27, en UD2, después de la clase de pandas.
- [ ] **Antes de impartirla:** comprobar instaladores, conectividad y permisos del aula, ensayar los cuatro proyectos mínimos y publicar el taller actualizado en Moodle; registrar incidencias y continuación real tras la clase.

## RETOMAR EN EL ORDENADOR DEL INSTITUTO — antes de clase del 20-10-2026

La preparación está terminada y publicada en GitHub; **la importación/publicación en Moodle aún no está hecha**. Este es el orden de trabajo pendiente:

1. [ ] **Comprobar sincronización en el instituto.** Esperar a que Unison termine y revisar `git status --short`. Trabajar en la rama docente `teacher` y comprobar que contiene la ampliación de cuestionarios y el guion actualizado (material en `f0032c94`, cierre en `808a97ca` o posteriores). Si hay cambios locales, revisarlos antes de actualizar desde GitHub. No mezclar el historial docente en `main` del alumnado.
2. [x] **Importar en Moodle los tres bancos actualizados** (ya subidos por el profesor), desde `01-fundamentos-python/04-evaluacion/`:
   - `cuestionario-numpy.gift`: **25 preguntas**.
   - `cuestionario-eda-numpy.gift`: **20 preguntas**.
   - `cuestionario-numpy-completo.gift`: **18 preguntas**; 15 de práctica de código y 3 en **Álgebra consulta UD3**.
   - Comprobar categorías, recuentos, respuestas cortas/variantes y retroalimentación. Evitar duplicados si se reimportan bancos previos. Crear/actualizar los recursos de cuestionario, ajustar acceso y visibilidad, y probar con rol de estudiante. Mantener álgebra fuera del repaso obligatorio y activar EDA después de su ejemplo. No publicar los GIFT como archivos descargables.

   **Recursos de cuestionario creados en Moodle (uno por GIFT):**
   - [x] **Cuestionario NumPy** (desde `cuestionario-numpy.gift`, 25): conocimientos base, disponible desde el momento en que se haya visto NumPy.
   - [x] **Cuestionario EDA NumPy** (desde `cuestionario-eda-numpy.gift`, 20): activar **después** del ejemplo guiado de EDA; lo acompaña como recurso el notebook `03-practicas/16-eda_numpy_edificios.ipynb`.
   - [x] **Cuestionario NumPy completo** (desde `cuestionario-numpy-completo.gift`, 18): 15 de código en el mismo orden que `03-practicas/15-ejercicios_numpy_completo.ipynb` + 3 de álgebra en categoría consulta UD3, separadas del repaso obligatorio. Las respuestas cortas comparan texto, no ejecutan Python.
   - [x] El profesor confirma que los **tres recursos de cuestionario ya están subidos** y que en la **explicación de cada cuestionario** se ha anotado que las preguntas **versan sobre los notebooks correspondientes**.

   **Materiales de apoyo a colocar como recursos junto a cada cuestionario** (opcional, no son el cuestionario en sí): `15-ejercicios_numpy_completo.ipynb` (acompaña al completo), `16-eda_numpy_edificios.ipynb` (acompaña al EDA), `09_eda_numpy.ipynb` (referencia del EDA de empleados). **[x] El profesor confirma que los notebooks correspondientes ya están descargados/publicados en Moodle.**
3. [x] **Publicar la comparativa y habilitar su entrega para hacerla en clase** (el profesor confirma que **ya la encargó**; el alumnado la está haciendo). PDF preparado: `Moodle/01-UD1/03-practicas/comparativa-lenguajes-formatos-ia.pdf`. Fuente entregable, sin observación docente: `01-fundamentos-python/04-evaluacion/comparativa-lenguajes-formatos-ia.md`. Mostrar plazo, formatos admitidos y lugar de entrega. **`Moodle/` está ignorada por Git: comprobar que el PDF haya llegado con Unison; si falta, recuperarlo/regenerarlo desde la fuente, no asumir que vendrá de un pull.**
4. [ ] **Preparar el inicio de R y abrir el guion docente:** `01-fundamentos-python/99-profesor/06-GUION_SEXTA_CLASE_PIA_EDA_NUMPY_PANDAS.md`. Comprobar R en el equipo del profesor; si falta en los equipos del alumnado, usar demostración sin instalar durante la clase. Plan: R breve → comparativa entregable → EDA NumPy → pandas. Confirmar acceso a los notebooks EDA y pandas.
5. [ ] **Después de clase:** marcar aquí lo importado/publicado realmente, registrar entrega de la comparativa y punto alcanzado en pandas, y actualizar `NOTAS_PROXIMA_SESION.md`. No marcar Moodle como completado solo por tener archivos locales o por estar en GitHub.

**Recordatorio posterior:** cuando se impartan gráficas en Python (UD2), hacer ejemplos equivalentes en R y comparar código y resultados sobre los mismos datos. No corresponde a la introducción breve de mañana.

## Preparación para mañana: cuestionarios, R y actividad entregable — 2026-10-19

- [x] Ampliado `01-fundamentos-python/04-evaluacion/cuestionario-numpy.gift`: de 10 a **25 preguntas**. Añadidas interpretación de tipos/memoria, cortes 2D, ejes, `keepdims`/`newaxis`, máscaras compuestas, selección, límites, vistas/copias, índices de ordenación, concatenación/apilado, ufuncs, redondeo e I/O básico.
- [x] Ampliado `cuestionario-eda-numpy.gift`: de 10 a **20 preguntas**. Añadidas media/mediana, escalado/estandarización, histograma, frecuencias, correlación/covarianza, distribuciones, muestreo y correspondencia fila-etiqueta. Actualizada la semilla al `Generator` moderno y aclarado el feedback de `np.where(x)`.
- [x] Mantenidas las **18 preguntas** del banco de código, con variantes habituales de respuesta para reducir rechazos por espacios o sintaxis equivalente. Separadas mediante categorías GIFT las preguntas 13–15 de álgebra para consulta/UD3; las otras 15 pertenecen al núcleo actual. No se garantiza aceptación de toda expresión Python equivalente: Moodle compara texto.
- [x] Total de los tres bancos: **63 preguntas**, incluidas **25 nuevas**. Verificados identificadores únicos, delimitadores, alternativas, feedback y categorías; contrastados numéricamente los resultados/propiedades de las 25 nuevas. Falta validar la importación en Moodle.
- [x] Preparado para alumnado el enunciado canónico `04-evaluacion/comparativa-lenguajes-formatos-ia.md`, conservando su ruta: retirado el apartado «Observación docente» y añadidos caso concreto, instrucciones/plantilla de entrega, fuentes/declaración de IA y ejemplo XML/HTML para RA1.f. La observación docente pasa al guion privado. Actualizado el README de evaluación.
- [x] Generado el PDF entregable `Moodle/01-UD1/03-practicas/comparativa-lenguajes-formatos-ia.pdf` (paquete local ignorado), comprobado texto y ajuste de tablas a la página.
- [x] Ajustado el guion `99-profesor/06-GUION_SEXTA_CLASE_PIA_EDA_NUMPY_PANDAS.md`: R base 5–20 min, comparativa en clase 20–55, EDA NumPy 55–85 y pandas después, con pausa y mini-práctica. Ausentes/agrupaciones pasan a ampliación para que las tres horas sean viables. Ejecutados ocho bloques Python y un ejemplo R; comprobadas las rutas.
- [ ] **Mañana, 20-10, antes de clase: subir/importar los tres cuestionarios NumPy actualizados a Moodle**, comprobar categorías/recuentos/feedback y publicar los recursos que procedan. No subir el GIFT fuente como archivo visible. Excluir álgebra de UD3 del repaso obligatorio y activar EDA tras el ejemplo.
- [ ] **Mañana, 20-10: subir el PDF de la comparativa y habilitar su tarea de entrega** para realizarla en clase después de la introducción a R; comprobar plazo y acceso del alumnado.
- [x] Registrada también la decisión de comparar gráficas Python/R al impartir visualización en UD2. Ese trabajo queda pendiente para ese bloque, no para mañana.

- [x] Consolidado el material completo en `teacher/main` (`f0032c94`). Publicados solo el enunciado del alumnado y el README de evaluación en `origin/main` (`0e13064a`); bancos GIFT y guion permanecen privados. MkDocs `--strict`, comprobación de navegación pública y `git diff --check` superados.

**Siguiente paso:** mañana, importar/probar los bancos y publicar la comparativa/tarea en Moodle antes de clase. La preparación y publicación en GitHub ya están completadas; Moodle sigue pendiente.

## Decisión docente — visualización comparada Python/R (2026-10-19)

- [x] Acordado con el profesor que, cuando se trabajen las gráficas en Python, también se harán ejemplos equivalentes en R y se compararán código y resultados con los mismos datos y preguntas de análisis.
- [ ] Al preparar el bloque de visualización de UD2, incorporar la comparación Python/R: tipos de gráfico, sintaxis, etiquetas, tratamiento de datos y lectura del resultado. Elegir las herramientas concretas de R al preparar ese bloque; no se presupone hoy un paquete nuevo.
- [x] La introducción breve de R de mañana se limita a vectores, operaciones, `data.frame` y un resumen. La comparación gráfica queda para el bloque de visualización, no para la sesión del 20 de octubre.

**Siguiente paso:** recuperar esta decisión al preparar las clases de gráficas de UD2.

## Revisión de cobertura de cuestionarios NumPy — 2026-10-19 (diagnóstico previo a la ampliación)

- [x] Contrastados los tres bancos específicos con los ejemplos NumPy 05–13 y el avance comunicado: `04-evaluacion/cuestionario-numpy.gift` (10 preguntas conceptuales), `cuestionario-eda-numpy.gift` (10 preguntas) y `cuestionario-numpy-completo.gift` (18 respuestas cortas). Total: **38 preguntas específicas**. El cuestionario base de Python añade una pregunta general sobre el propósito de NumPy, pero no cubre los huecos avanzados.
- [x] **Diagnóstico: cobertura parcial, no completa respecto a los materiales trabajados.** El banco «completo» acompaña los 18 ejercicios, pero solo pregunta una operación por ejercicio. Una función mencionada en feedback o como distractor no se considera evaluada directamente. Ejemplo: la pregunta 17 pide solo el percentil 25, no histograma, covarianza, correlación ni valores únicos del ejercicio 17.
- [x] Bien cubiertos: concepto de `ndarray`, creación y conversión de tipos, `shape`/`reshape`, suma/media por eje 0, vectorización básica, reglas de broadcasting, máscaras simples, semilla/Generator y normal, permutación/split y detección elemental de NaN/IQR.
- [x] Huecos esenciales detectados: cortes y selección 2D más allá de una columna; ejes 0/1, `keepdims` y `newaxis`; condiciones compuestas con `&`/`|` y paréntesis; `where`/`select`/`clip`; efecto de modificar vistas frente a copias; `sort`/`argsort`/`argmax`; concatenación/apilado; resultados de `reduce`/`accumulate`/`outer`; redondeo, histogramas/`bincount`/`unique`; correlación/covarianza e interpretación; comparación media/mediana/desviación y escalado. No hace falta una pregunta por función, pero sí cubrir estas capacidades con situaciones representativas.
- [x] Cobertura parcial de bloques secundarios: aleatoriedad pregunta generador, normal y permutación, pero no `choice` con probabilidades, distinción `shuffle`/`permutation` ni interpretación de distribuciones. I/O pregunta solo `save`; faltan recuperación y diferencias básicas `.npy`/`.npz`/CSV. Las ampliaciones de distribuciones y formatos se ajustarán a lo efectivamente impartido, no a toda la biblioteca.
- [x] Separado el alcance temporal: preguntas 13–15 del banco completo (producto matricial, norma y `solve`) corresponden al material de consulta/UD3. El EDA previsto para el 20 de octubre todavía no consta como impartido: sus preguntas se activarán tras trabajarlo, sin contabilizarlo como hueco de una clase ya dada.
- [x] Comprobación estática: 10 + 10 + 18 identificadores y bloques de respuesta. Sin nuevos errores graves de respuesta detectados en esta lectura. Sigue pendiente la importación real en Moodle; las respuestas cortas literales no ejecutan Python ni admiten automáticamente todas las expresiones equivalentes.
- [x] Mejora de redacción localizada para una futura edición: en EDA 06, `np.where(x)` sí es una llamada válida que devuelve índices de elementos no nulos; no selecciona los valores mayores de 4. EDA 05 usa la semilla global antigua, válida pero menos alineada con el `Generator` moderno trabajado. No se han modificado los bancos durante esta revisión.
- [x] Ampliación encargada y realizada en este turno: 25 preguntas nuevas en los dos bancos existentes; álgebra separada por categoría y EDA asociado a su momento de clase. El diagnóstico de 38 preguntas anterior es la situación previa, sustituida por los recuentos 25+20+18 de la preparación actual.

**Siguiente paso recomendado:** importar y validar los tres bancos actualizados en Moodle, tal como figura en los pendientes de mañana. La ampliación de cobertura está completada.

## Próxima clase — EDA NumPy y pandas (preparada el 2026-10-19)

- [x] Registrado el avance real comunicado por el profesor: NumPy está prácticamente terminado. Pandas ya se había iniciado con Series, DataFrame e inicio de indexación.
- [x] Creado `01-fundamentos-python/99-profesor/06-GUION_SEXTA_CLASE_PIA_EDA_NUMPY_PANDAS.md` para el 2026-10-20. Plan actualizado: 3 horas con R breve, comparativa entregable, EDA NumPy de cierre (30 minutos) y transición usando los mismos datos a pandas. Prioridad en pandas: `loc`/`iloc`, filtros y columnas calculadas; ausentes/agrupación solo si hay margen.
- [x] Revisado el EDA existente: el guion aclara nombres y tipos en arrays homogéneos, selección aleatoria sin reemplazo, interpretación de valores fuera de escala y atípicos, y conservación de originales. Incluye un recorrido ejecutable sin la celda de conversión Jupytext del cuaderno antiguo.
- [x] Verificación inicial: siete bloques Python y seis rutas; tras añadir R se ejecutaron ocho bloques Python y un ejemplo R. Los notebooks públicos existentes se mantienen; el enunciado entregable sí se actualiza en la preparación posterior.
- [x] Actualizado `NOTAS_PROXIMA_SESION.md` para sustituir la antigua preparación NumPy/JAX por el estado real y el guion de mañana. Guion y continuidad quedan solo en el repositorio docente.

**Siguiente paso:** comprobar disponibilidad de los recursos antes de clase e impartir el EDA de cierre y pandas. Registrar después el punto real alcanzado en UD2; no volver a planificar un repaso completo de NumPy.

## Revisión tras Unison — 2026-10-19

- [x] Revisados los tres commits incorporados desde el instituto (`2952f991`, `4e89ea72`, `59cf253c`) y las modificaciones locales de los notebooks 10, 12 y 13. Se conservan las explicaciones y las salidas de clase.
- [x] Corregido `03-practicas/15-ejercicios_numpy_completo.ipynb`: saltos de línea Markdown, variable `a` explícita, instrucciones de indexado/correlación, demostración efectiva de vista y copia (99 y −1), `int64` para la suma de cuadrados y test de tiempos sin exigir aceleración mínima. Los ejercicios 13–15 quedan identificados como consulta para UD3.
- [x] Corregidos en `02-ejemplos/13_numpy_ufuncs_estadistica_avanzado.ipynb` dos encabezados que se renderizaban como código y una descripción que prometía una normalización inexistente. En el notebook 12 se usan archivos temporales aislados y se cierra el `.npz` con `with`.
- [x] Reparado `04-evaluacion/cuestionario-numpy-completo.gift`: retroalimentación general dentro de las llaves y caracteres de sintaxis escapados. El README remite al cuestionario de Moodle, sin enlazar la fuente docente.
- [x] Ejecutados con `nbclient` los ejemplos 10–13; los 18 ejercicios y sus tests pasan con soluciones inyectadas solo en memoria. Comprobada la estructura de las 18 preguntas GIFT; sigue pendiente su importación real en Moodle.
- [x] Retirada del seguimiento la caché restante de `graphify-out/cache/`, conservada en disco e ignorada; el grafo permanece en el repositorio docente.

- [x] Revisión consolidada y subida al remoto docente en `10050fbe`. Publicado en `origin/main` el subconjunto del alumnado en `9e346eef`: renumeración, teoría, ejemplos 10–14, gráficas de aleatoriedad, cuaderno integral de ejercicios e índices. GIFT, guiones, soluciones y grafo permanecen en el remoto docente.
- [x] `mkdocs build --strict` y `scripts/check_public_unit_links.py` superados en la rama pública: 12 unidades, 60 secciones y cero enlaces internos rotos. `git diff --check` sin incidencias.

**Siguiente paso:** importar y probar el cuestionario corregido en Moodle; actualizar allí los notebooks si se distribuyen mediante el paquete temporal. La preparación local o la publicación en GitHub no acredita su actualización en Moodle.

## Cuaderno integral de ejercicios y cuestionario NumPy — 2026-10-19

## Cuaderno alternativo de ejercicios NumPy — 2026-10-20

- [x] Creado y renombrado `01-fundamentos-python/03-practicas/16-eda_numpy_edificios.ipynb` para el alumnado: EDA con dataset sintético reproducible de consumo energético de edificios, con columnas y contexto distintos del cuaderno de empleados.
- [x] Incluidos ejercicios sin soluciones sobre indexado, máscaras, faltantes, IQR, `np.where`, agregaciones por grupos, escalado, correlaciones, resumen estadístico y exportación `.npz`, con comprobaciones `assert`.
- [x] Añadido el nuevo notebook al índice de `01-fundamentos-python/03-practicas/README.md`.
- [x] Validado localmente el JSON y la sintaxis de las celdas de código; queda pendiente decidir su publicación/importación en Moodle si se distribuye como material adicional.

- [x] Creado `01-fundamentos-python/03-practicas/15-ejercicios_numpy_completo.ipynb` con **18 ejercicios** que recorren fundamentos y contenidos avanzados de NumPy. Cada uno incluye enunciado Markdown, datos iniciales cuando hacen falta, celda de respuesta vacía y tests con `assert`; los ejercicios de broadcasting, vistas/copias, aleatoriedad, distancias, ufuncs e I/O incluyen pistas.
- [x] Creado `01-fundamentos-python/04-evaluacion/cuestionario-numpy-completo.gift` con **18 preguntas de código**, una por ejercicio y en el mismo orden. Cada opción incluye retroalimentación para que el cuestionario acompañe al trabajo en el notebook.
- [x] Enlazado el notebook desde prácticas y descrito el cuestionario de Moodle desde evaluación, sin enlace público al GIFT docente. Las soluciones del notebook se probaron junto con los tests: los 18 conjuntos pasan; la revisión posterior corrige presentación e instrucciones y vuelve a verificarlos.
- [x] Actualizado el grafo Graphify tras añadir los materiales: 3.793 nodos, 5.099 enlaces, 430 comunidades y 61 hiperconexiones; comprobado que no hay extremos de enlace ausentes. MkDocs `--strict` terminó con código 0.
- [x] El GIFT contiene respuestas y retroalimentación con soluciones de referencia; se conserva en el remoto docente privado y no se publica como archivo fuente en `origin/main`. La entrega del cuestionario al alumnado se hará mediante Moodle.

**Siguiente paso:** importar el GIFT en Moodle para validar el formato de la plataforma y probar la secuencia con una cuenta de estudiante; el alumnado debe tener disponibles ambos recursos.

## Renumerado de los materiales avanzados de NumPy — 2026-10-19

Para que cada documento de teoría `.md` y su notebook guiado compartan el mismo número de archivo, se renumeró el bloque avanzado de NumPy:

- **Casos prácticos**: `07c-casos-practicos-numpy.md` → `10-numpy-casos-practicos.md` (emparejado con el notebook `10_numpy_casos_practicos.ipynb`, ya numerado 10).
- **Aleatoriedad**: el notebook `12_numpy_aleatoriedad_avanzado.ipynb` → `11_numpy_aleatoriedad_avanzado.ipynb` (el `.md` ya era `11-numpy-aleatoriedad-avanzado.md`).
- **Entrada/salida**: el notebook `13_numpy_io_archivos_avanzado.ipynb` → `12_numpy_io_archivos_avanzado.ipynb` (el `.md` ya era `12-numpy-io-archivos-avanzado.md`).
- **Ufuncs/estadística**: el notebook `14_numpy_ufuncs_estadistica_avanzado.ipynb` → `13_numpy_ufuncs_estadistica_avanzado.ipynb` (el `.md` ya era `13-numpy-ufuncs-estadistica-avanzado.md`).
- **Álgebra lineal avanzada**: tanto el `.md` `10-numpy-algebra-lineal-avanzado.md` como el notebook `11_numpy_algebra_lineal_avanzado.ipynb` pasan a **14** (`14-numpy-algebra-lineal-avanzado.md` y `14_numpy_algebra_lineal_avanzado.ipynb`), quedando como material de consulta/UD3 tras la serie.

Resultado final (pares alineados): casos=10, aleatoriedad=11, io=12, ufuncs=13, álgebra=14. Se actualizaron las referencias en `01-teoria/README.md`, `docs/unidades/ud01.md`, `NOTAS_PROXIMA_SESION.md`, guiones 04/05 de clase, README del paquete Moodle y los enlaces internos de los propios `.md`. Los notebooks renombrados son JSON válidos (renombrados con `git mv`).

**Siguiente paso:** regenerar los PDF del paquete Moodle de UD1 con los nuevos nombres de origen si se publica el material en Moodle.

## Mejoras al notebook avanzado de aleatoriedad — 2026-10-19

- [x] Añadidas a `01-fundamentos-python/02-ejemplos/11_numpy_aleatoriedad_avanzado.ipynb` las **gráficas de las distribuciones**: una figura 2×3 (15×8) con histogramas de las continuas (Uniforme, Normal, Exponencial) y barras de frecuencias de las discretas (Binomial, Poisson, enteros uniformes), todo con `default_rng(0)` y 10 000 muestras.
- [x] Añadida la sección **"Dataset 2D: barajar bien vs. mal"** con ejemplo didáctico: muestra el fallo de permutar `X` y `y` por separado (se rompe la correspondencia fila-etiqueta) frente a la forma correcta de permutar los índices una sola vez y aplicarlos a ambas (`idx = rng.permutation(n); X[idx]; y[idx]`), con verificación de que cada fila conserva su etiqueta.
- [x] Notebook validado: JSON correcto (28 celdas) y todas las celdas de código compilan con `ast`.

**Validación completada el 2026-10-19:** notebook ejecutado correctamente con `nbclient`. Queda actualizar el paquete Moodle si procede.

## Revisión de sincronización y libros NumPy — 2026-10-18

- [x] Revisado el estado local de PIA: hay cambios sin consolidar en cuatro notebooks (`01_introduccion_entorno_python.ipynb`, `02_variables_tipos_operadores.ipynb`, `10_numpy_casos_practicos.ipynb` y `01_pandas_fundamentos.ipynb`), además de `.codex/` y `.opencode/origin` locales. Se conservan como trabajo local.
- [x] El intento del 2026-10-18 quedó bloqueado por el volumen EVO no montado; el 2026-10-19 el usuario confirma que los cambios del instituto ya están incorporados mediante Unison. Revisados en esta sesión, sin repetir la sincronización.
- [x] Localizado el archivo histórico `01-fundamentos-python/90-archivo/NumPy-20251016.zip` (7,8 MB), que contiene el EPUB de referencia según `DECISIONES_MATERIAL_ARCHIVADO.md`; el material activo está en `01-fundamentos-python/01-teoria/` y `02-ejemplos/`.

**Siguiente paso:** mantener la sincronización entre equipos; la revisión del EPUB histórico sigue siendo opcional.

## Catálogo de bibliografía NumPy — 2026-10-18

- [x] Buscados los mejores libros sobre NumPy (solo o con DS/ML) y comprobado qué tenemos en el equipo. Todo lo relevante está en `/datos/RafaelAlberti` (mayoritariamente en `RafaelAlberti26_27/Libros/`, con duplicados históricos en 23_24/24_25/25_26); `/datos/Biblioteca` es de ficción y `/datos/libros` está sin descomprimir; `/datos/descargas` no existe.
- [x] Extraídos los TOC de los manuales con sección NumPy: **Python Data Science Handbook** (VanderPlas 2023, Parte II C4-C12), **Python for Data Analysis** (McKinney 2022, C4), **Python NumPy For Beginners** (2022, 6 caps), **Machine Learning for Beginners** (2020, C3), **Essential Math for Data Science** (C4 álgebra lineal), **Python for Data Science** (Vasiliev 2022, C3), **Python 4 DS For Dummies**, **Hands-On Data Analysis with Pandas**.
- [x] Determinado que **PDSH (VanderPlas) es el manual de NumPy más completo**; McK aporta álgebra lineal + I/O de arrays + generación aleatoria; NBeg aporta práctica aplicada (CSV, estadística, red neuronal) y EM4DS el fundamento matemático.
- [x] Creado el índice combinado `01-fundamentos-python/05-recursos/INDICE_NUMPY_LIBROS.md` con 7 bloques (antes de NumPy, fundamentos de arrays, indexado/rebanado, operaciones/ufuncs, ordenación/estructuras, aleatorios e I/O, aplicaciones) y tabla por libro; enlazado desde `01-fundamentos-python/README.md` (sección Recursos).
- [ ] Revisar si `90-archivo/NumPy-20251016.zip` (EPUB histórico de NumPy) merece incorporarse al catálogo de la biblioteca. Sin decisión tomada; pendiente de valoración.

**Siguiente paso sugerido:** revisar el EPUB histórico si aporta valor y contrastar el material en clase. Los notebooks avanzados ya se validaron en ejecución; la revisión del 2026-10-19 vuelve a comprobar los ejemplos 10–13.

## Guion de la quinta clase (3 h) — 2026-10-18

- [x] Creado `01-fundamentos-python/99-profesor/GUION_QUINTA_CLASE_PIA_UD1.md` (3 h): retoma NumPy donde quedó en la cuarta (se saltó la parte final y se pasó antes de tiempo a pandas), cierra ufuncs/estadística (13) como esencial, aleatoriedad (11) esencial en parte, I/O (12) como apunte, y deja **álgebra lineal (10) para UD3** (kNN/clustering/PCA) y **JAX** como ampliación; luego EDA con NumPy (repaso de `09_eda_numpy`, ya completo), ejercicios NumPy agrupados (ya hay 18) y **transición suave a pandas** (Series → DataFrame por Series → arranque de indexación con `loc`/`iloc` simples). No se ha creado teoría nueva de EDA ni ejercicios: ya están hechos.

## Expansión NumPy avanzada — 2026-10-18

- [x] Diagnóstico de cobertura: el material NumPy de UD1 cubre bien fundamentos, ufuncs, broadcasting, máscaras y vistas/copias, pero es superficial en **álgebra lineal**, **números aleatorios**, **entrada/salida de archivos** y **funciones universales/estadística avanzadas**.
- [x] Creados **4 documentos de teoría nuevos** (sin modificar los existentes):
  - `01-fundamentos-python/01-teoria/14-numpy-algebra-lineal-avanzado.md`
  - `01-fundamentos-python/01-teoria/11-numpy-aleatoriedad-avanzado.md`
  - `01-fundamentos-python/01-teoria/12-numpy-io-archivos-avanzado.md`
  - `01-fundamentos-python/01-teoria/13-numpy-ufuncs-estadistica-avanzado.md`
- [x] Creados **4 notebooks guiados equivalentes** en `02-ejemplos/` (numerados 11-14, cada uno con celdas markdown explicativas y código ejecutable). Validados con `nbclient` sin errores.
- [x] Enlazados los nuevos documentos en: `01-teoria/README.md` (tabla de ruta), `01-fundamentos-python/README.md` (teoría), `docs/unidades/ud01.md` (enlaces directos a los 4 avanzados).
- [x] `mkdocs build --strict` superado sin errores.
- [x] Regenerados los PDF de NumPy avanzado con Pandoc + XeLaTeX en `Moodle/01-UD1/01-documentacion/`; comprobados existencia y tamaño no vacío. La tabla del README de documentación queda actualizada para los PDF 16–20.
- [x] Saneado `11-numpy-aleatoriedad-avanzado.md`: convertidas las secuencias literales `\n` en saltos de línea reales y regenerado su PDF con Pandoc + XeLaTeX; Markdown y PDF verificados.
- [x] Saneados los nombres de los cuatro PDF avanzados para que coincidan con el nombre base de sus fuentes Markdown (`10-numpy...pdf` a `13-numpy...pdf`), eliminando los nombres antiguos `17_...`–`20_...` sin duplicados.
- [ ] Revisar los notebooks con el dossier de nuevo contenido previo a mostrar en clase.

«Semicerrado» significa que el repositorio está listo para uso docente y no tiene bloqueos operativos, pero seguirá admitiendo mejoras cuando una revisión en profundidad o el uso real en aula revele cambios convenientes.

El repositorio reorganizado es utilizable como base docente para el curso 2026-2027. Los pendientes restantes no impiden compartirlo ni utilizarlo: dependen de Moodle, del comienzo real del curso o de futuras mejoras opcionales.

## Estado operativo actual

- [x] Ampliado y publicado en `origin/main` el material de NumPy: guía avanzada `06-numpy-avanzado.md`, broadcasting con ejemplos aplicados, casos prácticos `10-numpy-casos-practicos.md`, notebook canónico `09_numpy_avanzado.ipynb` y taller `10_numpy_casos_practicos.ipynb` (commit `8a81bb4c`); corrección de errata en broadcasting publicada en `d65f9959`. El notebook JAX usa un benchmark moderado para el aula.
- [x] Creada, enlazada desde la portada y publicada la ficha `docs/accesos-rapidos.md` con las direcciones de GitHub Pages y del repositorio del alumnado (commit `8a81bb4c`).
- [x] Preparada la cuarta clase de PIA (NumPy ampliado y JAX). Revisada la teoría y los ejemplos de pandas de UD2: hay material suficiente (`01-pandas-introduccion.md`, `02-pandas-ejemplos-guia.md` y opcionalmente `05-preparacion-datos-ml.md`), así que solo se enlaza como bloque opcional de preparación de datos en el guion si sobra tiempo tras NumPy/JAX, sin crear teoría nueva.

- [x] Actualizado `NOTAS_PROXIMA_SESION.md` como handoff portable para reanudar PIA desde otro ordenador, con el avance real de clase, el plan de mañana, rutas Moodle y decisiones pendientes.
- [x] Cerrada la preparación de la tercera clase de PIA: guion de estructuras adicionales con POO opcional, materiales listos en `Moodle/01-UD1/` y validación de notebooks/build completada. Antes de entrar al aula solo falta confirmar que el notebook de estructuras adicionales está visible en Moodle; los recursos de POO se mantienen ocultos si no se alcanza ese bloque.
- [x] Registrado el resultado real de la segunda clase: cuestionario y ejercicios básicos, hasta estructuras de datos fundamentales. Preparado el guion de la tercera clase, que prioriza `Counter`, `defaultdict` y `deque`, con POO opcional.
- [x] Incorporados al paquete temporal Moodle de UD1 los notebooks de estructuras adicionales, POO y ejercicios de POO; el bloque POO se publica solo si se alcanza en clase.
- [x] Reorientadas las páginas públicas de prácticas y evaluación de UD1 al alumnado; retiradas las rutas internas a material docente y las instrucciones para importar GIFT.
- [x] Incorporada la guía activa de orientación a objetos de Python en UD1, enlazada entre estructuras de datos y NumPy, y referenciada desde UD4 como preparación para PyTorch. Actualizados objetivos, contenidos, actividades, propósito y materiales asociados; añadidos un notebook guiado y un cuaderno de ejercicios, sin modificar código de PyTorch ni materiales sensibles. Publicación selectiva en `origin/main`: `9e921dac`.

- [x] Añadida a la guía de Python de UD1 la trampa práctica de listas y otros valores mutables como parámetros por defecto, con el patrón recomendado de `None`; enlazada desde la ampliación del guion de segunda clase. La corrección de redacción se sincronizó en el repo docente `f9edfd54` y en el público `179592f4`; el PDF regenerado permanece en el paquete Moodle local.
- [x] Preparados tres bancos GIFT adicionales de UD1 (POO, NumPy y EDA, diez preguntas cada uno). Permanecen como fuentes docentes con respuesta correcta; queda pendiente validarlos e importarlos a Moodle cuando se decida activarlos.
- [x] Preparado el guion de la segunda clase de PIA según el avance real: revisión de control de flujo, funciones con parámetros y `return`, y aplicación a listas con una ruta alternativa de refuerzo.
- [x] Ampliada la secuencia de NumPy en UD1: `06-numpy-avanzado.md`, guía de casos `10-numpy-casos-practicos.md`, broadcasting extendido y notebook de casos con muchos ejemplos. El guion de cuarta clase prioriza NumPy/JAX; pandas y R quedan como enganches optativos.
- [x] Preparado y publicado el apéndice optativo de IA clásica en UD11: guía de búsqueda y juegos, ejemplos Python autocontenidos de DFS/BFS/A* y minimax/alfa-beta. Commit privado `be2b1a6d`, publicación en `origin/main` `703f3aa8`; no añade evaluación ordinaria.
- [x] Corregida la estructura de las tres tablas Markdown del guion docente y revisadas las tildes y la ortografía del documento.
- [x] Corregido el separador de tres columnas en la tabla de ritmo principal del guion docente de primera clase.
- [x] Sincronizado el remoto privado `teacher/main` (commit `5582bfca`) y publicada en `origin/main` la presentación del curso y la limpieza de textos docentes en el portal (commit `daca527c`). Se retiraron del árbol público dos notebooks de soluciones y un GIFT con respuestas (commit `5d4b3f29`); los ficheros permanecen en el repositorio privado.
- [x] Ampliado y ubicado en `01-fundamentos-python/99-profesor/GUION_PRIMERA_CLASE_PIA_2026_09_29.md` el guion docente de la primera clase: presentacion del modulo, ritmo principal de dos horas, alternativa si la presentacion llega a 30 minutos, diagnostico inicial, notebook guiado y mini-reto.
- [x] Importado en Moodle el GIFT de diagnostico tecnico inicial de PIA; queda como cuestionario no evaluable y separado del calificador.
- [x] Adaptado el diagnostico inicial de PIA desde el formulario historico: Feedback anonimo para circunstancias y experiencia, GIFT tecnico no evaluable de 20 preguntas sobre Python, IA, ML, DL, LLM, RAG, agentes y modelos locales, y separacion del bloque de Big Data para SBD.
- [x] Reorganizado el paquete temporal de Moodle por unidad en `Moodle/00-UD0/` y `Moodle/01-UD1/`, con documentación de UD1 en PDF y los notebooks en carpetas separadas; `Moodle/` permanece excluida de Git y se regenera desde las fuentes tras borrarla o subirla.
- [x] Regenerado localmente el paquete de documentación de UD1 con 15 PDF mediante Pandoc + XeLaTeX en `Moodle/01-UD1/01-documentacion/`; queda pendiente publicar y comprobar estos recursos en Moodle.
- [x] Revisada la orientacion publica del portal: portada y manual Pixi reescritos para el alumnado; eliminadas referencias a planificacion interna, recursos del profesorado, flujo docente y un portal futuro.
- [x] Preparada la primera clase del 2026-09-29: guion de presentacion de 15-20 minutos y checklist de publicacion inicial de Moodle para UD1 en `00-planificación/`.
- [x] Añadida `docs/presentacion-curso.md` y enlazada desde la portada y la navegación pública; resume ruta, evaluación, entregas, uso de IA y proyecto integrado sin sustituir las normas ni rúbricas detalladas.
- [x] Definida la evaluacion operativa 2026-2027: ponderacion de RA para Seneca, arbol e instrumentos del calificador Moodle y matriz individual RA/CE en `00-planificación/`.
- [x] Las notas de continuidad técnica se separan del estado docente en `NOTAS_PROXIMA_SESION.md`; el fichero recoge la exploración pendiente del grafo Graphify y no sustituye esta hoja de ruta.
- [x] Cerrada la sesión del 2026-08-19 dejando en `NOTAS_PROXIMA_SESION.md` el orden de trabajo recomendado para la siguiente sesión.
- [x] Grafo de conocimiento Graphify generado para el corpus completo de PIA: 2.655 nodos, 3.508 aristas, 332 comunidades y salidas `graphify-out/graph.html`, `graphify-out/graph.json` y `graphify-out/GRAPH_REPORT.md`; el diagnóstico histórico registraba 423 aristas con extremos ausentes; la revisión del JSON actual del 2026-09-30 encuentra cero extremos ausentes en aristas e hiperconexiones. El grafo sigue siendo parcial para los materiales recientes de Moodle y no acredita publicación externa.
- [x] Regenerado desde cero el chunk 03 de Graphify: `graphify-out/.graphify_chunk_03.json` contiene JSON válido y fue parseado tras la escritura (22 nodos, 20 aristas y 3 hiperconexiones; `DEEP_MODE=false`).
- [x] Regenerado desde cero el chunk 04 de Graphify: `graphify-out/.graphify_chunk_04.json` contiene JSON válido y fue parseado tras la escritura (35 nodos, 27 aristas y 3 hiperconexiones; `DEEP_MODE=false`; 22/22 archivos representados).
- [x] Regenerado desde cero el chunk 02 de Graphify: `graphify-out/.graphify_chunk_02.json` contiene JSON válido y fue parseado tras la escritura (41 nodos, 37 aristas y 3 hiperconexiones; `DEEP_MODE=false`).
- [x] Regenerado desde cero el chunk 12 de Graphify: `graphify-out/.graphify_chunk_12.json` contiene JSON válido y fue parseado tras la escritura (55 nodos, 47 aristas y 3 hiperconexiones; `DEEP_MODE=false`).
- [x] Regenerado desde cero el chunk 11 de Graphify: `graphify-out/.graphify_chunk_11.json` contiene JSON válido y fue parseado tras la escritura (54 nodos, 34 aristas y 3 hiperconexiones; `DEEP_MODE=false`).
- [x] Reorganización curricular y documental completada.
- [x] Evaluación transversal normalizada en las unidades activas.
- [x] Material archivado revisado con decisiones explícitas.
- [x] Nomenclatura basada en semanas eliminada de rutas, ficheros y textos activos.
- [x] Verificación final de que no quedan referencias `semana`/`Semana` en materiales activos, excluyendo datos reales, archivos históricos, `99-sensible/` y `site/` generado.
- [x] Rotación de claves API completada.
- [x] UD3 y su capstone quedan utilizables para el curso: dataset reproducible, P2/P3 ejecutados con datos reales y resultados suficientes como evidencia docente, sin continuar optimizando estas prácticas.
- [x] Navegación pública P0 corregida: las 12 páginas de unidad ofrecen destinos reales o estados explícitos para sus 60 secciones, una ruta común de puesta en marcha y una comprobación automática posterior al build.
- [x] Rutas canónicas del alumnado aclaradas y normas comunes de entrega y uso de IA enlazadas desde las actividades evaluables activas de UD1–UD10 y UD12; UD11 queda fuera por ser anexo opcional sin evaluación ordinaria.
- [x] Apéndice de dataset como grafo (Neo4j/Cypher) preparado para aula: apéndice versionado, kit de aula con mini-tarea del alumnado, fixture y bloques Cypher; demo y soluciones como material docente local.
- [ ] Validar los cuestionarios base GIFT de UD1 y UD2 en Moodle; el diagnóstico inicial ya consta como importado. El mantenimiento histórico no se considera un bloqueo actual sin una nueva comprobación.
- [x] Creados y validados sintácticamente los tres cuestionarios GIFT específicos de UD1 (`cuestionario-poo-python.gift`, `cuestionario-numpy.gift` y `cuestionario-eda-numpy.gift`), con 10 preguntas cada uno y contenidos limitados a los materiales activos.
- [ ] Pendiente validar e importar en Moodle los tres cuestionarios GIFT específicos de UD1.
- [x] Ampliado NumPy en UD1 con teoría, broadcasting, ejemplos prácticos y guion docente de cuarta clase. Rutas: `06-numpy-avanzado.md`, `07-broadcasting-numpy.md`, `10-numpy-casos-practicos.md`, notebooks `09_numpy_avanzado.ipynb` y `10_numpy_casos_practicos.ipynb`, más `GUION_CUARTA_CLASE_PIA_UD1.md`. Build y ejecución de notebooks validados; queda pendiente confirmar su publicación en Moodle y la sincronización selectiva a GitHub Pages.
- [x] Cerrado el hueco documental de rendimiento y vectorización de NumPy con `01-fundamentos-python/01-teoria/07-numpy-rendimiento.md`, enlazado como material principal al notebook `06_numpy_rendimiento.ipynb`. Queda pendiente únicamente validar y publicar el material en Moodle.

## Revisión de `00-planificación` — 2026-08-20

- [x] Examinados `README.md`, inventarios, comparativa multicurso, plantillas y radar de avances de IA.
- [x] Confirmado que los pendientes de los inventarios y de la sección «Pendientes antes de reorganizar» son registros históricos de la fase previa; no describen tareas abiertas del árbol reorganizado.
- [x] Contrastadas las decisiones que allí figuraban como pendientes: estructura final de 12 unidades, archivo de material antiguo, MCP, Lab3, evaluación, proyecto integrado y eliminación de la nomenclatura por semanas ya están resueltos en el repositorio activo.
- [x] No se detecta ninguna modificación adicional necesaria para cerrar la reorganización.
- [x] `mkdocs build --strict` supera la comprobación actual.

La carpeta `00-planificación` se conserva como archivo de trazabilidad y material de planificación. El radar de avances y las plantillas siguen siendo instrumentos vivos, pero su mantenimiento no constituye deuda de reorganización.

## Completado

- Estructura general reorganizada en 12 unidades:
  1. `01-fundamentos-python/`
  2. `02-tratamiento-datos/`
  3. `03-machine-learning/`
  4. `04-deep-learning/`
  5. `05-cloud-mlops/`
  6. `06-llm-agentes/`
  7. `07-convergencia-herramientas/`
  8. `08-vision-xai/`
  9. `09-gpu-avanzado/`
  10. `10-series-temporales/`
  11. `11-anexos/`
  12. `12-proyecto-integrado/`
- UD7 completada, verificada y archivada vía OpenSpec.
- Documentación del proyecto integrado completada:
  - guía del proyecto final;
  - evaluación;
  - mapa de mini-proyectos;
  - checkpoints;
  - banco de ejemplos;
  - FAQ.
- Proyecto integrado reorientado a mini-proyectos progresivos y proyecto final libre con al menos dos fuentes de datos.
- Plantillas transversales añadidas:
  - declaración de uso de IA;
  - normas de trabajo en equipo, coevaluación y entregas.
- Publicadas en el portal las normas comunes para todas las actividades con entrega: penalización gradual por retraso, fecha de cierre, excepciones, evidencias del proceso con IA, verificación independiente y responsabilidad sobre el resultado.
- Ficheros sensibles movidos a `99-sensible/`, sustitución de claves reales por placeholders en materiales revisados y exclusión activa en `.gitignore`.
- Verificado que no quedan claves reales fuera de `99-sensible/` en la revisión realizada.
- Creada la estructura base de evaluación para UD1 y UD2 en `04-evaluacion/`.

## Rotación de claves API

- [x] **OpenAI** — marcada como rotada por el usuario el 2026-07-02.
  - Origen documentado: `99-sensible/openAI-API-Key.txt`
  - Origen documentado: `99-sensible/OPENAI_API_KEY_desde_notebook.txt`
- [x] **Hopsworks** — marcada como rotada por el usuario el 2026-07-02.
  - Origen documentado: `99-sensible/hopsWorks-API-KEY.txt`
- [x] **PageIndex** — marcada como rotada por el usuario el 2026-07-02.
  - Origen documentado: `99-sensible/PageIndex-ApiKey.txt`

## Pendientes críticos

- [x] **Rotar claves API extraídas.** OpenAI, Hopsworks y PageIndex quedan marcadas como rotadas.

## Pendientes importantes

- [x] **Reabrir UD4 (Deep Learning) para saneamiento estructural.** Cerrado operativamente el 2026-07-06: teoría separada, visión movida a UD8, NLP/Transformers a UD6, series temporales a UD10, proyectos tabulares decididos, recursos revisados, evaluación alineada y `mkdocs build --strict` validado.
- [ ] Validar en Moodle los cuestionarios base GIFT de UD1 y UD2; no confundirlos con el diagnóstico inicial ya importado.
- [x] Revisar ZIPs archivados reales con decisión explícita: conservar, mover, documentar o descartar (completado 2026-06-28).
- [x] MCP queda incorporado a UD6 como contenido activo integrado en prácticas, documentación y evaluación. El refuerzo MCP de `06-llm-agentes/05-recursos/mcp-refuerzo/` se mantiene como material opcional condicionado al test inicial; el material antiguo de `06-llm-agentes/90-archivo/MCP-24-25/` queda como histórico.
- [x] Revisar materiales de archivo (`90-archivo/` y `90-archivo-historico/`) antes de distribuirlos al alumnado (completado 2026-06-28).
- [x] Convertir el pendiente genérico de legacy disperso en decisiones por ruta concreta antes de mover o eliminar material (completado 2026-06-28).
- [x] Confirmar si conviene desarrollar el Lab3 de dataset propio en UD3 para igualarlo a Lab1/Lab2 (Lab3 ya existe y está completo).

## Mejoras opcionales

- [x] Revisar H5P históricos solo si se recupera material externo: no quedan ficheros `.h5p` en el repositorio.
- [x] UD6 (LLM/Agentes): crear rúbricas e instrucciones de entrega (completado 2026-06-29)
- [x] UD8 (Visión/XAI): crear evaluación y rúbricas (completado 2026-07-01)
- [x] UD10 (Series Temporales): crear enunciados, rúbricas e instrucciones de entrega (completado 2026-07-01)
- [x] UD4 (DL): extraer rúbricas a 04-evaluacion/ + crear GIFT (completado 2026-07-01)
- [x] Añadir 04-evaluacion/README.md a unidades que faltan (completado 2026-07-01)
- [x] Unificar checklists de entrega en unidades distribuidas (completado 2026-07-01)
- [x] Eliminar nomenclatura de semanas en materiales activos y sustituirla por bloques, temas o fases (completado 2026-07-02).

## Próximas acciones sugeridas

1. En la próxima sesión, abrir en `teacher` y revisar el contenido de los tres archivos retirados de `origin/main`: `03-machine-learning/03-practicas/midterm-capstone/Peliculas/Practica_Peliculas_OK/notebooks/profesor/P2_PyCaret_sol.ipynb`, `03-machine-learning/03-practicas/midterm-capstone/Peliculas/Practica_Peliculas_OK/notebooks/profesor/P3_Modelo_sol.ipynb` y `06-llm-agentes/02-ejemplos/nlp-transformers-ud4/tareas/Transformers_Test_Moodle.gift`; después decidir si se solicita la purga del historial público. Los archivos siguen recuperables en commits anteriores y purgarlos requiere reescribir historial y coordinar clones.
2. Confirmar qué recursos iniciales están realmente visibles en Moodle y decidir si se suben los 15 PDF de UD1 preparados, incluidos POO y NumPy/JAX; comprobar también qué notebooks de UD1 están publicados y probar el acceso con una cuenta de estudiante. No marcar como publicados los archivos que solo estén preparados.
3. Configurar y verificar en Seneca los pesos RA/CE de `00-planificación/PONDERACION_RA_SENECA_2026_2027.md`.
4. Montar y comprobar con una cuenta de prueba el curso plantilla Moodle según `00-planificación/CONFIGURACION_CALIFICADOR_MOODLE_2026_2027.md`; validar los GIFT base de UD1/UD2 y decidir cuándo importar los cuestionarios adicionales de POO, NumPy y EDA. El diagnóstico inicial ya está registrado como importado.
5. Antes de evaluar al primer grupo, duplicar `00-planificación/plantilla_seguimiento_ra_ce.csv` por alumno y realizar una prueba con dos evidencias ficticias.
6. Realizar las comprobaciones Windows/macOS de Pixi y de los ejemplos que se vayan a usar cuando haya equipos disponibles.
7. El día que se imparta el apéndice de grafos: arrancar el contenedor Neo4j, cargar el fixture y repasar los resultados esperados de `demo-profesor.md`.
8. Profundizar o adaptar prácticas concretas solo si el uso durante el curso revela una necesidad docente real.

## Agenda de la próxima sesión — NumPy/JAX

1. Antes de clase, confirmar que los notebooks `09_numpy_avanzado.ipynb`, `10_numpy_casos_practicos.ipynb` y `08_introduccion_jax_comparativa.ipynb` están accesibles en Moodle.
2. Comprobar si está disponible el entorno `pia-ud1` con JAX. Si no, no instalar dependencias durante la sesión: completar NumPy y dejar JAX para otra ocasión.
3. Priorizar ejes, máscaras, broadcasting aplicado y los ejemplos de distancia/normalización del taller. JAX después; si sobra tiempo, elegir solo un enganche entre pandas y R.
4. Tras la clase, anotar lo realmente trabajado y ajustar el paquete Moodle. Confirmar aparte visibilidad de los 15 PDF y estado del cuestionario base.

## Pendiente de seguridad del repositorio público

Decidir, tras revisar su contenido, si se solicita la purga del historial de los tres archivos docentes retirados de `origin/main`; hacerlo reescribe el historial y requiere coordinación de clones. No purgar sin decisión expresa.
5. Preparar el inicio de SBD con el método de PIA: primero revisar el estado del repo, la presentación y los guiones existentes; después ajustar la clase de dos horas y organizar los materiales Moodle por unidad, conservando el paquete como preparación temporal excluida de Git.


## Continuación — 2026-07-21 (normas comunes de entrega y uso de IA)

### Hecho

- Creado `docs/normas-entregas-y-uso-de-ia.md` como norma transversal, pública y versionada para todas las actividades con entrega.
- Definida una penalización calculable del 5 % de la calificación obtenida por cada periodo de 24 horas iniciado, hasta el cierre ordinario a los siete días.
- Reguladas las excepciones justificadas y las condiciones especiales de cierre.
- Diferenciada la evidencia del proceso cuando se utiliza SDD de la selección representativa de prompts cuando no se utiliza, sin exigir conversaciones completas.
- Exigida verificación independiente mediante pruebas, casos límite, fuentes, métricas, seguridad, privacidad, licencias y declaración de limitaciones, según corresponda.
- Enlazadas las normas desde la portada pública `docs/index.md`.

### Estado

- [x] Enlazadas las normas desde los enunciados o instrucciones canónicas de todas las unidades con evaluación ordinaria activa (UD1–UD10 y UD12). UD11 se excluye deliberadamente: su única actividad evaluable es opcional y permanece archivada.

### Siguiente paso recomendado

Mantener un único recordatorio enlazado en cada ruta evaluable canónica y evitar duplicar la política completa.

## Continuación — 2026-07-22 (auditoría de `environment.yml`)

### Resultado

- Auditado `environment.yml` frente a los imports y dependencias de los materiales activos.
- Se confirma que contiene un núcleo útil, pero **no es todavía un entorno único completo y reproducible para todo el curso**.
- Faltan dependencias de varias unidades (`fastapi`, `uvicorn`, `streamlit`, `flask`, `xgboost`, `scikeras`, `opencv`, `pillow`, `pyarrow`, `pandera`, `mlflow`, `shap`, `python-dotenv`, entre otras).
- `pytorch-cuda=13.0` se considera demasiado específico para el entorno común y `pandas>=3.0` requiere revisar compatibilidad con proyectos concretos.

### Siguiente paso recomendado

Reestructurar el entorno en una base común reproducible y extras por unidad/GPU antes de incorporarlo como receta completa del curso.

## Continuación — 2026-07-22 (piloto Pixi)

### Resultado

- Instalado Pixi `0.73.0` y creado un prototipo aislado fuera del repositorio.
- Comprobada la composición de un entorno base (`default`) y otro con una feature adicional (`ud3`), usando `pixi.toml`, `pixi.lock` y `pixi run --environment`.
- El modelo de features funciona correctamente, pero cada entorno instalado mantiene su propio prefijo: en el piloto `default` ocupó aproximadamente 279 MB y `ud3` 210 MB, con unos 99 MB adicionales de caché compartida.

### Decisión provisional

Pixi mejora la organización y reproducibilidad de variantes, pero **no garantiza por sí solo un ahorro grande de disco** si se instalan muchos entornos simultáneamente. Esta hipótesis quedó contrastada con el piloto de `uv` documentado a continuación.

### Siguiente paso recomendado

Comparación con `uv` realizada; la decisión provisional actualizada queda documentada en el bloque siguiente.

## Continuación — 2026-07-22 (piloto uv)

### Resultado

- Probado `uv 0.5.20` en un proyecto aislado con Python 3.12, NumPy y el grupo `ud3` con scikit-learn.
- `uv sync --no-group ud3` y `uv sync --group ud3` reutilizan el mismo `.venv`; no crean un entorno adicional.
- El entorno pasó de aproximadamente 62 MB con la base a 208 MB con `ud3`, y volvió a 62 MB al retirar el grupo.
- El mismo intérprete se mantuvo durante los cambios de grupos.

### Decisión provisional

El usuario confirma que unos cientos de megabytes no son un problema; por tanto, el criterio principal pasa a ser el aislamiento y la compatibilidad con paquetes Conda/nativos y variantes CPU/GPU. Con ese criterio, Pixi queda como candidato preferente, aunque falta probar una estructura más próxima al curso real.

### Siguiente paso recomendado

Diseñar un prototipo PIA con `pixi.toml` y features `default`, `ud3`, `ud4` y `gpu`, y preparar un manual breve de Pixi si la prueba resulta satisfactoria. Mantener `uv` documentado como alternativa evaluada.

## Continuación — 2026-07-23 (manual inicial de Pixi)

### Hecho

- Creado `docs/manual-pixi-pia.md` como guía docente para personas que no han usado Pixi.
- Documentados instalación, conceptos, comandos, features, entornos, CPU/GPU, VS Code/Jupyter, resolución de problemas y buenas prácticas de versionado.
- Añadido un diseño piloto PIA con `default`, `ud3`, `ud4` y `gpu`, dejando explícito que todavía no es una migración real.
- Enlazado el manual desde `docs/index.md`.

### Siguiente paso recomendado

Probar el diseño del manual con las dependencias reales del curso y verificar un clon limpio antes de decidir si se sustituye `environment.yml`.

## Continuación — 2026-07-25 (prototipo Pixi del repositorio)

### Hecho

- Creado `pixi.toml` como prototipo versionable del entorno PIA.
- Definida una base común `default` con Python 3.12, NumPy, pandas, SciPy, JupyterLab e IPykernel.
- Añadidas las features `ud3` (scikit-learn y XGBoost), `ud4` (PyTorch y TorchVision) y `gpu` como marcador sin paquetes de hardware obligatorios.
- Definidos los entornos combinables `default`, `ud3`, `ud4` y `ud4-gpu`.
- Excluidos `.pixi/` y cachés locales de Pixi en `.gitignore`; `pixi.toml` y `pixi.lock` quedan versionables.
- Resueltos e instalados en Linux los entornos `default`, `ud3`, `ud4` y `ud4-gpu` con Pixi 0.73.0; las comprobaciones de imports básicos, ML clásico y PyTorch/TorchVision funcionan.
- Generado `pixi.lock` y verificado que está actualizado.

### Queda pendiente

- Probar el mismo lockfile en un clon limpio y en las plataformas objetivo.
- Comprobar la disponibilidad y compatibilidad de PyTorch/TorchVision en CPU y de la variante GPU por plataforma.
- Comparar las dependencias del prototipo con todos los imports activos del curso y añadir extras por unidad que falten.
- Decidir, después de esas pruebas, si `pixi.toml` sustituye oficialmente a `environment.yml`.

### Siguiente paso recomendado

Validar el lockfile en un clon limpio y revisar si conviene mantener `ud4-gpu` separado: con la feature GPU todavía vacía, ese entorno reproduce el prefijo de `ud4` sin aportar una variante real.

## Continuación — 2026-07-25 (auditoría de documentación Poetry)

### Resultado

- Confirmada documentación activa de Poetry en UD3, no solo restos históricos:
  - `03-machine-learning/01-teoria/10-guia-proyecto-python-poetry.md`;
  - sección extensa sobre Poetry en `03-machine-learning/01-teoria/06-guia-creacion-datasets-propios.md`;
  - guías de FastAPI y Streamlit;
  - laboratorios de creación de datasets con `pyproject.toml` y `poetry.lock`;
  - rúbrica de datasets que evalúa el uso de Poetry.
- También hay referencias opcionales a Poetry en UD9 y en varios checklists/propuestas de entornos reproducibles.

### Estado posterior

La decisión ya está tomada: Pixi es el gestor operativo del módulo y Poetry queda solo como contexto mínimo de empaquetado. Lab1 validó la migración; la tarea pendiente es sustituir gradualmente las restantes guías operativas que aún presenten Poetry como flujo práctico.

## Continuación — 2026-07-25 (decisión Poetry/Pixi)

### Decisión provisional

- Pixi será el gestor operativo principal de entornos y dependencias del módulo.
- Poetry se reducirá a una referencia mínima sobre empaquetado/proyectos Python; no será el flujo recomendado para las prácticas.
- No se mezclarán dos gestores de dependencias dentro del mismo proyecto: primero se migrará y probará un laboratorio real de UD3 antes de retirar sus instrucciones de Poetry.

### Pendiente real

- Sustituir progresivamente las demás guías y rúbricas operativas que aún presenten Poetry como flujo de trabajo.

### Siguiente paso recomendado

Validar el piloto de Lab1 con claves reales en Linux/WSL2 y, cuando sea posible, en Windows y macOS.

## Continuación — 2026-07-25 (auditoría Lab1 Poetry)

### Resultado

- El laboratorio `03-machine-learning/03-practicas/laboratorios/Lab1/mi_dataset_peliculas/` usa realmente `requests`, `pandas` y `python-dotenv`.
- Su `pyproject.toml` declara erróneamente también `dotenv` y exige Python `>=3.14`, mientras el entorno PIA objetivo es Python 3.12.
- Las dos guías `CreacionDataset.md` y `CreacionDataset (1).md` duplican contenido y contienen instrucciones Poetry divergentes; una usa ejemplos con Polars que no coinciden con el código real.
- El laboratorio no necesita publicar un paquete para ser evaluable; el problema principal es ejecutar el código de forma reproducible desde `src/`.

### Estado

El piloto ya se migró y consolidó en `ded163ba` (`docs(ud3): migrate dataset lab to Pixi`). La retirada de sus metadatos Poetry se ha decidido tras validar el flujo reproducible de Pixi; quedan las pruebas funcionales con las API y en las plataformas objetivo.

## Continuación — 2026-07-25 (migración inicial de Lab1 a Pixi)

### Hecho

- Añadida la feature Pixi `ud3-datasets`, combinada en el entorno `ud3-datasets` con `default` y `ud3`.
- Añadidas `requests` y `python-dotenv` y una tarea `lab1-dataset` que ejecuta el módulo desde el directorio correcto, conservando los imports relativos.
- Unificadas las guías `CreacionDataset.md` y `CreacionDataset (1).md`; la segunda queda como redirección de compatibilidad.
- Eliminadas de estas guías las instrucciones operativas de Poetry y sustituidas por comandos Pixi reproducibles.
- Generado y validado `pixi.lock`; el entorno `ud3-datasets` instala e importa `requests`, `python-dotenv` y `pandas` correctamente en Linux.
- Consolidado y sincronizado en `ded163ba` (`docs(ud3): migrate dataset lab to Pixi`).

### Pendiente real

- Validar la tarea en Windows y macOS, incluida la activación de `PYTHONPATH`; Linux nativo ya ejecutó la tarea completa con las API reales.

### Siguiente paso recomendado

Cuando haya acceso a Windows o macOS, ejecutar `pixi install` y `pixi run --environment ud3-datasets lab1-dataset` con claves propias, comprobando el CSV resultante.

## Continuación — 2026-07-25 (retirada de Poetry en Lab1)

### Hecho

- Retirados `pyproject.toml` y `poetry.lock` de `Lab1/mi_dataset_peliculas/`: el laboratorio no se publica como paquete y Pixi ya aporta dependencias, lockfile y tarea de ejecución reproducible.
- Actualizadas la guía, el README y la rúbrica de datasets para usar Pixi como única ruta operativa y evaluar reproducibilidad, no una herramienta concreta de empaquetado.
- Comprobado `pixi lock --check` y eliminadas las referencias documentales activas a Poetry en Lab1 y su rúbrica.
- Ejecutada la tarea completa con claves reales de TMDB y OMDb en Linux: `pixi run --environment ud3-datasets lab1-dataset` finalizó correctamente y generó el dataset.

### Pendiente real

- Repetir la validación cuando haya equipos Windows y macOS disponibles; Linux nativo ya está comprobado con las API reales.

### Siguiente paso recomendado

Cuando haya acceso a Windows o macOS, ejecutar `pixi install` y `pixi run --environment ud3-datasets lab1-dataset` con claves propias, comprobando la activación de `PYTHONPATH` y el CSV resultante.

## Continuación — 2026-07-28 (P3 capstone: flujo anti-fuga)

### Hecho

- Reforzadas la guía y las plantillas de P3 para separar entrenamiento y test antes de todo transformador aprendido.
- Establecido `train_test_split(..., test_size=0.20, random_state=42, stratify=y)`, `ColumnTransformer` y `Pipeline` con imputación, codificación y escalado.
- Limitado `GridSearchCV(cv=5)` a `X_train` e `y_train`, reservando `X_test` para una única evaluación final con métricas y análisis de errores.
- Actualizadas las plantillas de alumnado y profesorado sin inventar resultados de ejecución.

### Pendiente real

- Ejecutar P3 con el dataset concreto antes de su uso en aula para comprobar que la selección de columnas, la variable objetivo y las versiones de dependencias encajan con los datos finales.

### Siguiente paso recomendado

Validar la plantilla P3 en ejecución con un dataset de películas disponible, sin alterar la regla de reservar el test hasta el final.

## Continuación — 2026-07-25 (matriz de plataformas Pixi)

### Decisión de diseño

- El prototipo Pixi debe contemplar cuatro familias de plataforma:
  - `linux-64`: Linux nativo y WSL2;
  - `win-64`: Windows nativo;
  - `osx-64`: macOS Intel;
  - `osx-arm64`: macOS Apple Silicon.
- WSL2 se tratará como Linux para Pixi, no como una quinta plataforma.
- Las dependencias GPU se mantendrán en features/targets específicos; no se instalarán en la base común.
- macOS y equipos Windows/Linux sin GPU deben conservar una ruta CPU funcional.

### Siguiente paso recomendado

Añadir al piloto de UD3 la matriz de plataformas y probar primero el laboratorio en Linux/WSL2 y Windows; después revisar macOS y la variante GPU por separado.


## Continuación — 2026-07-06 (seguimiento de curso)

### Hecho

- Creado `SEGUIMIENTO_CURSO_PIA.xlsx` como libro operativo de aula con hojas para:
  - seguimiento de impartición por unidad, bloque, estado, fechas, sesiones y observaciones;
  - catálogo de actividades detectadas en `03-practicas/` y `04-evaluacion/`;
  - registro de entregas, corrección, notas, pesos y nota ponderada por alumno;
  - resumen de medias y pendientes de corrección por alumno.
- Creada la guía `SEGUIMIENTO_CURSO_PIA.md` con el criterio de uso y mantenimiento.
- Añadida excepción en `.gitignore` para versionar `SEGUIMIENTO_CURSO_PIA.xlsx`, igual que la hoja de trazabilidad RA/CE.

### Queda pendiente

- Rellenar alumnado, grupos, pesos reales y fechas cuando comience el curso.
- Revisar el catálogo si se añaden, eliminan o renombran prácticas antes de usarlo en aula.

### Siguiente paso recomendado

Validar visualmente el libro en LibreOffice/Excel y ajustar pesos reales de las actividades evaluables antes de iniciar el seguimiento con alumnado.


## Continuación — 2026-07-06 (seguimiento por CE)

### Hecho

- Ajustado `SEGUIMIENTO_CURSO_PIA.xlsx` para que la práctica sea contenedor de evidencias y la calificación operativa se registre por CE:
  - añadida hoja `Registro_CE` para una fila por alumno, actividad y criterio de evaluación;
  - añadida hoja `Resumen_CE` para medias por alumno y CE;
  - añadida hoja `RA_CE` como referencia directa de RA/CE;
  - `Registro_Notas` queda como apoyo interno, no como fuente principal de calificación oficial.
- Actualizada `SEGUIMIENTO_CURSO_PIA.md` con el flujo recomendado: primero CE previstos por actividad, después notas por CE.
- Actualizada `TRAZABILIDAD_CALIFICACIONES_RA_CE.md` para aclarar que la propagación de nota global es una simplificación y que el seguimiento defendible por CE está en `Registro_CE`.

### Queda pendiente

- Revisar visualmente el libro y completar los CE previstos reales por actividad.
- Decidir pesos reales de CE cuando una práctica cubra varios criterios.

### Siguiente paso recomendado

Abrir el libro en LibreOffice/Excel y hacer una prueba con 2 alumnos ficticios y 2 actividades para comprobar que el flujo por CE resulta cómodo antes de meter datos reales.


## Continuación — 2026-07-06 (prueba CE ficticia)

### Hecho

- Añadida la hoja `Prueba_CE` a `SEGUIMIENTO_CURSO_PIA.xlsx` con 2 alumnos ficticios y 2 actividades:
  - una actividad reparte peso entre `RA2.c` y `RA2.e`;
  - otra actividad cubre `RA1.d`;
  - incluye fórmulas de nota ponderada, media por CE, suma ponderada y conteo de evidencias.
- Actualizada `SEGUIMIENTO_CURSO_PIA.md` para explicar que `Prueba_CE` es el ejemplo de comprobación antes de meter datos reales.

### Resultado de la prueba

- El modelo permite registrar una misma práctica como contenedor de varios CE.
- Las notas quedan consultables por alumno y CE, sin depender de una única nota global de tarea.

### Siguiente paso recomendado

Abrir visualmente la hoja `Prueba_CE` en LibreOffice/Excel y confirmar si el flujo resulta cómodo; después completar CE previstos y pesos reales en `Actividades`.


## Continuación — 2026-07-07 (revisión cobertura Real Decreto)

### Hecho

- Verificada la fuente normativa principal: Real Decreto 279/2021, BOE-A-2021-7686, módulo 5073 Programación de Inteligencia Artificial.
- Creada `REVISION_COBERTURA_REAL_DECRETO_PIA.md` con revisión específica de RA/CE, contenidos básicos y comparación secundaria con índices editoriales.
- Actualizada `TRAZABILIDAD_LEGAL_PIA.md` para enlazar la revisión detallada y dejar clara la fuente normativa.

### Resultado

- El curso queda cubierto frente a RA/CE, especialmente RA2.
- Los riesgos reales son documentales: RA1.b/c/f, RA3.d/e y RA4.a/b/d necesitan evidencias más explícitas.
- La comparación con libros queda como apoyo secundario; el criterio principal es el Real Decreto.

### Siguiente paso recomendado

Implementar las evidencias mínimas de blindaje: sección empresarial obligatoria en UD12/proyecto final, evidencia de convergencia-seguridad-decisión en UD7 y comparativa de lenguajes/formatos en UD1/UD2.


## Continuación — 2026-07-07 (RA1 lenguajes y formatos)

### Hecho

- Implementada la evidencia mínima de RA1.b/c/d/e/f detectada en la revisión del Real Decreto:
  - creada `01-fundamentos-python/04-evaluacion/comparativa-lenguajes-formatos-ia.md`;
  - enlazada desde `01-fundamentos-python/README.md`;
  - enlazada desde `01-fundamentos-python/01-teoria/README.md`;
  - documentada en `01-fundamentos-python/04-evaluacion/README.md`.
- Actualizadas `TRAZABILIDAD_LEGAL_PIA.md` y `REVISION_COBERTURA_REAL_DECRETO_PIA.md` para marcar RA1.b/c/f como cubiertos explícitamente.
- Añadida la nueva actividad a `SEGUIMIENTO_CURSO_PIA.xlsx` con CE previstos `RA1.b`, `RA1.c`, `RA1.d`, `RA1.e` y `RA1.f`.

### Queda pendiente

- UD12: añadir evidencia obligatoria de negocio, automatización, usuarios, recursos, riesgos y conveniencia del modelo.
- UD7: añadir evidencia de convergencia tecnológica, seguridad y toma de decisiones.

### Siguiente paso recomendado

Continuar mañana por UD12 o UD7; si se busca mayor impacto legal, empezar por UD12 porque concentra RA4.a/b/d y puede servir también para RA3.e.


## Cierre de sesión — 2026-07-07

### Estado guardado

- Revisión del Real Decreto realizada y subida.
- Evidencia RA1 de lenguajes y formatos implementada, validada y subida.
- Repositorio sincronizado con `origin/main` tras el último push.

### Pendientes para retomar

1. **UD12 / Proyecto integrado**: añadir evidencia obligatoria de negocio, automatización, usuarios/clientes, datos como activo, recursos, riesgos, alternativa descartada y conveniencia del modelo. Prioridad recomendada porque cubre RA4.a/b/d y ayuda a RA3.e.
2. **UD7 / Convergencia de herramientas**: añadir evidencia de convergencia tecnológica, seguridad en negocio y toma de decisiones estratégicas.
3. Revisar visualmente `SEGUIMIENTO_CURSO_PIA.xlsx`, especialmente `Prueba_CE`, en LibreOffice/Excel.
4. Probar ejecución completa de los `.Rmd` del itinerario R con paquetes concretos (`dplyr`, `ggplot2`, `tibble`, `lubridate`, `rmarkdown`, `knitr`).
5. Validar GIFT en Moodle cuando la plataforma esté disponible.

### Siguiente paso recomendado

Empezar por UD12: es el refuerzo con mayor valor legal y pedagógico pendiente.

## Historial previo (2026-06-27 a 2026-06-28; sustituido por el estado y pendientes posteriores)

**Fecha:** 2026-06-27

### Estado de la tarea

- Ya está creada la base de evaluación de UD1 y UD2 con `README.md`, `rubrica.md`, `cuestionario-base.gift` y `checklist-entrega.md`.
- `ESTADO_ACTUAL_Y_PENDIENTES.md` actualizado con el avance y con pendientes depurados.

### Siguientes pasos concretos

1. Rotar claves API expuestas.
2. Validar los GIFT actuales de UD1 y UD2 en Moodle cuando la plataforma vuelva a estar disponible.
3. Crear una tabla de decisión para ZIPs y material archivado real antes de publicar.
4. Revisar H5P históricos solo si se recupera material externo.

## Continuación — 2026-06-28 (tarde)

### Hecho hoy

- Revisados y decididos los 7 lotes de material archivado en `DECISIONES_MATERIAL_ARCHIVADO.md`:
  1. `NumPy-20251016.zip` → Conservar como histórico
  2. `snake-rl-*` → Canónica (`materiales_actualizado` + `completo_con_env`); resto histórico
  3. `office/` → Conservar como histórico (todo ya extraído a Markdown)
  4. `actividades-rl/` → Mantener como refuerzo opcional; referenciado desde `11-anexos/README.md`
  5. `teoria-html/` → Descartar (HTML desactualizados; contenido canónico en Markdown)
  6. `fundamentos-old/` → Mixto (descartados duplicados; conservados `.org` fuente y scripts únicos)
  7. `sem25-old/` → Mixto (descartados Polars y guía; conservados cuDF y comparativa como históricos; unificadas soluciones en SOLUCIONES_TESTS)
- Renombradas las guías antiguas de UD9 y UD8 a nombres basados en bloques.
- Eliminados HTML duplicados en UD3 (teoria-html) y UD5 (teoría).
- Ejecutada la limpieza física de archivos marcados para descartar.
- Verificado que Lab3 de UD3 ya existe y está completo.
- Confirmado que no quedan ficheros `.h5p` en el repositorio.
- Los GIFT de UD1 y UD2 están corregidos y listos para importar a Moodle.
- **Revisión curricular completa de UD3 a UD12:**
  - ✅ UD3 (ML): completa
  - ✅ UD4 (DL): completa (rúbricas embedidas en labs)
  - ✅ UD5 (Cloud/MLOps): completa; eliminados HTML duplicados
  - ✅ UD6 (LLM/Agentes): completa
  - ✅ UD7 (Convergencia): archivada
  - ✅ **UD8 (Visión/XAI): teoría creada desde cero** (índice + 3 docs: segmentación, tracking, XAI) + recursos + guías renombradas
  - ✅ **UD9 (GPU): notebooks reubicados a ejemplos + GIFT creado**
  - ✅ **UD10 (Series Temp.): GIFT creado**
  - ✅ UD11 (Anexos): ok
  - ✅ UD12 (Proy. Integrado): ok

### Queda por hacer

- **Rotar claves API**: OpenAI, Hopsworks y PageIndex completadas.
- **Validar GIFT en Moodle** — aplazado hasta que termine el mantenimiento de Moodle.
- **Revisión transversal**: verificar que todas las tareas/prácticas tengan fichero de entrega con formato, evidencias requeridas y referencia a la rúbrica.

### Siguiente paso recomendado

Revisión transversal de fichas de entrega, rúbricas y evidencias en todas las unidades.

## Continuación — 2026-06-29 (mañana)

### Hecho hoy

- Auditoría transversal completa de todas las unidades (01-12, 99-sensible).
- Identificadas carencias críticas en UD6, UD8 y UD10 (sin rúbricas ni instrucciones de entrega).
- UD4 tiene rúbricas pero en laboratorios, no en `04-evaluacion/`.
- Solo UD1 y UD2 tienen `04-evaluacion/` completo (README + checklist + rúbrica + GIFT).
- Resultados detallados documentados en el plan de trabajo de la sesión.

### Queda por hacer (priorizado)

1. **UD8 (Visión/XAI)**: crear evaluación y rúbricas
2. **UD10 (Series Temporales)**: crear enunciados, rúbricas e instrucciones de entrega
3. UD4: extraer rúbricas a `04-evaluacion/` + GIFT
4. Añadir `04-evaluacion/README.md` a unidades 03-12
5. Unificar checklists en unidades distribuidas
6. Rotar claves API + validar GIFT en Moodle (usuario)

### Siguiente paso

Continuar por UD8: crear evaluación y rúbricas.

## Continuación — 2026-06-29 (UD6)

### Hecho

- Creada la evaluación de UD6 en `06-llm-agentes/04-evaluacion/`:
  - `README.md`
  - `rubrica.md`
  - `checklist-entrega.md`
- La rúbrica queda sobre 10 puntos y cubre funcionamiento, reproducibilidad, prompts/pipeline, RAG/agentes, serving/API/interfaz, trazabilidad, documentación y seguridad.
- Los cuestionarios GIFT existentes se mantienen como evaluación conceptual/complementaria.
- MCP queda tratado como contenido integrado y el refuerzo MCP sigue siendo opcional, no dependencia obligatoria.

### Siguiente paso

Crear evaluación y rúbricas de UD8.

## Registro breve de decisiones

- **Estructura de unidades:** se adopta una organización numerada con nombres descriptivos.
- **UD7:** queda completada, verificada y archivada; no se reabre salvo revisión puntual.
- **F6 de UD7:** se define como LlamaIndex con indexación jerárquica, caso ParkingCorp y CrewAI; no como RAG plano con ChromaDB.
- **Orquestación:** Prefect es la referencia principal; Airflow queda como comparación contextual.
- **Proyecto integrado:** se articula mediante mini-proyectos y proyecto final libre, progresivo, con al menos dos fuentes de datos.
- **Uso de IA y equipos:** se añaden plantillas transversales para declaración de uso de IA, normas de equipo, coevaluación y entregas.
- **Seguridad:** los ficheros sensibles se concentran en `99-sensible/` y están excluidos de Git; queda pendiente rotar las claves API extraídas.
- **MCP en UD6:** MCP queda como contenido activo integrado, no como bloque obligatorio independiente; el refuerzo se mantiene como opcional y el material antiguo como histórico.
- **Evaluación UD1/UD2:** el pendiente ya no es importar histórico, sino validar en Moodle los GIFT actuales.
- **UD8 (Visión/XAI):** teoría desarrollada desde cero (índice + segmentación, tracking, XAI). Evaluación completada 2026-07-01.

## Continuación — 2026-07-01

### Hecho hoy

- Creada la evaluación completa de UD8 en `08-vision-xai/04-evaluacion/`:
  - `README.md`: descripción de qué se evalúa, evidencias esperadas y relación con notebooks 78-86.
  - `rubrica.md`: rúbrica sobre 10 puntos con 5 criterios (funcionamiento, métricas, visualizaciones, análisis, documentación). Adaptable a entregas parciales de uno o dos bloques.
  - `checklist-entrega.md`: checklist con evidencias mínimas por bloque (segmentación, tracking, XAI).
  - `cuestionario-vision-xai.gift`: 18 preguntas GIFT repartidas en 3 bloques (segmentación 1-6, tracking 7-12, XAI 13-18).

### Siguiente paso

Crear evaluación y rúbricas de UD10 (Series Temporales).

## Continuación — 2026-07-01 (UD10)

### Hecho

- Creada la evaluación de UD10 en `10-series-temporales/04-evaluacion/`:
  - `README.md`: descripción de qué se evalúa, fases del proyecto (Retail, Energía, Torneo) y relación con notebooks 01-10.
  - `rubrica.md`: rúbrica sobre 10 puntos con 7 criterios (fusión/preprocesado, partición temporal/data leakage, baseline+métricas, modelo avanzado, tabla comparativa del Torneo, análisis, documentación).
  - `checklist-entrega.md`: checklist con evidencias mínimas por fase y comprobaciones específicas de series temporales (escaladores, fuga temporal, partición).
  - El `cuestionario_series_temporales.gift` ya existía y se mantiene.

### Siguiente paso

UD4 (DL): extraer rúbricas embedidas en labs a `04-evaluacion/` + crear GIFT.

## Continuación — 2026-07-01 (UD4)

### Hecho

- Creada la evaluación de UD4 en `04-deep-learning/04-evaluacion/`:
  - `README.md`: descripción de los 3 labs con pesos (Lab1 25 %, Lab2 30 %, Lab3 45 %) y qué se evalúa en cada uno.
  - `rubrica.md`: rúbrica consolidada sobre 10 pts con criterios detallados para cada lab en el formato estándar del curso (4 niveles).
  - `checklist-entrega.md`: checklist común + sección específica por cada lab.
  - `cuestionario-deep-learning.gift`: 18 preguntas GIFT en 4 bloques (fundamentos, backpropagation, frameworks/práctica, arquitecturas avanzadas).
- Las rúbricas originales en los labs se mantienen intactas como referencia detallada.

### Siguiente paso

Añadir `04-evaluacion/README.md` a las unidades que aún no lo tienen (03-12).

## Continuación — 2026-07-01 (READMEs evaluación)

### Hecho

- Creado `04-evaluacion/README.md` en las 6 unidades que faltaban:
  - **UD3 (ML)**: inventario de rúbricas e instrumentos existentes (cuestionario Bank Marketing, rúbricas Labs + capstone).
  - **UD5 (Cloud/MLOps)**: orientación a los 2 GIFT y las prácticas de tarea comparativa y AWS.
  - **UD7 (Convergencia)**: descripción de los 3 instrumentos ya existentes (criterios, rúbrica proyecto, GIFT).
  - **UD9 (GPU)**: orientación al GIFT existente y a las prácticas Sem29; evidencias esperadas.
  - **UD11 (Anexos)**: aclaración del carácter no obligatorio; referencia a la actividad RL opcional con rúbrica en `90-archivo/actividades-rl/`.
  - **UD12 (Proyecto integrado)**: enlace a los documentos de evaluación ya existentes en `01-teoria/` (evaluacion.md, checkpoints, guía).

### Siguiente paso

Unificar checklists de entrega en unidades distribuidas (UD3, UD4, UD5).

## Continuación — 2026-07-01 (checklists)

### Hecho

- Creado `04-evaluacion/checklist-entrega.md` en UD3 (ML): secciones para Labs 1-3 (dataset), Midterm Capstone (películas) y Tarea Bank Marketing.

## Continuación — 2026-07-05 (UD4 saneamiento)

### Hecho

- Cerrado el residuo de `04-deep-learning/01-teoria/01-redes-neuronales-genericas/modelado-avanzado-docs/`.
- La carpeta antigua queda vacía/eliminada del flujo activo.
- RNN/LSTM se conserva en UD4 sólo como introducción conceptual:
  - `04-deep-learning/01-teoria/01-fundamentos-redes-neuronales/Parte-II-RedesEspecializadas/RedesRecurrentes_y_LSTM_intro.md`
- El desarrollo largo y las fuentes antiguas se conservan como archivo histórico versionable:
  - `04-deep-learning/90-archivo/modelado-avanzado-docs/`
- Se añadió una excepción estrecha en `.gitignore` para que ese archivo histórico no quede ignorado por las reglas globales de `90-archivo/`, `*.pdf` y `*.zip`.
- Eliminado el backup temporal `002-Underfit-Overfit_BiasVariance.md~`.

### Estado posterior de UD4

- [x] Recursos de UD4 revisados el 2026-07-06: `blackfriday/`, `modelado-entornos/` y `captura.mp4`.
- [x] Evaluación UD4 revisada el 2026-07-06: GIFT alineado con Deep Learning base, sin preguntas canónicas de visión/NLP/Transformers.
- [x] Cambios consolidados en commits temáticos.
- Creado `04-evaluacion/checklist-entrega.md` en UD5 (Cloud/MLOps): secciones para tarea comparativa cloud (individual + grupal) y tarea AWS.
- Actualizado `04-evaluacion/checklist-entrega.md` en UD4 (DL): añadida sección de tareas de visión (CNN mini-tareas + Chihuahua/Transfer Learning).

### Estado final de las mejoras opcionales

Todas las mejoras opcionales del plan original están completadas. El repositorio queda listo para el curso 2026-2027 salvo las dos acciones de usuario pendientes:

1. **Rotación de claves API completada** — OpenAI, Hopsworks y PageIndex.
2. **Validar GIFT en Moodle** — aplazado hasta que termine el mantenimiento de Moodle.

## Continuación — 2026-07-02 (corte para retomar)

### Hecho hoy

- **UD4**: iniciada reorganización estructural de teoría para evitar unidad monolítica:
  - `01-teoria/01-redes-neuronales-genericas/`
  - `01-teoria/02-redes-neuronales-vision/`
  - `01-teoria/03-redes-neuronales-nlp/`
  - Ya movidos los bloques previos (`fundamentos-docs`, `frameworks-docs`, `modelado-avanzado-docs`, `vision-teoria`, `nlp-docs`, `nlp-libros`) a la nueva estructura.
- **UD9**: normalización de numeración en ejemplos y prácticas:
  - `02-ejemplos/`: renumerado continuo (01..06) con sus variantes `_SOLUCIONES` y `_SOLUCIONES_TESTS`.
  - `03-practicas/`: renumerado `102/103/104` a `01/02/03` y sincronizadas soluciones en `99-profesor/soluciones-practicas/`.
  - Renombrada guía de ejemplos a `02-ejemplos/00-guia-ejemplos.md`.

### Pendiente inmediato (mañana) — histórico

Este bloque queda **resuelto**. Ver estado actualizado en:

- `Continuación — 2026-07-02 (actualización de ejecución)`

### Pendientes de usuario (se mantienen)

- [x] Rotación de claves API completada.
- [~] Validar GIFT en Moodle y ajustar pesos/retroalimentación cuando Moodle vuelva a estar disponible.

## Continuación — 2026-07-02 (actualización de ejecución)

### Estado del pendiente inmediato anterior

- [x] **UD9**: ajustadas referencias textuales residuales a numeración antigua en `README.md` y en `docs/09-gpu-avanzado/README.md` (ejemplos `90..101` -> `01..06`).
- [x] **UD9**: verificación final de coherencia de enlaces y numeración tras renombrados en ejemplos/prácticas.
- [x] **UD4**: actualizados `04-deep-learning/README.md` y `04-deep-learning/01-teoria/README.md` para reflejar la nueva estructura por bloques.
- [x] **UD4**: comprobado que no quedan artefactos `.html`/`.pdf` en `04-deep-learning/01-teoria/` para limpieza inmediata.
- [x] **Normalización transversal**: aplicada en unidades activas (`UD1`, `UD2`, `UD6`, `UD8`, `UD9`) y sus copias en `docs/`, eliminando referencias de semana en títulos/READMEs donde no era material histórico estricto.

### Hecho hoy (detalle)

- **UD4**
  - Reescritos los índices principales para la estructura:
    - `01-redes-neuronales-genericas/`
    - `02-redes-neuronales-vision/`
    - `03-redes-neuronales-nlp/`
  - Actualizada la sección de evaluación (ya consolidada en `04-evaluacion/`).
- **UD9**
  - Sincronizada la tabla de ejemplos con los notebooks renumerados (`01_...` a `06_...`) en raíz y `docs/`.
- **Barrido transversal**
  - Normalizados encabezados y descriptores en guías activas de UD1, UD2, UD8 y UD9.
  - Normalizados textos visibles en el bloque legado de UD6 (`serving-orquestacion`) sin renombrar ficheros históricos.
  - Actualizadas también las copias espejo de `docs/` en cada caso.

### Queda por hacer (operativo)

1. **Pendientes de usuario (sin cambios)**
   - Validación final de cuestionarios GIFT en Moodle, aplazada por mantenimiento de la plataforma.

## Continuación — 2026-07-02 (normalización sin semanas)

### Estado

- [x] **TERMINADO**.

### Hecho

- Eliminada la nomenclatura `semana` de rutas/ficheros activos, guías visibles y referencias internas de las unidades activas.
- Renombradas guías de UD1, UD2, UD4/NLP, UD6 y paquetes ZIP activos de UD8 a nombres por bloque, tema o fase.
- Renombrado `06-llm-agentes/03-practicas/serving-orquestacion/` y sus guías internas a nombres sin calendario.
- Normalizada la guía extensa de UD2 a lenguaje de bloques en lugar de semanas.
- Verificado que no quedan ocurrencias de `semana`/`Semana` en nombres ni textos activos, excluyendo datos reales, archivos históricos y `site/` generado.

### Detalle de cambios realizados

- **UD1**
  - `01-guia-semana-1-python-basico.md` → `01-guia-python-basico.md`
  - `05-guia-semana-2-numpy-jax.md` → `05-guia-numpy-jax.md`
  - Actualizadas referencias en `01-fundamentos-python/01-teoria/README.md`.
- **UD2**
  - `16-guia-semana3.md` → `16-guia-pandas-visualizacion.md`
  - `17-guia-semana4.md` → `17-guia-visualizacion-avanzada.md`
  - `18-guia-semana5.md` → `18-guia-polars-duckdb.md`
  - `19-guia-semanas-5-6-7.md` → `19-guia-pandas-polars-visualizacion.md`
  - `12_semana3_eda.ipynb` → `12_eda_guiado.ipynb`
  - `semana4_fig.png` → `visualizacion_fig.png`
  - Actualizadas referencias y textos visibles en teoría, ejemplos y materiales de profesor.
- **UD3**
  - Renombradas actividades heredadas de UD2 para quitar `Semana7` del nombre.
- **UD4**
  - `003-spacy-guia-semana.md` → `003-spacy-guia.md`
  - Actualizada la referencia desde el README de ejemplos spaCy.
- **UD6**
  - `03-practicas/semana27-serving-orquestacion/` → `03-practicas/serving-orquestacion/`
  - `Semana27_Guia.md` → `00-guia-serving-orquestacion.md`
  - `Semana27_Fase1_Guia.md` → `guia-fase1.md`
  - `Semana27_Fase2_Guia.md` → `guia-fase2.md`
  - Actualizadas referencias internas, README y nombres de experimentos/notas visibles.
- **UD8**
  - Renombrados paquetes ZIP activos de ejemplos y prácticas a nombres por rango de temas (`tema78-80`, `tema81-83`, `tema84-86`).
- **Estado del proyecto**
  - Actualizado este fichero para dejar la normalización marcada como terminada.

### Queda por hacer

- Validación final de cuestionarios GIFT en Moodle, aplazada por mantenimiento de la plataforma.

## Continuación — 2026-07-02 (cierre operativo)

### Estado

- [x] **CURSO CERRADO OPERATIVAMENTE EN EL REPOSITORIO**.

### Hecho

- Rotación de claves API completada: OpenAI, Hopsworks y PageIndex.
- La validación GIFT queda aplazada porque Moodle está en mantenimiento tras el cierre del curso.
- Este aplazamiento no bloquea el cierre operativo del repositorio; queda como tarea externa para cuando Moodle vuelva a estar disponible.

### Único recordatorio futuro

- Importar los GIFT en Moodle cuando la plataforma vuelva a estar disponible y ajustar pesos/retroalimentación si hiciera falta.

## Continuación — 2026-07-02 (política de uso de IA)

### Estado

- [x] **AÑADIDO AL REPOSITORIO**.

### Hecho

- Creada la política transversal `plantillas/uso-ia/politica_uso_ia_pia.md`.
- Vinculada la política con `plantillas/uso-ia/plantilla_declaracion_uso_ia.md`.
- Añadido el uso de IA con trazabilidad, verificación y defensa al proyecto integrado:
  - `12-proyecto-integrado/01-teoria/proyecto.md`
  - `12-proyecto-integrado/01-teoria/evaluacion.md`
  - `12-proyecto-integrado/04-evaluacion/README.md`
- Añadida sección común de uso de IA en los checklists de entrega de las unidades con evaluación activa.
- Añadidos enlaces desde `README.md` y `00-planificación/README.md`.

### Criterio adoptado

En PIA el uso de IA está permitido como herramienta profesional de apoyo, especialmente en proyectos complejos, pero debe dejar trazabilidad suficiente: herramientas usadas, prompts o instrucciones relevantes, decisiones propias, cambios realizados, verificación y defensa oral.

La IA no se trata como atajo ni como trampa automática; se evalúa el producto, el proceso y la capacidad del alumnado para explicar y verificar lo entregado.

## Continuación — 2026-07-05 (reapertura UD4)

### Hecho

- Reabierta UD4 porque concentraba demasiado material de deep learning, visión, NLP, series temporales y proyectos tabulares.
- Creada y mantenida la tabla viva de reorganización en `04-deep-learning/00-pendientes-revision.md`.
- Creado el registro de movimientos en `04-deep-learning/00-decisiones-reorganizacion.md`.
- Separado material de visión hacia UD8, NLP/Transformers hacia UD6 y series temporales hacia UD10.
- Eliminados HTML generados duplicados tras recuperar el Markdown origen de Underfit/Overfit.
- Reorganizada la teoría interna de UD4 en fundamentos, frameworks y métricas/evaluación.
- Revisado y separado `used-cars`:
  - Keras/PyTorch a UD4 como DL tabular.
  - PyCaret/AutoML a UD3.
  - `layersReuse` y recurso de imagen a UD8.
- Revisado y limpiado `boston-housing`:
  - Se mantiene en UD4 como regresión tabular con redes neuronales.
  - Archivado notebook incorrecto Iris/clasificación.
  - Añadido README y corregidas rutas de scripts.
  - Versionado explícito `data/housing.csv` por ser pequeño y necesario para reproducibilidad.
- Revisado y movido `house-prices-kaggle`:
  - Núcleo EDA/pipelines/ML tabular a UD3.
  - Material R y datasets Wine/Cacao reubicados en UD2.
  - Material histórico no activo llevado a archivo.
- Creada trazabilidad legal y hoja de cálculo para calificaciones RA/CE.

### Decisiones docentes

- `euromillones` se conserva como actividad crítica: demuestra límites de ML ante procesos sin patrón y relaciones espurias.
- Los `.org` no se eliminan automáticamente: pueden ser fuentes originales.
- LSTM/RNN debe tener introducción en UD4, continuidad en NLP y cierre/aplicación en series temporales.
- PyCaret/AutoML pertenece a UD3, no a deep learning puro.
- R queda resuelto como itinerario opcional ampliado en UD2 para análisis estadístico, visualización y EDA; queda pendiente sólo probar ejecución completa con paquetes concretos (`dplyr`, `ggplot2`, `tibble`, `lubridate`, `rmarkdown`, `knitr`) antes de aula.

### Pendientes

1. [x] Recursos UD4 revisados: `blackfriday/`, `modelado-entornos/` y `captura.mp4`.
2. [x] Evaluación UD4 revisada: `rubrica.md`, `cuestionario-deep-learning.gift` y `checklist-entrega.md`.
   - `checklist-entrega.md`.
3. Valorar ampliación de R en UD2, especialmente análisis estadístico y visualizaciones de EDA.
4. Hacer revisión final de `git status`, rutas vacías, ignorados y build antes de cerrar commit.

## Continuación — 2026-07-05 (UD4 `euromillones`)

### Hecho

- `euromillones/` queda conservado en UD4 como actividad crítica sobre límites de ML, no como promesa predictiva.
- Añadido `04-deep-learning/03-practicas/modelado-proyectos/euromillones/README.md`.
- Confirmado que los CSV locales de Euromillones están ignorados por Git; si se usan, deben distribuirse por Moodle/fuente controlada.
- La actividad queda fuera del itinerario canónico salvo que el profesorado quiera trabajar explícitamente pensamiento crítico sobre ML.

### Siguiente paso recomendado

Revisar `used-cars-dl-tabular/` y después `boston-housing/` para cerrar los proyectos prácticos de UD4 antes de tocar evaluación.

## Continuación — 2026-07-05 (regla operativa)

### Hecho

- Creado `AGENTS.md` en la raíz del repositorio.
- Añadida regla obligatoria: después de cualquier cambio significativo, decisión, limpieza, movimiento de material o cierre parcial, hay que actualizar `ESTADO_ACTUAL_Y_PENDIENTES.md` en el mismo turno.
- Añadida regla para subagentes: deben actualizar la hoja de ruta o devolver el bloque exacto que haya que incorporar.

### Motivo

Evitar que el estado real del saneamiento y los pendientes quede desfasado respecto al trabajo realizado.

## Continuación — 2026-07-05 (`used-cars-dl-tabular`)

### Hecho

- Auditada la carpeta `04-deep-learning/03-practicas/modelado-proyectos/used-cars-dl-tabular/` sin ejecutar notebooks pesados.
- Revisados los tres notebooks incluidos:
  - `keras_notebook2.ipynb`: se mantiene como ejemplo principal Keras de regresión tabular.
  - `tf_keras_notebook.ipynb`: se mantiene como variante avanzada/incompleta por PyArrow/Vaex/Parquet y bloque DEAP.
  - `pytorch_notebook.ipynb`: queda identificado como pendiente de refactor porque importa PyTorch pero conserva flujo Keras.
- Reescrito el `README.md` del proyecto con objetivo docente, datos no versionados, notebooks, prerequisitos, criterios de evaluación honesta y advertencias de no versionar datasets/`mlruns`/modelos.
- Actualizados `04-deep-learning/00-decisiones-reorganizacion.md` y `04-deep-learning/00-pendientes-revision.md` con la decisión y la deuda técnica concreta.

### Decisión

`used-cars-dl-tabular` se mantiene en UD4 como práctica de regresión tabular con redes neuronales, pero queda cerrado sólo a nivel documental. No se considera cerrado como práctica ejecutable completa hasta refactorizar o retirar la falsa variante PyTorch y preparar una muestra de datos reproducible.

### Queda pendiente

- Refactorizar `pytorch_notebook.ipynb` si se quiere una práctica PyTorch real, o renombrarlo/archivarlo.
- Decidir si `tf_keras_notebook.ipynb` se usa como variante avanzada de profesor o se simplifica.
- Preparar dataset reducido o instrucciones controladas de descarga si se convierte en tarea evaluable.
- Siguiente foco recomendado en UD4: revisar recursos (`blackfriday/`, `modelado-entornos/`, `captura.mp4`) antes de tocar evaluación.

## Continuación — 2026-07-06 (`boston-housing`)

### Hecho

- Auditada la carpeta `04-deep-learning/03-practicas/modelado-proyectos/boston-housing/` sin instalar dependencias ni ejecutar entrenamiento pesado.
- Confirmado que `data/housing.csv` es pequeño (~49 KB, 506 filas) y está permitido por excepción explícita en `.gitignore` pese a las reglas globales `*.csv` y `data/`.
- Confirmado que los cuatro scripts (`Keras`, `Pytorch`, `SciKeras`, `SciPytorch`) cargan el dataset con ruta relativa robusta basada en `Path(__file__)`.
- Reescrito el `README.md` del proyecto con objetivo docente, scripts incluidos, dataset versionado, métricas esperadas, limitaciones éticas de Boston Housing y deuda técnica.
- Actualizados `04-deep-learning/00-decisiones-reorganizacion.md` y `04-deep-learning/00-pendientes-revision.md` con el cierre documental y los pendientes metodológicos.

### Decisión

`boston-housing` se mantiene en UD4 como práctica de regresión tabular con redes neuronales. El saneamiento documental queda cerrado, pero no se considera práctica evaluable canónica hasta corregir baseline, escalado antes del split, métricas en unidades originales y tratamiento ético del dataset.

### Queda pendiente

- Si se usa con alumnado, preparar una versión limpia de los scripts: baseline, split antes de escalado, MAE/RMSE/R² en unidades originales y reflexión ética.
- Continuar el saneamiento de UD4 por recursos pendientes: `blackfriday/`, `modelado-entornos/` y `captura.mp4`.
- Después, revisar evaluación UD4 (`rubrica.md`, `cuestionario-deep-learning.gift`, `checklist-entrega.md`).

## Cierre de sesión — 2026-07-06

### Hecho en esta sesión

- Añadido `AGENTS.md` en la raíz con la regla operativa de actualizar esta hoja de ruta tras cada cambio significativo.
- Cerrado documentalmente `used-cars-dl-tabular/`:
  - se mantiene en UD4 como regresión tabular con redes neuronales;
  - `keras_notebook2.ipynb` queda como ejemplo principal;
  - `tf_keras_notebook.ipynb` queda como variante avanzada/incompleta;
  - `pytorch_notebook.ipynb` queda como deuda técnica explícita.
- Cerrado documentalmente `boston-housing/`:
  - se mantiene en UD4 como regresión tabular con redes neuronales;
  - `housing.csv` queda como dataset pequeño versionable;
  - se documentan las limitaciones éticas y metodológicas del dataset;
  - queda deuda técnica si se convierte en práctica evaluable.

### Estado Git al cierre

- `236` borrados.
- `12` modificados.
- `30` nuevos sin trackear.
- No se ha hecho commit.
- `ESTADO_ACTUAL_Y_PENDIENTES.md` está ignorado por Git y no aparece en `git status`.

### Queda por hacer mañana

1. Revisar recursos UD4:
   - `04-deep-learning/05-recursos/modelado-datos/blackfriday/`
   - `04-deep-learning/05-recursos/modelado-entornos/`
   - `04-deep-learning/05-recursos/captura.mp4`
2. Revisar evaluación UD4:
   - `04-deep-learning/04-evaluacion/rubrica.md`
   - `04-deep-learning/04-evaluacion/cuestionario-deep-learning.gift`
   - `04-deep-learning/04-evaluacion/checklist-entrega.md`
3. Valorar ampliación opcional de R en UD2.
4. Hacer revisión final de rutas vacías, ignorados, `git status` y build antes de preparar commit.

### Siguiente paso recomendado

Empezar por los recursos UD4, primero `blackfriday/`, porque define si todavía queda material práctico de regresión con redes neuronales que deba enlazarse desde la evaluación.

## Continuación — 2026-07-06 (commits temáticos)

### Hecho

- Consolidados los cambios pendientes en 3 commits temáticos:
  - `d9b615a4` — `chore(repo): add workflow and traceability artifacts`
  - `b10d8149` — `refactor(ud4): split applied deep learning materials`
  - `12929f21` — `refactor(ud4): reorganize tabular project materials`
- Corregido whitespace final en `04-deep-learning/90-archivo/fundamentos-old/Codigo/activationFunctions.py` antes de commitear el archivo histórico.
- Verificado `git status --short`: sin cambios pendientes versionados tras los commits.

### Siguiente paso recomendado

Continuar con la revisión de recursos UD4, empezando por `04-deep-learning/05-recursos/modelado-datos/blackfriday/`, y después revisar `modelado-entornos/` y `captura.mp4` antes de ajustar la evaluación UD4.

## Continuación — 2026-07-06 (recursos UD4)

### Hecho

- Revisado `04-deep-learning/05-recursos/modelado-datos/blackfriday/`:
  - contiene `blkfri_train.csv` (~25 MB) y `blkfri_test.csv` (~9,6 MB), ambos ignorados por Git por la regla global `*.csv`;
  - no hay práctica activa que lo enlace actualmente;
  - se añade `README.md` y queda como recurso local opcional de regresión tabular, no como práctica evaluable canónica.
- Revisado `04-deep-learning/05-recursos/modelado-entornos/`:
  - se mantiene como colección de plantillas docentes de entorno;
  - se añade `README.md`;
  - se corrige activación de conda en scripts, `set -euo pipefail`, comillas en `keras>=3.0` y canal `nvidia` en `environment.yml`.
- Revisado `04-deep-learning/05-recursos/captura.mp4`:
  - no tiene referencias activas;
  - se mueve a `04-deep-learning/90-archivo/recursos/captura.mp4` como archivo local ignorado, no versionado.

### Decisión

Los recursos UD4 quedan saneados a nivel documental. No se enlaza `blackfriday` ni `captura.mp4` desde la evaluación. Los entornos quedan como apoyo, no como contrato de instalación obligatorio.

### Siguiente paso recomendado

Revisar evaluación UD4: `04-evaluacion/rubrica.md`, `cuestionario-deep-learning.gift` y `checklist-entrega.md`, para asegurar que ya no evalúan visión/NLP/transformers y que encajan con Deep Learning base.

## Continuación — 2026-07-06 (evaluación UD4)

### Hecho

- Revisada `04-deep-learning/04-evaluacion/rubrica.md`: ya está centrada en los tres laboratorios base de UD4 y no requiere cambios.
- Revisado `04-deep-learning/04-evaluacion/checklist-entrega.md`: mantiene una nota explícita de frontera para derivar visión/NLP a UD8/UD6; no evalúa esos bloques como UD4.
- Ajustado `04-deep-learning/04-evaluacion/cuestionario-deep-learning.gift`:
  - se retiran preguntas canónicas sobre CNN/Transformer;
  - el bloque final queda centrado en generalización, RNN/LSTM como arquitectura puente, early stopping y frontera de decisión.
- Actualizado `04-deep-learning/04-evaluacion/README.md` para describir el GIFT como fundamentos, backpropagation, frameworks, regularización y arquitecturas puente.
- Actualizado `04-deep-learning/00-pendientes-revision.md` con la revisión de evaluación.

### Decisión

La evaluación canónica de UD4 queda alineada con Deep Learning base. Visión aplicada y NLP/Transformers quedan sólo como frontera documentada y se evalúan desde UD8 y UD6 respectivamente.

### Siguiente paso recomendado

Hacer revisión final de rutas vacías, ignorados, `git status` y `mkdocs build --strict` antes de cerrar el saneamiento de UD4 con commit final si procede.

## Continuación — 2026-07-06 (cierre técnico UD4)

### Verificación realizada

- `mkdocs build --strict` ejecutado correctamente; documentación generada sin errores bloqueantes.
- Revisadas rutas vacías en UD4/UD6/UD8/UD10 y eliminados directorios residuales vacíos.
- Verificado `git status --short`: limpio tras los commits realizados.
- Verificados ignorados relevantes:
  - `04-deep-learning/05-recursos/modelado-datos/blackfriday/*.csv` sigue ignorado por `*.csv`.
  - `04-deep-learning/90-archivo/recursos/captura.mp4` sigue ignorado por `*.mp4`.

### Estado

El saneamiento estructural de UD4 queda cerrado a nivel operativo: teoría separada, recursos revisados, evaluación alineada y build estricto validado.

### Pendiente no bloqueante

- [x] Valorar y reforzar ampliación opcional de R en UD2: resuelto el 2026-07-06 con itinerario R/Titanic ampliado, entrega y rúbrica. Queda sólo probar ejecución completa con paquetes concretos (`dplyr`, `ggplot2`, `tibble`, `lubridate`, `rmarkdown`, `knitr`).
- Decidir en otro momento si alguna práctica UD4 (`used-cars-dl-tabular`, `boston-housing`, `blackfriday`) se convierte en tarea evaluable plenamente reproducible.

## Continuación — 2026-07-06 (UD2 R opcional)

### Hecho

- Revisado el material R existente en UD2.
- Confirmado que ya había un bloque activo en `02-tratamiento-datos/03-practicas/r_exercises_titanic_with_tests/` con ejercicios `.Rmd` para alumnado y material de profesor en `99-profesor/practicas/`.
- Añadido `README.md` al itinerario R/Titanic para dejar clara la decisión docente.
- Actualizados los README de UD2, teoría y evaluación para presentar R como itinerario opcional Pandas ↔ dplyr.
- Actualizados los registros de UD4 que mantenían R como pendiente transversal.

### Decisión

R se conserva como **itinerario opcional de ampliación** para análisis estadístico, visualización y EDA, centrado en Titanic y comparación Pandas ↔ dplyr. No sustituye el eje obligatorio de UD2: Python, Pandas, Matplotlib y Seaborn.

### Estado

El pendiente de valorar ampliación de R en UD2 queda resuelto documentalmente.

### Siguiente paso recomendado

Validar con `mkdocs build --strict` y hacer commit temático de la decisión UD2/R.


## Continuación — 2026-07-06 (diagnóstico de suficiencia R)

### Hecho

- Revisado el contenido real de los `.Rmd` activos del itinerario R/Titanic.
- Detectado que el material actual sirve como primer contacto, pero no como suficiencia profesional básica.
- Creado `02-tratamiento-datos/00-r-itinerario-laboral.md` con diagnóstico, brechas y ampliación mínima propuesta.
- Actualizado el README del itinerario R para no presentarlo como suficiente si el objetivo es empleabilidad con R.

### Decisión

R se mantiene como itinerario opcional, pero debe reforzarse si queremos que el alumnado pueda defenderse en un entorno laboral donde se use R/tidyverse.

### Siguiente paso recomendado

Implementar la ampliación mínima del itinerario R: transformación con `mutate`, agrupaciones, joins, `ggplot2`, mini-EDA completo y comparativa Pandas ↔ dplyr.

## Continuación — 2026-07-06 (ampliación mínima R UD2)

### Hecho

- Reforzado el itinerario R activo en `02-tratamiento-datos/03-practicas/r_exercises_titanic_with_tests/`.
- Rehechos los `.Rmd` de alumno para cubrir:
  - carga e inspección de datos;
  - selección, filtrado y ordenación;
  - `mutate`, `group_by` y `summarise`;
  - `left_join` con tabla auxiliar;
  - fechas con `lubridate`;
  - visualización con `ggplot2`;
  - mini-EDA con conclusiones.
- Añadidos:
  - `00_instalacion_y_entorno_R.md`;
  - `06_comparativa_pandas_dplyr.md`.
- Actualizado `02-tratamiento-datos/00-r-itinerario-laboral.md` para reflejar que la ampliación mínima ya está aplicada.

### Verificación

- `mkdocs build --strict` ejecutado correctamente.
- Sintaxis de chunks R validada con `Rscript parse(...)`.
- La ejecución completa de los `.Rmd` queda validada el 2026-07-07 tras eliminar la dependencia de `tidyverse` y `readr`.

### Estado

R queda ahora como itinerario opcional con suficiencia operativa básica razonable para defenderse en un contexto donde se use R para datos; los `.Rmd` activos renderizan correctamente con paquetes concretos.


## Continuación — 2026-07-06 (R UD2: evaluación y soluciones)

### Hecho

- Añadida `02-tratamiento-datos/03-practicas/r_exercises_titanic_with_tests/07_entrega_itinerario_R.md` con evidencias mínimas de entrega.
- Añadida `02-tratamiento-datos/04-evaluacion/rubrica-itinerario-r.md` para evaluar el itinerario R si se activa como actividad.
- Actualizado `02-tratamiento-datos/04-evaluacion/README.md` para enlazar la rúbrica R.
- Actualizadas localmente las soluciones de profesor en `02-tratamiento-datos/99-profesor/practicas/*_R_profesor.Rmd`.

### Nota Git

`99-profesor/` está ignorado por Git mediante la regla `*profe*`, así que las soluciones docentes quedan como material local privado y no se versionan.

### Verificación

Renderizados correctamente los `.Rmd` activos del itinerario R con `dplyr`, `ggplot2`, `tibble`, `lubridate`, `rmarkdown` y `knitr`.

## Continuación — 2026-07-06 (regla anti-pendientes obsoletos)

### Hecho

- Reforzada la regla operativa en `AGENTS.md` para evitar que tareas ya realizadas sigan apareciendo como pendientes.
- Añadida sección explícita "Regla anti-pendientes obsoletos".

### Decisión

Cada vez que se complete una tarea, pendiente o decisión, debe actualizarse inmediatamente `ESTADO_ACTUAL_Y_PENDIENTES.md` antes de iniciar otro bloque de trabajo.

La actualización debe corregir contradicciones entre secciones antiguas y nuevas, cambiar estados `[ ]`/`[~]` a `[x]` cuando proceda y retirar de "Próximas acciones sugeridas" lo que ya esté hecho.

### Siguiente paso recomendado

Aplicar esta regla como cierre obligatorio de cada bloque de trabajo.


## Continuación — 2026-07-07 (UD12 evidencia de negocio y automatización)

### Hecho

- Añadida en `12-proyecto-integrado/01-teoria/proyecto.md` la sección obligatoria de negocio, automatización y conveniencia.
- Reforzados `checkpoints_proyecto_final.md`, `evaluacion.md` y `README.md` para exigir proceso afectado, usuarios, valor esperado, riesgos, alternativa descartada y criterio de conveniencia.

### Resultado posterior

- UD7 quedó completada el 2026-07-07 con la evidencia complementaria de convergencia tecnológica, seguridad y toma de decisiones.

### Siguiente paso recomendado

Volver al bloque general de seguimiento del curso: `Prueba_CE`, `.Rmd` de R y validación GIFT.


## Continuación — 2026-07-07 (UD7 evidencia de negocio, seguridad y decisión)

### Hecho

- Añadido en `07-convergencia-herramientas/01-teoria/10_stack_convergente.md` el recordatorio explícito de proceso afectado, usuarios, riesgos y conveniencia.
- Reforzados `criterios_evaluacion.md` y `rubrica_proyecto.md` para exigir el bloque de impacto/seguridad/conveniencia en el informe del proyecto de UD7.
- Actualizado `07-convergencia-herramientas/README.md` para resumir el nuevo criterio de cierre.

### Resultado

- El proyecto de UD7 ya deja explícito que no basta con integrar herramientas: también debe justificar el efecto sobre negocio/proceso, la seguridad y la conveniencia de la solución.

### Siguiente paso recomendado

Volver al bloque general de seguimiento del curso: `Prueba_CE`, `.Rmd` de R y validación GIFT.


## Continuación — 2026-07-07 (R UD2 sin metapaquete tidyverse)

### Hecho

- Sustituida la carga de `library(tidyverse)` en los `.Rmd` del itinerario R por paquetes concretos: `dplyr`, `ggplot2`, `tibble`, `lubridate`, `rmarkdown`, `knitr` según corresponda.
- Actualizada la guía `00_instalacion_y_entorno_R.md` para instalar sólo los paquetes necesarios.
- Actualizada esta hoja de ruta para no bloquear la prueba por el metapaquete `tidyverse`.

### Motivo

`tidyverse` como metapaquete puede fallar al compilar por una dependencia no usada directamente por el itinerario. Además, la lectura de CSV pasa a `read.csv()` de R base para evitar depender de `readr`.

### Siguiente paso recomendado

Instalar/verificar `dplyr`, `ggplot2`, `tibble`, `lubridate`, `rmarkdown`, `knitr`, y renderizar los `.Rmd` en orden.


## Continuación — 2026-07-07 (R UD2 render validado)

### Hecho

- Eliminada también la dependencia de `readr`: los `.Rmd` leen CSV con `read.csv()` de R base.
- Verificado que están disponibles `dplyr`, `ggplot2`, `tibble`, `lubridate`, `rmarkdown` y `knitr`.
- Renderizados correctamente los seis `.Rmd` activos del itinerario R en salida temporal.

### Resultado

El itinerario R deja de depender de `tidyverse` y `readr`, reduciendo problemas de compilación. El pendiente de ejecución completa de `.Rmd` queda cerrado.

### Siguiente paso recomendado

Quedan como pendientes reales: revisión visual del seguimiento Excel, validación GIFT en Moodle y decisiones futuras sobre prácticas UD4 si se quieren convertir en evaluables reproducibles.

## Cierre de sesión — 2026-07-07 (commits y push)

### Hecho

- Consolidados y subidos a `origin/main` los cambios de cierre:
  - `2ab19c0b docs(ud12): require business impact evidence`;
  - `3a75583c docs(ud7): require impact and safety rationale`;
  - `e9120907 fix(ud2): remove tidyverse dependency from R itinerary`.
- Verificado que `main` queda sincronizada con `origin/main`.
- UD12 queda reforzada con evidencia de negocio, automatización y conveniencia.
- UD7 queda reforzada con evidencia de impacto, seguridad y toma de decisiones.
- UD2/R queda validada sin depender de `tidyverse` ni `readr`; los seis `.Rmd` activos renderizan correctamente.

### Queda pendiente

1. Revisar visualmente `SEGUIMIENTO_CURSO_PIA.xlsx`, especialmente `Prueba_CE`, en LibreOffice/Excel.
2. Validar los cuestionarios GIFT en Moodle cuando la plataforma esté disponible.
3. Decidir más adelante si `used-cars-dl-tabular`, `boston-housing` o `blackfriday` pasan a tareas evaluables plenamente reproducibles.
4. Si se quiere resolver el entorno R del sistema por limpieza, revisar la incompatibilidad de `systemfonts` que bloquea `ragg`/`tidyverse`; no es bloqueante para el repo.

### Siguiente paso recomendado

Retomar por la revisión visual del libro de seguimiento (`SEGUIMIENTO_CURSO_PIA.xlsx`) o por la validación GIFT si Moodle ya está disponible.

## Cierre de sesión — 2026-07-11 (revisión de estado)

### Hecho

- Verificado que `main` está limpia y sincronizada con `origin/main`.
- Confirmado que UD12 ya fue blindada y subida en el commit `2ab19c0b`: incluye evidencia de negocio, automatización y conveniencia del modelo.
- Corregida la presentación de esta hoja de ruta: el snapshot vigente es 2026-07-07 y las continuaciones de junio quedan identificadas como historial sustituido.

### Queda pendiente

1. Revisar visualmente `SEGUIMIENTO_CURSO_PIA.xlsx`, especialmente `Prueba_CE`, en LibreOffice/Excel.
2. Validar los cuestionarios GIFT en Moodle cuando la plataforma esté disponible.
3. Decidir, sólo si interesa convertirlas en evaluables reproducibles, el destino de `used-cars-dl-tabular`, `boston-housing` y `blackfriday` de UD4.
4. Opcional: limpiar la incompatibilidad de `systemfonts` que bloquea `ragg`/`tidyverse` en el entorno R; no afecta al itinerario activo ni al repositorio.

### Siguiente paso recomendado

Abrir `SEGUIMIENTO_CURSO_PIA.xlsx` y revisar `Prueba_CE`; es el único pendiente operativo que no depende de un servicio externo.

## Continuación — 2026-07-14 (validación visual del seguimiento)

### Hecho

- Confirmado por el usuario que `SEGUIMIENTO_CURSO_PIA.xlsx` se abre correctamente.
- Cerrada la revisión visual inicial del libro, incluida la hoja `Prueba_CE`.

### Queda pendiente

1. Validar los cuestionarios GIFT en Moodle cuando la plataforma esté disponible.
2. Completar alumnado, grupos, CE previstos, pesos reales y fechas cuando vaya a comenzar el uso en aula.
3. Decidir, sólo si interesa convertirlas en evaluables reproducibles, el destino de `used-cars-dl-tabular`, `boston-housing` y `blackfriday` de UD4.

### Siguiente paso recomendado

Validar los cuestionarios GIFT de UD1 y UD2 en Moodle cuando la plataforma esté disponible; hasta entonces no queda ningún pendiente operativo inmediato que bloquee el uso del repositorio.

## Cierre operativo — 2026-07-14

- El repositorio queda declarado **semicerrado**: apto para uso docente, sin trabajo inmediato obligatorio.
- Los cambios futuros se tratarán como mejoras surgidas de revisiones en profundidad o de la experiencia de aula, no como deuda que impida utilizar el material actual.
- Se mantienen únicamente los pendientes condicionados por Moodle, la preparación de datos reales del curso y decisiones opcionales sobre prácticas de UD4.

## Decisión Python — 2026-07-16

- **Python 3.12** será la versión objetivo para todos los entornos conda/mamba del curso.
- Las versiones actuales (julio 2026) de numpy (2.5.1), pandas (3.0.3), scipy (1.18.0), scikit-learn (1.9.0), torch (2.13.0), keras (3.15.0), matplotlib (3.11.0), transformers (5.14.0), tensorflow (2.21.0) y polars (1.42.1) son todas compatibles con 3.12.
- El sistema base (Python 3.10.9) no se actualiza; el trabajo se hace por entorno conda/mamba.
- **Acción futura (≈ oct 2026)**: re-verificar compatibilidad de versiones antes del inicio del curso, ya que las librerías pueden haber actualizado sus requisitos mínimos de Python.

## Continuación — 2026-07-27 (CRISP-DM y prevención de fuga de datos en UD3)

### Hecho

- Incorporado `03-machine-learning/01-teoria/05a-marco-crisp-dm.md` como marco breve, iterativo y transversal para proyectos de datos de UD3; enlazado desde el índice y la ruta recomendada de teoría.
- Delimitada la relación con Medallion: CRISP-DM organiza el proyecto de ML en PIA y Medallion conserva su papel de arquitectura de capas del dato en Sistemas de Big Data, sin duplicar contenido.
- Aplicada una trazabilidad CRISP-DM mínima al Lab1 de creación de datasets, al capstone de películas y a sus instrumentos de evaluación.
- Corregida `03-machine-learning/01-teoria/05-preparacion-datos-ml.md`: separación train/test antes de ajustar imputación, codificación y escalado; ejemplo reproducible con `ColumnTransformer` y `Pipeline`.
- Añadida la comprobación anti-fuga de datos al checklist y a la rúbrica del capstone.
- Auditados y reforzados los notebooks P1–P3: P1 queda como EDA; P2 y P3 ya separan antes de transformar, seleccionan con CV sobre entrenamiento y reservan test para la evaluación final única.
- Ejecutado el flujo equivalente de P3 con un dataset sintético temporal de 400 películas: `Pipeline`, `GridSearchCV` y evaluación final funcionaron; las métricas obtenidas son solo evidencia técnica, no resultados docentes.

### Pendiente real

- Ejecutar P2 y P3 con un `movies.csv` representativo antes de distribuirlos al alumnado, para comprobar dependencias, nombres de columnas y resultados sobre datos reales.

### Siguiente paso recomendado

Cuando esté disponible el dataset del capstone, ejecutar primero P3 y conservar como evidencia las métricas y el análisis de errores generados; después verificar P2 con el entorno PyCaret correspondiente.

## Continuación — 2026-07-28 (Capstone P2: flujo anti-fuga)

### Hecho

- Reforzados los notebooks de alumno y profesor de P2 (PyCaret) y su guía con un flujo reproducible: `train_size=0.8`, `session_id=42`, CV de 5 folds y métrica explícita (`F1`, justificable según el caso) para comparar/ajustar solo sobre entrenamiento.
- Se normalizaron los identificadores de celda de ambos notebooks P2 para `nbformat` 4.5. El notebook docente está ignorado por patrón, aunque no está versionado en este clon; deberá añadirse de forma explícita al consolidar esta corrección.
- La evaluación final se documenta mediante una única llamada a `predict_model(selected_model)` sobre el holdout reservado; se prohíbe ajustar o finalizar el modelo antes de esa comprobación. `finalize_model` queda solo para despliegue posterior y no es una nueva evaluación.
- Añadida evidencia mínima revisable: tabla de configuración, resultados de CV, ajustes y métricas/predicciones de holdout, sin inventar resultados.

### Siguiente paso recomendado

Reforzar P3 (modelo manual) con el patrón explícito `train_test_split` → `Pipeline`/CV sobre entrenamiento → evaluación final única en test.

## Continuación — 2026-07-28 (entorno Pixi aislado para P2/PyCaret)

### Hecho

- Creado `ud3-pycaret` como entorno Pixi autónomo para P2: Python 3.11, NumPy 1.26, pandas 2.1, SciPy 1.11, Jupyter e IPykernel junto con PyCaret 3.3.
- Reorganizada la base común como feature `base`; los entornos normales (`default`, `ud3`, `ud3-datasets`, `ud4`) la componen explícitamente, mientras que `ud3-pycaret` no la mezcla.
- Esta separación es necesaria porque PyCaret 3.3 admite NumPy `>=1.21,<1.27`, incompatible con NumPy 2 de la base docente; se ha fijado la serie 1.26 ya validada.
- Resuelto e instalado el entorno; `pixi lock --check` e importaciones de Python, NumPy, pandas, SciPy, scikit-learn y PyCaret han pasado.
- Ejecutado P2 sobre el dataset sintético temporal de 400 películas: holdout 80/20, CV de 5 folds y evaluación final se completaron correctamente. Las métricas son evidencia técnica, no resultados docentes.
- Validado `ud3-pycaret` desde un clon limpio, sin depender de archivos del repositorio original.
- Actualizadas la guía P2 y el manual de Pixi con el comando y la razón del aislamiento.
- Eliminada la referencia ejecutable a cuML: P2 es CPU-only. La guía y ambos notebooks cargan únicamente el CSV docente no versionado desde `03-machine-learning/03-practicas/midterm-capstone/Peliculas/Practica_Peliculas_OK/data/movies.csv` y distinguen ese dato del smoke test sintético temporal y del CSV bruto de Lab1.

### Pendiente real

- Ejecutar P2 y P3 con un `movies.csv` representativo antes de distribuirlos al alumnado, para comprobar columnas, resultados y análisis de errores sobre datos reales.
- Validar el nuevo lockfile y `ud3-pycaret` en Windows y macOS antes del inicio del curso.

### Siguiente paso recomendado

Construir y validar el dataset real del capstone; después repetir P2 y P3 con ese CSV antes de distribuirlos.

## Continuación — 2026-07-28 (FLAML experimental en UD3)

### Hecho

- Añadido `ud3-flaml` como entorno Pixi experimental que compone la base y UD3, sin GPU ni dependencias de PyCaret.
- Incorporado `03-machine-learning/02-ejemplos/flaml/` con un ejemplo autocontenido: holdout estratificado, búsqueda AutoML limitada por tiempo y evaluación final única con datos sintéticos.
- Actualizados el manual Pixi y la guía P2 para presentar FLAML como alternativa ligera en observación, no como requisito ni sustitución de PyCaret.
- Verificado el entorno y el ejemplo con datos sintéticos; sus métricas se consideran exclusivamente evidencia técnica.

### Pendiente real

- Valorar durante el curso FLAML con un dataset real y decidir si aporta suficiente valor docente para ampliar o sustituir alguna práctica de AutoML.

## Continuación — 2026-07-29 (portabilidad de rutas del capstone)

### Hecho

- Corregida la carga de `movies.csv` en los notebooks P2 y P3, tanto de alumnado como de profesorado: ya no depende de iniciar Jupyter en la raíz del repositorio.
- Los notebooks buscan de forma limitada la raíz de PIA desde el directorio de trabajo de Jupyter y cargan la ubicación única `03-machine-learning/03-practicas/midterm-capstone/Peliculas/Practica_Peliculas_OK/data/movies.csv`.
- Actualizadas las guías P2 y P3 para indicar que Jupyter puede iniciarse desde la raíz o desde la carpeta del notebook, manteniendo la misma ruta de datos y procedencia.
- Validada la carga desde los directorios reales de los cuatro notebooks con un `movies.csv` sintético temporal; P3 completó separación, `Pipeline` y `GridSearchCV` antes de la evaluación gráfica, y P2 cargó el CSV en su entorno aislado PyCaret. El fixture temporal fue eliminado.

### Pendiente real

- Construir y validar el `movies.csv` docente a partir de las fuentes de películas antes de distribuir el capstone: adquisición desde las APIs, emparejamiento entre fuentes, normalización de columnas y definición documentada de la variable objetivo.
- Validar los entornos Pixi en Windows/macOS antes del inicio del curso; la instalación desde clon limpio ya está comprobada.

### Siguiente paso recomendado

Diseñar primero el contrato del dataset docente `movies.csv` (fuentes, identificadores para emparejar, columnas, reglas de limpieza y variable objetivo); después implementar su adquisición reproducible a partir de Lab1.

## Continuación — 2026-07-29 (P3 ejecutable de extremo a extremo)

### Hecho

- Añadido `matplotlib >=3.8,<4` a la feature `ud3` de Pixi y actualizado `pixi.lock` para todas las plataformas declaradas.
- Verificado `pixi lock --check`, la importación de Matplotlib y la autonomía de `ud3-pycaret` (`PyCaret 3.3.2` con `NumPy 1.26.4`).
- Ejecutada la solución docente P3 desde su directorio real con un `movies.csv` sintético temporal: separación estratificada, `Pipeline`, `GridSearchCV`, métricas finales y `ConfusionMatrixDisplay` renderizada. El fixture fue eliminado.
- Ajustados los notebooks P3 para llamar explícitamente a `plt.show()` después de la matriz de confusión, de modo que el gráfico se renderice de forma visible en Jupyter.

### Pendiente real

- Sigue pendiente el dataset docente real y la validación del lockfile en Windows y macOS; el clon limpio ya está comprobado.

### Siguiente paso recomendado

Definir e implementar la adquisición y normalización reproducible del `movies.csv` docente antes de su distribución.

## Continuación — 2026-07-30 (migración de guías UD3 a Pixi)

### Hecho

- Migradas las guías operativas activas de UD3 que presentaban Poetry como flujo de trabajo: guía de proyecto, guía de datasets, ejemplos FastAPI y Streamlit, y actividad/plantilla de Lab3.
- Renombrada la guía de proyecto a `03-machine-learning/01-teoria/10-guia-proyecto-python-pixi.md` y actualizado su índice.
- Pixi queda como ruta operativa: `ud3`, `ud3-datasets` y `ud3-pycaret` se usan cuando la actividad ya tiene entorno PIA; FastAPI/Streamlit se presentan como proyectos Pixi independientes con su propio `pixi.toml` y `pixi.lock`.
- Poetry se mantiene solo como nota mínima para publicación de paquetes, sin comandos operativos.

### Pendiente real

- Ejecutar los ejemplos de FastAPI y Streamlit desde un proyecto Pixi independiente antes de distribuirlos, incluida la comprobación en Windows y macOS.

### Siguiente paso recomendado

Crear un proyecto temporal Pixi para cada ejemplo de despliegue y comprobar el arranque de Uvicorn y Streamlit; no modificar el entorno común de UD3 sin una necesidad curricular concreta.

## Continuación — 2026-07-31 (validación FastAPI/Pixi)

### Hecho

- Validada estáticamente la guía y el ejemplo FastAPI como proyecto Pixi independiente: no dependen del `pixi.toml` ni del `pixi.lock` comunes.
- Corregida la guía para incluir `scikit-learn`, necesario en tiempo de carga para el modelo serializado por el ejemplo.
- Se creó un proyecto temporal fuera del repositorio; Pixi pudo inicializar su manifiesto, pero no resolver las dependencias dentro del sandbox porque la caché habitual es de solo lectura y la descarga de `conda-forge` queda bloqueada por DNS/red. No se modificó el entorno común.

### Pendiente real

- Repetir la comprobación funcional de FastAPI en un entorno con acceso a `conda-forge`: resolver e instalar el proyecto temporal, crear o copiar `outputs/modelo_regresion.pkl`, arrancar `pixi run uvicorn main:app` y consultar `GET /` y `POST /predict`.
- Validar posteriormente el mismo flujo en Windows y macOS.

### Siguiente paso recomendado

Validar el dataset docente `movies.csv` del capstone. La comprobación funcional de Streamlit sigue pendiente en un entorno con acceso a `conda-forge`.

## Continuación — 2026-07-31 (validación Streamlit/Pixi)

- Validada estáticamente la guía y el ejemplo Streamlit como proyecto Pixi independiente: no dependen del `pixi.toml` ni del `pixi.lock` comunes.
- Corregida la guía para declarar las dependencias directas del ejemplo (`numpy` y `scikit-learn`) y acotar el artefacto a un modelo de scikit-learn serializado con `joblib`.
- La sintaxis de `app.py` se comprobó con `python -m py_compile`.
- Se creó un proyecto temporal fuera del repositorio y Pixi pudo inicializar su manifiesto, pero no resolver las dependencias dentro del sandbox: la descarga de `conda-forge` queda bloqueada por DNS/red (`Operation not permitted`). No se modificó el entorno común.
- Validación funcional completada por el usuario fuera del sandbox: el proyecto Pixi instaló las dependencias, Streamlit arrancó correctamente y la predicción respondió usando un modelo de demostración compatible.
- El aviso `Help agents write better Streamlit apps` de Streamlit 1.60.0 es una recomendación informativa de la CLI para instalar sus skills; no indica un fallo de la aplicación ni es necesario para el curso.

### Pendientes opcionales

- Probar el mismo flujo con un modelo docente real y en Windows/macOS cuando comience el curso y haya equipos disponibles; no bloquea la distribución porque el ejemplo funcional ya fue validado en Linux por el usuario.

### Siguiente paso recomendado

Retomar la construcción y validación del dataset docente `movies.csv` del capstone.

## Continuación — 2026-07-31 (pipeline reproducible del dataset del capstone)

### Hecho

- Definido el contrato `03-machine-learning/03-practicas/midterm-capstone/Peliculas/Practica_Peliculas_OK/DATASET_CONTRACT.md` para el snapshot local `data/movies.csv`: TMDB es la fuente principal y OMDb solo se consulta mediante el `imdb_id` obtenido desde TMDB.
- Implementado `mi_dataset_peliculas.build_capstone_dataset` y la tarea Pixi `capstone-movies-dataset`: adquiere, normaliza, valida y guarda el CSV local, junto con `movies.manifest.json` versionable (parámetros, esquema, recuentos, objetivo y SHA-256).
- El snapshot excluye IDs, títulos y métricas de valoración posteriores (`imdb_rating`, `vote_average`, `vote_count`). `rating_high` se deriva de OMDb (`imdbRating >= 7.0`) sin conservar el rating fuente.
- Añadidas validaciones automáticas de esquema, nulos, duplicados, rangos, valores binarios y balance mínimo de clases; los tests unitarios del contrato pasan sin claves ni red.
- Unificada P1, tanto alumnado como profesorado, con la ruta portátil que ya utilizan P2/P3. P3 incorpora además una exclusión defensiva de IDs y métricas prohibidas si aparecieran.

### Pendiente real

- [x] Generar el primer snapshot real con claves locales de TMDB y OMDb y revisar `movies.manifest.json`: completado el 2026-07-31 con 154 filas válidas y SHA-256 verificado.
- Ejecutar P2/P3 sobre ese CSV antes de distribuir el capstone.
- Validar después la reconstrucción controlada en Windows y macOS.

### Siguiente paso recomendado

Desde la raíz, con el `.env` local de Lab1 configurado: `pixi install --environment ud3-datasets` y `pixi run --environment ud3-datasets capstone-movies-dataset`; no distribuir el CSV hasta que P2 y P3 terminen contra ese snapshot.

## Continuación — 2026-07-31 (duplicados en la adquisición real del capstone)

### Hecho

- Reproducido y corregido el fallo `El snapshot contiene filas duplicadas` observado con las APIs reales. La causa era la paginación no estable de `discover/movie` ordenada por popularidad: una película puede cambiar de página durante la adquisición y repetirse con el mismo ID de TMDB.
- La adquisición deduplica ahora candidatos repetidos por ID de TMDB antes de consultar detalles y OMDb, y registra el recuento `duplicate_tmdb_candidates` en el manifiesto.
- No se ha relajado la validación final de filas duplicadas. Si dos IDs de TMDB distintos aparecen asociados al mismo `imdb_id`, el pipeline se detiene y muestra el conflicto en vez de ocultarlo.
- Añadidas pruebas de regresión para la repetición entre páginas y para el conflicto de identidad; pasan los 6 tests y la compilación de fuentes y tests.

### Pendiente real

- [x] Repetir la generación real del snapshot y revisar el manifiesto: completado el 2026-07-31; 154 filas, clases 62/92, un candidato TMDB duplicado descartado y SHA-256 coincidente.
- Ejecutar P3 y P2 contra el CSV resultante.
- Validar después la reconstrucción controlada en Windows y macOS.

### Siguiente paso recomendado

Ejecutar P3 contra el snapshot real y, si finaliza correctamente, validar después P2 en `ud3-pycaret`.

## Continuación — 2026-07-31 (primer snapshot real del capstone)

### Hecho

- Generado y validado `data/movies.csv` con 154 películas y el esquema docente acordado.
- Verificado `movies.manifest.json`: TMDB + OMDb por `imdb_id`, umbral `imdbRating >= 7.0`, 200 candidatos, un duplicado TMDB descartado, 3 películas sin `imdb_id`, una sin registro OMDb y 41 descartadas por contrato.
- Distribución de `rating_high`: 62 casos negativos (40,26 %) y 92 positivos (59,74 %).
- Comprobado que el SHA-256 del CSV coincide con el manifiesto: `0101bdc0c2e4df5b74366ab6bbd7ed9c35ba2a87586f59a56333df02e3758c84`.

### Pendiente real

- Ejecutar P3 y después P2 contra este snapshot real y revisar métricas, errores y adecuación pedagógica.
- Validar posteriormente la reconstrucción en Windows y macOS.

### Siguiente paso recomendado

Ejecutar P3 con el CSV real, conservando el test final para una única evaluación; después validar P2 en el entorno aislado `ud3-pycaret`.

## Continuación — 2026-07-31 (P3 ejecutado con el snapshot real)

### Hecho

- Ejecutada la solución docente `P3_Modelo_sol.ipynb` con las 154 filas del snapshot real mediante `nbconvert`, usando backend gráfico no interactivo y sin modificar el notebook fuente.
- Conservado el contrato anti-fuga: partición estratificada 80/20, preprocesamiento dentro de `Pipeline`, selección mediante `GridSearchCV` sobre entrenamiento y una única evaluación final sobre 31 casos de test.
- Mejor F1 media de validación cruzada: `0,7643`; Random Forest seleccionado con `n_estimators=200`, `max_depth=None` y `min_samples_leaf=2`.
- Métricas finales en test: accuracy `0,7419`, precision `0,7619`, recall `0,8421` y F1 `0,8000`.
- Revisados los ocho errores de clasificación mostrados por el notebook; no se han modificado los datos ni el modelo a partir del test final.

### Pendiente real

- Ejecutar P2 con el mismo snapshot en el entorno aislado `ud3-pycaret` y comparar sus evidencias de CV y test final.
- Validar posteriormente la reconstrucción y los entornos en Windows/macOS.

### Siguiente paso recomendado

Ejecutar P2 con `ud3-pycaret`, sin reutilizar el test para seleccionar o reajustar modelos.

## Continuación — 2026-07-31 (P2 ejecutado con el snapshot real)

### Hecho

- Ejecutada la solución docente `P2_PyCaret_sol.ipynb` con el snapshot real en el entorno aislado `ud3-pycaret`, mediante una copia temporal que no modifica el notebook fuente.
- PyCaret reservó 31 casos como holdout y utilizó 123 para entrenamiento con `StratifiedKFold` de 5 particiones.
- `compare_models(sort='F1')` seleccionó Ridge Classifier con F1 media `0,7521`; el ajuste sobre entrenamiento alcanzó F1 media `0,7563` (desviación `0,0598`).
- Evaluación final única sobre holdout: accuracy `0,5806`, AUC `0,5965`, recall `0,5263`, precision `0,7143` y F1 `0,6061`.
- El resultado queda como evidencia pedagógica: el rendimiento de CV no se trasladó al holdout y no se ha reajustado el modelo usando el test. P3 obtuvo F1 `0,8000` en el mismo holdout.

### Pendiente real

- [x] Revisar pedagógicamente la diferencia CV/holdout de P2: el usuario confirma que P2/P3 son utilizables para el curso y no se ampliará el snapshot ni se continuará optimizando estas prácticas en este bloque.
- Validar posteriormente la reconstrucción y los entornos en Windows/macOS.

### Siguiente paso recomendado

Consolidar el bloque actual de UD3/Pixi y volver a la revisión transversal del curso completo, priorizando carencias que afecten realmente a documentos, ejemplos o tareas del alumnado.

## Continuación — 2026-07-31 (bloqueos de revisión UD3/Pixi)

### Hecho

- Restaurado el contrato docente independiente de Lab1: `get_popular_movies`, `get_omdb_data`, `merge_tmdb_omdb` y `build_dataset.py` vuelven a generar el CSV exploratorio por título; el generador del capstone permanece separado en `build_capstone_dataset.py` y empareja solo por `imdb_id`.
- Corregido `experiment_MoviesDataSet.ipynb`: localiza `.env` correctamente, comprueba que ambas variables existen, no imprime sus valores y no conserva salidas con claves.
- Aplicado TDD estricto al contrato capstone: la validación rechaza cada columna cuyo dtype no coincida con `SCHEMA`; se añadieron pruebas negativas y pruebas de regresión del flujo Lab1.
- La escritura del snapshot y el manifiesto prepara y sincroniza archivos temporales antes de reemplazar los destinos; el hash del manifiesto se calcula sobre los bytes exactos del CSV preparado.
- Documentados el sesgo de muestreo por popularidad, la paginación inestable y el carácter constante de `adult` al usar `include_adult=false`; normalizadas a español neutro las instrucciones del contrato.

### Pendiente real

- No quedan bloqueos altos de esta revisión de UD3/Pixi. Las validaciones funcionales externas y multiplataforma siguen siendo no bloqueantes y se realizarán cuando corresponda durante el curso.

### Siguiente paso recomendado

Consolidar este bloque y continuar la revisión transversal del curso, sin profundizar más en P2/P3 salvo que el uso real en aula revele una necesidad concreta.

## Continuación — 2026-07-31 (coherencia transaccional del snapshot)

### Hecho

- Cerrado el último bloqueo de la re-revisión UD3/Pixi: `write_outputs()` conserva el par anterior de snapshot y manifiesto si falla la publicación del segundo archivo; una prueba simula exactamente ese fallo y verifica la restauración byte a byte.
- Añadida una prueba del camino correcto que comprueba la coincidencia entre el SHA-256 publicado y el CSV, y otra que demuestra que una ruta de snapshot externa al repositorio se rechaza antes de escribir.
- La CLI valida las rutas de snapshot y manifiesto antes de adquirir datos. Ambos destinos deben quedar dentro del repositorio y ser distintos.
- El notebook de exploración ya no depende de dónde se abra dentro del repositorio: localiza la raíz mediante `pixi.toml`, deriva la ruta exacta del proyecto y carga su `.env` sin imprimir valores secretos.

### Pendiente real

- No quedan bloqueos de la re-revisión UD3/Pixi. Las comprobaciones externas y multiplataforma permanecen como validaciones no bloqueantes para el curso.

### Siguiente paso recomendado

Consolidar el bloque UD3/Pixi y continuar la revisión transversal del material docente.

## Continuación — 2026-07-31 (navegación pública P0)

### Hecho

- Corregidas las 12 páginas `docs/unidades/ud01.md` a `ud12.md`: las cinco secciones de cada unidad apuntan a una página pública concreta, a la carpeta real del repositorio cuando contienen archivos no publicables, o indican expresamente que no hay material publicado.
- Añadida `docs/guia-inicio.md` como ruta común portal → clonar o descargar → elegir el entorno indicado → ejecutar notebooks o prácticas.
- Documentado que no existe un entorno único para todo el curso: solo se enumeran los entornos presentes en `pixi.toml` y, para el resto, se remite al README o al enunciado de la actividad.
- Añadida `scripts/check_public_unit_links.py`, integrada en el workflow de publicación, para comprobar las 60 secciones: 55 con destino y 5 marcadas sin material; los destinos de GitHub se contrastan además con rutas locales existentes.
- Verificados `mkdocs build --strict` y el comprobador de navegación: 12 unidades, 55 enlaces de sección válidos, 5 secciones sin material y cero enlaces internos rotos.

### Pendiente real

- Continuar la revisión transversal por UD9, UD4 y UD8, sin ampliar prácticas que ya son utilizables salvo que el trabajo en aula revele una necesidad.
- Mantener como no bloqueantes las validaciones externas de Moodle y las comprobaciones multiplataforma.

### Siguiente paso recomendado

Revisar UD9 desde la perspectiva del alumnado: orientación, ejemplos, prácticas, evaluación y comandos realmente ejecutables.

## Continuación — 2026-07-31 (ruta CPU/GPU de UD9)

### Hecho

- [x] Resuelta la contradicción sobre la evidencia CPU/GPU de UD9 en el README, el enunciado, la guía de prácticas, el checklist y la rúbrica.
- La evidencia evaluable de cuDF, cuML y benchmarking GPU requiere una GPU NVIDIA verificable.
- Google Colab con runtime GPU queda como ruta canónica para quien no disponga de GPU NVIDIA local; el profesorado puede indicar un runtime cloud equivalente.
- La ejecución CPU se admite para preparación y depuración, pero no como evidencia equivalente de aceleración GPU.
- Añadido un preflight breve para comprobar `nvidia-smi`, librerías, versiones y backend/dispositivo antes de empezar.
- Añadidos al preflight los comandos concretos para terminal y notebook/Colab.
- Actualizada la plantilla activa `01_project_template.ipynb`: el preflight falla sin GPU/RAPIDS, cuDF/cuML forman la ruta mínima obligatoria y sklearn queda únicamente como baseline CPU del benchmark.
- Ajustados `02_jax_intro.ipynb` y `03_gpu_benchmarks.ipynb`: CPU queda como demostración/depuración, no como evidencia evaluable; las mediciones JAX esperan el resultado con `.block_until_ready()` y las de RAPIDS sincronizan el stream CUDA.
- Alineados checklist y rúbrica: EDA con cuDF, entrenamiento con cuML y benchmark CPU/GPU son las tres evidencias obligatorias; JAX queda solo como ampliación o complemento.
- Actualizados los enlaces de entrada para dirigir al preflight, el enunciado y la evaluación canónica.

### Siguiente paso recomendado

Continuar la revisión transversal por UD4, sin ampliar prácticas ya utilizables salvo que la experiencia de aula lo justifique.

## Continuación — 2026-08-01 (ruta canónica de UD4)

### Hecho

- [x] Corregidos los enlaces locales activos de los laboratorios, capítulos de fundamentos y README de ejemplos que todavía apuntaban a nombres anteriores de la teoría UD4.
- [x] Definida una ruta corta teoría → laboratorios → evaluación; el entorno Pixi `ud4` es la vía local principal para PyTorch cuando corresponde.
- [x] Las recetas Conda/pip y los scripts especializados de Keras, JAX, TensorFlow, ONNX o MLX quedan etiquetados como contexto docente, no como rutas paralelas por defecto.

### Pendiente real

- No quedan bloqueos de navegación o elección de ruta en la entrada canónica de UD4. Las variantes especializadas sólo se validarán si se necesitan durante el curso.

### Siguiente paso recomendado

Continuar la revisión transversal por UD8, sin ampliar prácticas que ya son utilizables salvo que la experiencia de aula lo justifique.

## Continuación — 2026-08-01 (ruta canónica de UD8)

### Hecho

- [x] Corregida la entrada activa de UD8: teoría, evaluación y recursos ya no aparecen como vacíos o pendientes.
- [x] Definida una única ruta para el alumnado: teoría por bloques → notebooks base → evidencias evaluables → checklist y rúbrica.
- [x] Alineada la evaluación con las ubicaciones reales: segmentación en `02-ejemplos/` y tracking/XAI en `03-practicas/`.
- [x] Sustituida la referencia inexistente a `79_maskrcnn_instances.ipynb` por el notebook canónico `79_maskrcnn_pytorch.ipynb`.
- [x] Corregidos dos enlaces heredados de la guía activa de visión que todavía apuntaban a la antigua carpeta `modelado-notebooks/vision/`.
- Las soluciones, paquetes ZIP y materiales heredados quedan identificados como apoyo docente o ampliación, no como rutas paralelas por defecto.

### Pendiente real

- No quedan bloqueos de navegación o elección de material en la entrada canónica de UD8. Los notebooks se profundizarán solo si el uso durante el curso revela una necesidad concreta.

### Siguiente paso recomendado

Continuar la revisión transversal de rutas canónicas por UD2, UD5, UD6 y UD10, y después revisar los enlaces comunes de entrega y uso de IA.

## Continuación — 2026-08-01 (rutas canónicas de UD2, UD5, UD6 y UD10)

### Hecho

- [x] UD2 dirige desde su guía de unidad a `EDA_Visual_Practicas.ipynb`, con entrega, evaluación y dependencias reales identificadas; la evaluación ya no figura como pendiente.
- [x] UD5 adopta la comparativa de herramientas cloud como tarea canónica; la práctica AWS heredada queda como alternativa opcional condicionada a indicación y acceso.
- [x] UD6 adopta como entrega un proyecto integrado por el alumnado: el notebook `100` aporta la base RAG/trazabilidad y el `103`, que sirve Iris de forma independiente, aporta un patrón FastAPI que debe adaptarse; el notebook `99` queda como introducción.
- [x] UD10 dirige al proyecto final y al Torneo de Modelos; `01-teoria/requirements.txt` queda identificado como fuente real del entorno y guía/notebook usan rutas portátiles hacia los datasets existentes en `05-recursos/`, sin duplicarlos.
- [x] UD2 identifica rúbrica y checklist como base revisable, no como evaluación definitiva independiente de la programación del grupo.
- [x] Los enunciados o instrucciones evaluables canónicos de las cuatro unidades enlazan `docs/normas-entregas-y-uso-de-ia.md`.

### Pendiente real

- Solo permanecen validaciones externas o no bloqueantes: GIFT en Moodle, comprobaciones Windows/macOS cuando haya equipos disponibles y mejoras que revele el uso real en aula.

### Siguiente paso recomendado

No ampliar más estas unidades antes del curso. Revisar o reforzar una práctica concreta únicamente cuando la experiencia del grupo aporte evidencia de una necesidad docente.

## Continuación — 2026-08-01 (cierre transversal de normas y portada)

### Hecho

- [x] Actualizada la portada raíz al estado real del curso: operativamente terminado / semicerrado, evaluación normalizada, MCP integrado y Pixi como gestor operativo.
- [x] Enlazadas las normas comunes desde las rutas evaluables canónicas que faltaban: actividad de UD1, laboratorios de UD4, proyecto de UD7, ruta de entrega de UD8, proyecto GPU de UD9 y proyecto integrado de UD12.
- [x] Confirmada la cobertura completa de las unidades con evaluación ordinaria activa: UD1–UD10 y UD12.
- [x] UD11 queda excluida deliberadamente: es un anexo sin prácticas obligatorias y la única actividad evaluable opcional permanece en `90-archivo/`; no se reactiva material archivado.

### Pendiente real

- No queda ningún enlace transversal de normas pendiente en una ruta evaluable canónica activa. Los nuevos enunciados deberán incorporar el mismo recordatorio breve cuando se creen.

### Siguiente paso recomendado

Continuar la revisión transversal solo sobre carencias que afecten al uso real del curso; profundizar tareas concretas durante el curso si la experiencia del grupo lo justifica.

## Continuación — 2026-08-01 (saneamiento previo al traslado)

### Hecho

- Sustituidas las rutas absolutas heredadas de UD5 que apuntaban al antiguo árbol local del módulo por enlaces relativos portables.
- Revisadas las guías activas de RAG sencillo, RAG con Ollama, PageIndex, recuperación avanzada, guion de clase y chuleta de modelos Ollama.
- No se alteraron rutas legítimas de sistemas externos ni logs, outputs o material archivado.
- No quedan referencias al path local actual del repositorio en la documentación activa de UD5.

### Siguiente paso recomendado

Tras ejecutar las comprobaciones globales, mover el repositorio a `/datos/RafaelAlberti/RafaelAlberti26_27/Modulos/` y regenerar los entornos Pixi allí.

## Continuación — 2026-08-01 (traslado al destino final)

### Hecho

- Trasladado el módulo a `/datos/RafaelAlberti/RafaelAlberti26_27/Modulos/PIA`.
- Verificado que el repositorio Git reconoce correctamente la nueva raíz.
- Confirmado que los 12 enlaces simbólicos de `docs/` son relativos y resuelven correctamente.
- Confirmado que no quedan referencias al nombre de la ruta antigua.
- `pixi lock --check` y el comprobador público de navegación pasan tras el traslado.

### Pendiente externo del entorno

- [x] Ejecutados `pixi install` y `mkdocs build --strict` en la nueva ubicación; ambos finalizaron correctamente el 2026-08-01.

### Siguiente paso recomendado

Trabajar ya desde la ruta final y atender únicamente incidencias que aparezcan durante el curso.

## Cierre de traslado — 2026-08-01

- [x] El módulo está en `/datos/RafaelAlberti/RafaelAlberti26_27/Modulos/PIA`.
- [x] `pixi install` y `mkdocs build --strict` ejecutados correctamente desde la ruta final.
- [x] La ruta antigua ya no existe.

### Siguiente paso

Trabajar desde la nueva ubicación y registrar únicamente incidencias o mejoras que surjan durante el curso.

## Cierre de sesión — 2026-08-04

### Hecho

- Confirmada la validación funcional de Streamlit en Linux: el entorno Pixi instaló correctamente, la aplicación arrancó y realizó predicciones.
- Confirmado que el aviso sobre `streamlit skills` es informativo y no requiere instalar dependencias adicionales para el curso.
- Reclasificadas las comprobaciones con modelo docente real y en Windows/macOS como tareas opcionales para cuando comience el curso y haya equipos disponibles.

### Pendientes

- Ningún pendiente técnico bloqueante para Streamlit ni para el uso actual del módulo.
- Durante el curso: comprobar Windows/macOS si aparecen incidencias o equipos disponibles.

### Siguiente paso

Continuar mañana desde esta ruta y atender incidencias reales del curso.

## Revisión — 2026-08-10 (bases de datos de grafos)

### Resultado

- No hay ninguna base de datos de grafos integrada en un flujo obligatorio ni en los entornos actuales del curso.
- La guía de datasets de UD3 menciona `Neo4j` únicamente como ampliación; `cuGraph` en UD2 es análisis de grafos en GPU, no almacenamiento en una base de datos de grafos; `LangGraph` en UD6 modela orquestación con estado, no persistencia de datasets.
- Se mantiene como posible apéndice o variante opcional para representar el dataset de películas como grafo (películas, actores, directores, géneros y relaciones), sin alterar el CSV canónico ni introducirlo en el itinerario principal.

### Pendiente opcional

- [x] Preparar un apéndice práctico de Neo4j/Cypher para UD3; completado el 2026-08-11. La puesta en aula y la variante Python quedan como ampliaciones posteriores.

## Preparación — 2026-08-11 (apéndice de dataset como grafo)

### Hecho

- Preparado el diseño inicial con objetivo, alcance, modelo, criterios de aceptación y plan de trabajo.
- Fijada la decisión de tratar el grafo como una representación derivada del dataset tabular ya integrado, no como sustituto del CSV/Parquet canónico.
- Delimitado el primer alcance a Neo4j/Cypher, fixture local, consultas de relaciones y exportación de características para ML.
- Adoptada una secuencia didáctica de demostración breve del profesor seguida de una mini-tarea práctica en clase, sin convertirla en otro proyecto de UD3.
- Documentado el guion operativo para el aula: preparación previa, comprobación del contenedor, plan alternativo sin Docker y evidencias formativas de la mini-tarea.

### Resultado — 2026-08-11

- Convertido el plan en el apéndice visible y opcional `03-machine-learning/01-teoria/apendice-dataset-grafos.md`.
- Documentado un fixture local reproducible de películas, con nodos `Movie`, `Genre`, `Director` y `Actor`.
- Añadida una ruta de ejecución con Neo4j Community en Docker, sin modificar `pixi.toml` ni los entornos comunes.
- Incluida una carga idempotente con restricciones y `MERGE`, cuatro consultas Cypher y una consulta de características exportable a CSV para continuar con ML.
- Enlazado desde el índice de teoría y desde la guía de películas, siempre marcado como ampliación opcional.

### Validación técnica — 2026-08-11

- Comprobada estáticamente la secuencia documentada: el fixture tiene 8 filas y 4 películas; la agregación produce 4 filas de características y las consultas esperadas devuelven 2 películas de `Science Fiction` y 3 directores.
- Verificada la presencia de las restricciones, la carga con `LOAD CSV`, los `MERGE` y las columnas `genre_count`, `actor_count` y `director_count` en el apéndice.
- Validación funcional completada por el usuario: contenedor `neo4j:5.26-community` activo, restricciones creadas, fixture cargado, recarga idempotente confirmada (`0 changes`, 4 películas), consultas de género/director/colaboraciones/conexiones correctas y exportación de características ejecutada.
- Durante la prueba se identificó una diferencia de interfaz: la vista Workspace no mostraba el editor; se resolvió entrando en **Go to old browser**. No se modificaron `pixi.toml` ni los entornos comunes.

### Pendientes posteriores

- Revisar el apéndice durante la preparación de la clase y decidir si se mantiene como lectura/actividad no evaluable.
- Preparar la demostración y comprobar que la mini-tarea cabe en una sesión de clase.
- Conservar una copia local del fixture y de los bloques Cypher para el aula.
- La interfaz reciente de Neo4j puede abrir Workspace sin editor multilínea; la guía debe indicar **Go to old browser** para usar el editor Cypher clásico.
- Durante la prueba, Neo4j mostró un error al ejecutar una línea `FOR ...` aislada; se aclaró en la guía que cada restricción debe pegarse y ejecutarse como sentencia completa `CREATE CONSTRAINT ... FOR ...`.
- La exportación CSV requiere ejecutar la consulta de características, cambiar a vista `Table` y usar el icono de descarga situado arriba a la derecha del marco de resultados; se aclaró en la guía.
- Confirmada por el usuario la descarga del CSV de características; queda validado el puente Neo4j → tabla reutilizable para ML.
- Documentada una variante posterior para consultar Neo4j desde Python con el driver oficial `neo4j`; se recomienda una feature/entorno `ud3-graph` en lugar de cargarlo en `base` para todo el alumnado.

### Fuera de alcance por ahora

- No añadir Neo4j al entorno Pixi común.
- No rehacer P2/P3, introducir GNN/GraphRAG ni convertir el grafo en requisito del curso.

## Cierre — 2026-08-12 (variante Python del apéndice de grafos)

### Hecho

- Documentada la instalación opcional del driver oficial `neo4j` para consultar Neo4j desde Python.
- Documentada la alternativa recomendada `ud3-graph`, separada del entorno común, con ejemplo de conexión, `verify_connectivity()`, ejecución de Cypher y conversión a pandas.
- Confirmado que añadir el driver no instala el servidor: Neo4j continúa ejecutándose aparte mediante Docker.

### Pendientes reales

- No modificar `pixi.toml` hasta decidir que la variante Python se impartirá realmente.
- Antes de clase, conservar el fixture y los bloques Cypher; preparar la demostración y ajustar la mini-tarea a una sesión.
- Mantener como opcional la validación multiplataforma y cualquier ampliación posterior.

## Continuación — 2026-08-18 (consolidación del apéndice de grafos)

### Hecho

- Versionado el apéndice `03-machine-learning/01-teoria/apendice-dataset-grafos.md`, que hasta entonces estaba sin trackear (`??`) y no se habría distribuido con el repositorio.
- Incluidos en el mismo commit los dos enlaces que lo referencian: `03-machine-learning/01-teoria/README.md` (fila 12 del índice) y `03-machine-learning/01-teoria/08-guia-dataset-peliculas-que-hacer.md` (sección Herramientas).
- Commit: `ce0acdd` (`docs(ud3): add optional Neo4j/Cypher graph appendix`).

### Pendiente real

- Preparación de aula (demo y mini-tarea en una sesión, conservar fixture/Cypher), pendiente de la fecha de impartición.
- El `environment.yml` raíz sigue sin trackear por ser de otro bloque (auditoría de entorno); no se ha incluido en este commit.

## Continuación — 2026-08-18 (kit de aula del apéndice de grafos)

### Hecho

- Creado el kit de aula `03-machine-learning/03-practicas/actividades/grafo-peliculas/`:
  - `README.md`: inventario del kit y checklist de preparación docente;
  - `mini-tarea-alumnado.md`: ficha del alumnado de ~50 min (tareas 1-4 ejecutables y tarea 5 de reflexión) con valores de autocomprobación;
  - `fixture/movies_graph.csv`: copia local del fixture (8 filas, 4 películas);
  - `cypher/00-restricciones.cypher`, `01-carga.cypher`, `02-consultas-ejemplo.cypher`, `03-caracteristicas.cypher` (públicos);
  - `demo-profesor.md` y `cypher/04-mini-tarea-solucion.cypher` quedan como **material docente local no versionado** (reglas `*profe*` y `*-sol*` del `.gitignore`), coherente con la política del repo; no se enlazan desde material público.
- Añadida excepción en `.gitignore` para versionar `fixture/movies_graph.csv` (mismo patrón que `boston-housing/data/housing.csv`).
- Enlazada la mini-tarea desde la secuencia didáctica del apéndice `03-machine-learning/01-teoria/apendice-dataset-grafos.md`; el guion docente y las soluciones se referencian solo de forma textual.
- Commits: `9fd99be` (`docs(ud3): add classroom kit for Neo4j graph appendix`) y `03cb640` (`fix(ud3): keep teacher-only graph kit material local`).
- Verificados `mkdocs build --strict` y el comprobador público de navegación (12 unidades, 60 secciones, cero enlaces rotos).

### Pendiente real

- Preparación de la clase propiamente dicha cuando haya fecha de impartición (arrancar contenedor, cargar fixture, repasar resultados esperados).
- La variante Python (`ud3-graph`) sigue sin decidirse para el curso; no se toca `pixi.toml` hasta esa decisión.

## Continuación — 2026-08-18 (ruta programática de grafos y cierre del punto UD4)

### Hecho

- Cerrado el punto "decidir el destino de `used-cars-dl-tabular`, `boston-housing` y `blackfriday`": ya estaba resuelto en `04-deep-learning/00-decisiones-reorganizacion.md` y `00-pendientes-revision.md`. Las tres se mantienen en UD4 (práctica documental, práctica documental, recurso opcional) y no pasan a evaluables reproducibles salvo necesidad real durante el curso.
- Implementada la **ruta programática** de Neo4j, que es el objetivo del módulo (Programación de IA):
  - `pixi.toml`: añadida la feature `ud3-graph` con `neo4j-python-driver = ">=6,<7"` (en conda-forge el paquete se llama así; en PyPI `neo4j`) y el entorno `ud3-graph = ["base", "ud3", "ud3-graph"]`.
  - `03-machine-learning/02-ejemplos/grafo-peliculas-python/`: ejemplo `grafo_a_ml.py` + `README.md` que consulta Neo4j, convierte a pandas y alimenta un `KMeans` de scikit-learn con las características del grafo.
  - Apéndice: la sección 5 pasa de "variante posterior" a "ruta programática" recomendada, con el paquete conda-forge correcto y el ejemplo.
  - Mini-tarea: añadida ampliación programática opcional; kit README actualizado.
- Validación funcional: contenedor `neo4j:5.26-community` arrancado, restricciones y fixture cargados (4 películas), `grafo_a_ml.py` ejecutado de extremo a extremo con características coincidentes y clústeres reproducibles (`random_state=42`). Fallo controlado sin `NEO4J_PASSWORD` comprobado (exit 2). Contenedor detenido después de la prueba.
- `pixi.lock` regenerado para las cuatro plataformas con la nueva feature.
- Gotcha documentado en apéndice y kit: al montar una carpeta del host como `/var/lib/neo4j/import`, la imagen Neo4j cambia su propietario al UID 7474 y bloquea el acceso del usuario; restaurar con `sudo chown -R $(id -u):$(id -g)` al terminar o montar una copia desechable. Ocurrió en esta validación y se resolvió con un contenedor root.

### Pendiente real

- El día de la clase de grafos: arrancar el contenedor, cargar el fixture y repasar `demo-profesor.md`.
- Validar la reconstrucción de `ud3-graph` en Windows/macOS cuando haya equipos (no bloqueante).

## Cierre de sesión — 2026-08-22 (repositorios, publicación y sincronización)

### Hecho

- [x] Confirmado `graphify` instalado y ejecutado en este proyecto: versión `0.9.46`, corpus de 564 archivos, 2.655 nodos, 3.508 aristas y 332 comunidades.
- [x] Creado el repositorio privado docente `IES-Rafael-Alberti/programacion-inteligencia-artificial-docente`.
- [x] Subida la rama docente local `teacher` al repositorio privado como `main`.
- [x] Incorporados al repositorio privado la planificación, el material `99-profesor`, el archivo histórico, Graphify, `environment.yml`, las notas de continuidad y la estrategia de trabajo.
- [x] Excluidos del repositorio privado los secretos de `99-sensible`, entornos instalados, `site`, configuración local del agente y el notebook docente de 225 MB rechazado por el límite de GitHub; este último permanece local.
- [x] Verificado que el repositorio público del alumnado sigue siendo `origin/main` y que GitHub Pages conserva el workflow configurado.
- [x] Corregidos los enlaces de recursos de UD3 y UD10 y publicado el arreglo en `origin/main`.
- [x] Workflow de GitHub Pages completado correctamente en el commit `27ae2799`; navegación validada: 12 unidades, 60 secciones, 55 destinos y 5 secciones explícitamente sin material.
- [x] Documentada en `ESTRATEGIA_REPOSITORIOS.md` la estrategia de dos remotos, publicación selectiva, trabajo con dos ordenadores, Unison y disco duro.
- [x] Configurada la rama local `main` para seguir `origin/main`; `teacher` sigue `teacher/main`.

### Pendientes reales

- Ningún pendiente técnico bloqueante de esta sesión.
- Antes de cambiar de ordenador, ejecutar Unison con editores, Jupyter, Pixi y Git cerrados, revisar las propuestas y después actualizar GitHub en el equipo receptor.
- Mantener como tareas de curso las comprobaciones Windows/macOS y la preparación de aula del apéndice de grafos; no bloquean la reorganización.

### Siguiente paso recomendado

En la próxima sesión, comprobar el resultado de la copia Unison y continuar trabajando desde `teacher`. Pasar cambios a `origin/main` sólo mediante selección explícita de archivos públicos, validación MkDocs y comprobador de navegación.


## Revisión — 2026-09-30 (Graphify, Moodle y orden de Python)

### Comprobado

- [x] Revisados `graphify-out/graph.json`, la hoja de ruta, la checklist Moodle, el paquete inicial y los índices y contenidos de teoría UD1. No se ha accedido a Moodle ni se ha publicado ningún recurso en esta revisión.
- [x] El JSON actual conserva 2.655 nodos, 3.508 aristas, 332 comunidades y 62 hiperconexiones: cero extremos ausentes en aristas e hiperconexiones y cero rutas de origen inexistentes. La cifra histórica de 423 no describe este JSON. `built_at_commit` apunta a `fb91cdcd` (2026-08-18); la fecha reciente del archivo no garantiza una extracción reciente.
- [x] El grafo no contiene nodos de origen para `00-planificación/CHECKLIST_MOODLE_UD1_2026_2027.md` ni `Moodle/00-inicio-ud1/README.md`; estos documentos deben consultarse directamente. La CLI Graphify no está disponible en el entorno revisado; se inspeccionó el JSON sin instalar ni regenerar nada.
- [x] Localizado el plan de publicación en `00-planificación/CHECKLIST_MOODLE_UD1_2026_2027.md` y su inventario de 10 archivos en `Moodle/00-inicio-ud1/README.md`. El paquete es de arranque, no reúne toda la teoría ni todos los notebooks UD1.
- [x] La única importación Moodle explícitamente registrada en esa checklist es el diagnóstico técnico inicial, no evaluable. El resto de las casillas de publicación siguen sin confirmar: preparar PDFs o publicar en GitHub Pages no demuestra una subida a Moodle.
- [x] La dosificación documentada consiste en publicar el siguiente notebook tras completar el inicio y abrir evaluación sólo con enunciado, rúbrica y plazo. No se ha encontrado una justificación técnica para retener toda la documentación de consulta de Python.
- [x] Detectada una incoherencia real en `01-fundamentos-python/01-teoria/05-guia-numpy-jax.md`: es una guía heredada de NumPy/Pandas, no una explicación de JAX; menciona notebooks con nombres antiguos. El commit `6e48e0df` renombró la guía semanal y la introducción NumPy sin cambiar sus contenidos. El índice actual coloca rendimiento (`05`) antes de introducción NumPy (`06`) y usa esa misma guía como apoyo de JAX (`08`).

### Recomendación pendiente de confirmación

- [ ] Publicar ya la documentación de consulta de Python y los ejemplos guiados destinados al alumnado, manteniendo el ritmo de trabajo indicado en clase. No incluir soluciones, `99-profesor/`, GIFT con respuestas ni abrir futuras tareas evaluables automáticamente.
- [x] Corregida la guía heredada y alineada la secuencia: teoría `05-numpy-introduccion.md` + notebook `05_numpy_fundamentos.ipynb` → `06_numpy_rendimiento.ipynb` → broadcasting `07` → guía `08-guia-numpy-jax.md` y notebook JAX `08`. La guía explica la mejora posterior a NumPy, sin presentar Pandas como contenido del bloque.
- [x] Actualizados el índice activo de teoría y los títulos de los notebooks renumerados. No se encontraron referencias a estas cuatro rutas antiguas en el guion docente, checklist Moodle o inventario del paquete inicial: sus 10 archivos de arranque no incluyen los materiales renombrados, por lo que no necesitan regenerarse.
- [ ] Confirmar con el docente o mediante acceso autorizado qué archivos están realmente visibles en Moodle; después actualizar la checklist y registrar fecha y alcance de publicación. La validación de los GIFT base UD1/UD2 sigue pendiente, pero no se atribuye a mantenimiento sin verificarlo.

### Rutas y siguiente paso

- [x] Revisión independiente de los cambios aprobada para consolidación docente; publicación web aún requiere build estricto y comprobación de navegación.
- [x] Generados 12 PDFs de teoría y recursos de consulta de Python UD1 en `Moodle/01-ud1-documentacion-python/`, con índice de fuentes y destinos. Se preservan los Markdown originales; no se convierten notebooks, ejercicios, evaluación ni documentos ajenos a Python.
- [ ] Subir los 12 PDFs de consulta de Python a Moodle y verificar su visibilidad con una cuenta de alumnado; la generación local no equivale a publicación.
- [ ] Antes de publicar el notebook `08_introduccion_jax_comparativa.ipynb`, ajustar el benchmark: tipos numéricos equivalentes en NumPy/JAX y tamaño de arrays adecuado para equipos de aula. Es una incidencia preexistente y no bloquea publicar la documentación teórica de consulta.
- Rutas modificadas: `ESTADO_ACTUAL_Y_PENDIENTES.md`, `01-fundamentos-python/01-teoria/README.md`, teoría NumPy `06` → `05`, guía NumPy/JAX `05` → `08`, notebook fundamentos `06` → `05` y notebook rendimiento `05` → `06`. El grafo y los archivos Moodle de arranque se han conservado.
- Siguiente paso recomendado: revisar la corrección NumPy/JAX y confirmar la publicación de consulta completa; después preparar el inventario ampliado Moodle y comprobarlo con una cuenta de alumnado. La subida real sigue pendiente.
- Las menciones a mantenimiento en cierres históricos describen su fecha de registro, no un bloqueo vigente. Para el estado actual prevalece esta revisión y los pendientes de cabecera.

- [x] Validaciones locales: notebooks renombrados parsean como JSON y conservan las celdas de código y sus salidas; enlaces locales de la guía y destinos del índice comprobados, sin referencias antiguas en documentos activos. `git diff --check` sin errores. Graphify no se actualiza porque su CLI no está disponible; sus rutas NumPy renombradas quedan pendientes de refresco.
