# Relevo del capstone Películas — cambio de ordenador (23/12/2026)

> **Decisiones posteriores (24/12):** (1) test de clasificación opcional para entregar; solo con nivel avanzado y test válido se opta a 1/1. Sin test o con test inválido, máximo 0,75, aplicando la rúbrica a evidencias fiables y reconociendo la explicación del fallo como comprensión, sin validar métricas contaminadas, sin deducción adicional ni afectar regresión. (2) Autoetiqueta valorada por descriptores, sin puntos fijos; las métricas contaminadas no cuentan. (3) Preguntas individuales en un único cuestionario de ensayos comunes (cuatro desde el 25/12: tres derivadas de las entregas más la de IA), respuesta individual, sin nota propia. (4) Acreditación individual por CE con regla de atribución y registro por estudiante y CE. (5) Política de entrega, retrasos y no entrega: registro del estado remoto al cierre como prueba de disponibilidad, reenvíos hasta el cierre, −0,5 por retraso de hasta 48 h, contacto y 3 días lectivos antes de registrar la tarea como no presentada, excepciones documentadas. (6) Ponderación de CE: todos iguales, media aritmética dentro del RA, sin desglose numérico por CE. (7) Cuestionario de IA (25/12): el cuestionario único pasa a cuatro preguntas de Ensayo; la cuarta, individual, sobre el propio uso de IA —un uso concreto, qué aportó, cómo se comprobó, qué se cambió— o la justificación del no uso; sin peso propio, cuenta como evidencia solo si demuestra algo pertinente; el régimen de IA del enunciado se etiqueta «libre con bitácora», sin cambiar reglas de fondo. (8) Otros incumplimientos (25/12, noche): regla de cuatro familias —calidad/forma por rúbrica sin penalización aparte; ausencias de evidencia individual sin deducción y sin acreditar lo no demostrable; integridad (copia entre equipos o trabajo presentado como propio) sin contar la evidencia copiada y con única deducción de escala paralela al test (0,5 explicada / 1 disimulada, mínimo 0 en el bloque); logística con aviso y corrección en plazo, claves rotadas de inmediato—. (9) Fechas, visibilidad y parejas (25/12, noche): evaluación del módulo el 4/02/2027, notas 24 h antes; presentación en clase el lunes 11/01 (primer día de clase; 7 y 8 festivos provinciales en Cádiz); entrega abierta desde la publicación; cierre el miércoles 27/01/2027 a las 23:59; parejas creadas ya por sorteo aleatorio con semilla fija, anunciadas junto al programita que genera el sorteo para verificación del alumnado; rama alternativa indicada en el README (y opcionalmente en la entrega). Detalle y siguiente paso en la sección 13 y en la hoja de ruta.

> **Actualización al retomar en `manwe` (23/12, histórica):** `teacher` en `3f7b86ff` y ZIP vigente cotejado por SHA-256 y tamaño. El profesor confirmó la actualización de la bóveda y Unison, y aprobó solo los §§ 2.1–2.2 de la propuesta: suma de los cinco criterios con decimales y, para el uso indebido del test de regresión, nivel con las demás evidencias seguido de una sola deducción (hasta 0,5 o 1; mínimo 0 en el bloque). Se ha incorporado al borrador. Entonces se aplazó el test de clasificación; véase la decisión posterior. Las secciones inferiores describen el relevo original; prevalece esta actualización y la hoja de ruta. Sin publicación ni reapertura del test.

> **Documento docente privado. No publicado, no distribuible al alumnado.**
> **Fecha:** 23/12/2026. **Objetivo:** permitir continuar el trabajo del capstone en otro ordenador **sin desviaciones**: este documento solo contrasta hechos verificados contra los ficheros actuales y deja las decisiones abiertas donde están. No aprueba, no impone y no fija nada nuevo.
>
> **Nota de privacidad:** este documento no contiene nombres, correos, identificadores de alumnado ni notas. Aunque `03-machine-learning/99-profesor/` está ignorada por defecto, este relevo y la propuesta de evaluación se han incorporado explícitamente a Git docente. Viajan por el remoto privado; jamás deben publicarse en el repositorio público.
>
> La fuente de verdad sigue siendo `ESTADO_ACTUAL_Y_PENDIENTES.md` (raíz del módulo). Si algo de este relevo contradice la hoja, manda la hoja.

---

## 1. Estado de transporte — Git docente verificado; Unison pendiente

Hechos verificados en este equipo con `git status --short` y `git log`, sin hacer `fetch` ni `push`:

- La rama activa es **`teacher`**. El enunciado renombrado, el kit corregido, sus pruebas, las referencias, la propuesta y este relevo se consolidaron en `e74c5da5`, subido y comprobado en `teacher/main` del remoto docente.
- **Siguen otros cambios previos sin consolidar**, ajenos al alcance de este relevo; no se han descartado ni incluido automáticamente.
- El commit principal está en el remoto docente; verificar en destino que se recupera ese commit y las actualizaciones posteriores de este relevo.
- El ZIP no viaja por Git: el profesor ha indicado que se transporta por **Unison**. Antes de trabajar en destino, comprobar rama, commit y hash del ZIP.

## 2. Rama y remotos

Según `ESTRATEGIA_REPOSITORIOS.md` y `git remote -v` (verificado):

- **`teacher`** (rama local, fuente de verdad docente) → remoto **`teacher`**: `https://github.com/IES-Rafael-Alberti/programacion-inteligencia-artificial-docente.git` (repositorio **privado del profesorado**).
- **`origin`** → `https://github.com/IES-Rafael-Alberti/programacion-inteligencia-artificial.git`: repositorio **público del alumnado**.
- Regla innegociable: **el repositorio público jamás recibe** `99-profesor/`, `00-planificación/`, la hoja de ruta, la propuesta de evaluación, este relevo, el kit, guiones ni GIFT. La publicación a `origin/main` solo por exportación filtrada y revisada según `ESTRATEGIA_REPOSITORIOS.md`. La rama local `public-students` es instantánea de preparación, no rama de trabajo.

## 3. Copia en disco obsoleta al último control

- El disco duro era el canal de copia de seguridad entre equipos (Unison manual). **Al último control registrado, la copia de disco está obsoleta**: el protocolo de sincronización (`../00-dia-a-dia/PROTOCOLO-SINCRONIZACION.md`, «Incidencia abierta del 25/11») deja constancia de que los repositorios de casa y disco quedaron en estados distintos y por revisar, y no consta en la hoja que se haya conciliado después.
- Por tanto **no se puede usar el disco como vía de transporte del relevo sin más**: montarlo no equivale a sincronizar. Si se usa, antes ejecutar el protocolo Unison manual (comparar, decidir dirección por fichero, preservar ambas versiones en colisión, revisar Git por repositorio) y registrar qué queda sin conciliar. Verificar en el equipo destino que los ficheros clave de este relevo están presentes y coinciden, sin presuponerlo.

## 4. Restricciones Syncthing (bóveda del día a día)

- La carpeta `00-dia-a-dia/` (en `Modulos/`, fuera de este repositorio) se sincroniza con **Syncthing**, no con Unison: escritorio de casa, móvil y portátil del instituto escriben sobre los mismos ficheros. No renombrar para ordenar y **no borrar un `*.sync-conflict-*` sin compararlo antes**.
- **La bóveda no ha registrado los acuerdos del capstone del 21–23/12**: sus últimas menciones al capstone son del 16/12. La hoja lo registra como «Bóveda pendiente de actualización». **No escribir en la bóveda** (`POR-DONDE-VAMOS.md`, `TAREAS.md`, diarios) hasta que el profesor confirme que el intercambio de Syncthing entre dispositivos es seguro. Este relevo tampoco la toca.
- La bóveda lleva solo la línea de estado; el detalle manda en `HORIZONTE.md` y en `ESTADO_ACTUAL_Y_PENDIENTES.md`.

## 5. Ficheros del relevo y transporte

El relevo, la propuesta, los scripts, las pruebas y las referencias se incluyen explícitamente en Git docente pese a las reglas de exclusión. El ZIP y su comprobante siguen fuera de Git y viajan por Unison. Verificar todo en destino:

| Fichero | Papel |
|---|---|
| `03-machine-learning/99-profesor/RELEVO-CAPSTONE-PELICULAS.md` | este documento |
| `03-machine-learning/99-profesor/PROPUESTA-EVALUACION-CAPSTONE-PELICULAS.md` | propuesta de evaluación privada (sección 10) |
| `03-machine-learning/99-profesor/kit-movielens-aula/capstone-movielens-aula.zip` (+ `.sha256`) | kit de aula con el dataset, 238 990 482 bytes (sección 8) |
| `03-machine-learning/99-profesor/kit-movielens-aula/` (scripts, guías, `REFERENCIA-*.json`, `REGISTRO-AULA.md`) | kit docente; los ficheros de la carpeta **sí** están versionados salvo el ZIP y lo ignorado |
| `03-machine-learning/99-profesor/kit-movielens-aula/pruebas_entrenar_movielens.py` | 36 pruebas del kit (fuera del ZIP) |

Otros ignorados por Git y relevantes: `Moodle/`, `INFORME_COPIA.md`, `00-planificación/` (salvo excepciones puntuales), `graphify-out/` está versionado pero solo en docente.

## 6. Cronología de las decisiones finales (contrastada con los ficheros actuales)

Todo lo siguiente está registrado en la hoja de ruta y en el borrador del enunciado; se cita, no se reabre:

- **21/12 — Tarea y datos:** una sola tarea integradora antes de redes neuronales, con etapas CRISP-DM 1–8 documentadas; sin despliegue. Dataset MovieLens 32M completo entregado desde el principio (la reserva del test es metodológica, no de acceso). Cortes temporales comunes: entrenamiento antes de 01/01/2022 00:00 UTC, validación hasta antes de 01/01/2023 00:00 UTC, test desde ahí; recuentos del ensayo 30 293 045 / 913 105 / 794 054. Recorrido en 8 pasos con referencias, modelo con información del usuario y evaluación única en test.
- **22/12 — Perfiles, decisión final del profesor (sustituye la indicación intermedia de elegir un solo camino):** los **perfiles congelados** (calculados solo con entrenamiento, sin actualizar con validación ni test) son la **base común obligatoria**. El recorrido de **perfiles progresivos** (información estrictamente anterior a cada predicción) es **adicional y voluntario, solo después de completar el congelado**, con documentación expresa. **No se anuncian puntos** por el progresivo: las ampliaciones puntuadas siguen siendo clasificación y clustering; no usar test para reelegir o reajustar el modelo principal. Los agregados de todo el entrenamiento no equivalen a simulación histórica fila a fila y no deben presentarse como tal. La evaluación concreta del recorrido adicional queda pendiente de decisión docente. Un eventual reconocimiento discrecional a quien haga ambos es mera consideración del profesor, **no decisión ni promesa**, y solo consta en la hoja. Incorporado al enunciado y a `docs/protocolo.md`.
- **22/12 — Reparto 8 + 1 + 1:** hasta 8 por el recorrido obligatorio de regresión (2 problema/datos/preparación + 3 referencias/modelo + 3 evaluación/reflexión), hasta 1 por clasificación de valoraciones observadas (umbral acordado: ≥ 4 estrellas «altas») y hasta 1 por clustering de películas con información de entrenamiento. Quien no haga ampliaciones opta como máximo a 8. Descriptores de los cinco criterios aprobados el 22/12, incluidos los tres niveles inferiores de los dos primeros.
- **22/12 — Preguntas individuales después de la entrega:** el profesor **ya decidió** hacer preguntas a cada estudiante sobre su propio proyecto después de la entrega, durante la ventana de corrección, como verificación de comprensión individual. Pendientes solo **operativa, canal y valor probatorio**. No crea defensa oral con formato fijo ni requisito de entrega nuevo.
- **22/12 — Fecha pospuesta:** previsión de presentar el proyecto en Moodle para lectura anticipada durante las vacaciones (sin exigir trabajo en ese período) y **fijar el plazo de entrega después de vacaciones**. Sin fecha fijada; pendiente revisar y aprobar el borrador antes de distribuirlo.
- **22/12 — Nombre del enunciado:** `ProyectoIntegrador_AnalisisValoracionesPeliculas.md`, en `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/`, nombre exclusivamente ASCII (evita el problema de codificación pendiente en Windows). El README orienta y enlaza, no sustituye al enunciado.
- **22/12 — Rutas aprobadas:** `docs/analisis.md` (índice), `docs/preparacion.md` (etapas 1–3), `docs/modelado.md` (etapas 4–5 con comparaciones en validación), `docs/evaluacion.md` (etapas 6–8, con la elección), `docs/individual/<nombre-apellidos-sin-tildes-ni-espacios>.md`, `docs/ampliacion-1-resultados.md` y `docs/ampliacion-2-resultados.md` (solo si se hace cada ampliación; sustituyen la idea retirada de `docs/ampliaciones.md`), `docs/uso-ia.md` (trazabilidad común). Código: `notebooks/` para exploración y análisis ejecutable, `src/` solo para código reutilizable extraído (ya incluye `src/movielens_split.py`); no se obliga a código nuevo en `src/`. No versionar MovieLens ni los CSV generados. Los ficheros `docs/…` de entregas del alumnado **no se crean**: son entregas.

## 7. Trabajos realizados y su evidencia

| Trabajo | Evidencia |
|---|---|
| Plantilla autónoma verificada (22/12) | `plantilla-capstone/` con `src/movielens_split.py`; 13 pruebas sintéticas OK en Linux; partición re-ejecutada con ruta con espacios (47,10 s, recuentos idénticos); saneamiento documental del 22/12 tarde |
| Enunciado y rúbrica en borrador (22/12) | `ProyectoIntegrador_AnalisisValoracionesPeliculas.md`: 8 etapas, checklist, rúbrica 8+1+1, correspondencia orientativa RA2.c/d/e; descriptores aprobados |
| Flujo integral con datos reales (22/12, tarde) | Script auxiliar en `/tmp/opencode/pia-integral-20261222/` (temporal, sección 9): mecánica de los pasos 4–7, **no conforme por autoetiqueta** (sección 8) |
| Variante LOO y revisión independiente (22/12) | `/tmp/opencode/pia-integral-20261222/flujo_integral_loo.py` + `pruebas_loo.py` (31 pruebas) + `resultado-flujo-integral-loo.json`; nunca abre test |
| Corrección trasladada al kit (22/12 noche) | `kit-movielens-aula/entrenar_movielens.py` con residuos leave-one-out; revalidación solo train/validación sin abrir test; `REFERENCIA-MODELO-LINUX.json` nuevo |
| Espionaje de apertura corregido y ZIP regenerado (23/12) | `pruebas_entrenar_movielens.py` corregido (intercepta `io.open` y `builtins.open`); **36 pruebas superadas** (exit 0, re-ejecutadas el 23/12 para este relevo); ZIP regenerado entrada a entrada preservando `ml-32m.zip` byte a byte |
| Referencias antiguas marcadas | `REFERENCIA-MODELO-LINUX-no-conforme.json` conserva el ajuste antiguo autoetiquetado como histórico; **no confundir** con la referencia vigente |

## 8. Riesgo de autoetiqueta: detectado, corregido en el kit, 36 pruebas

- **Hallazgo (22/12):** en la fase B del flujo integral y en el ajuste del kit, el residuo de entrenamiento se calculaba contra medias de película y global **que incluían la propia fila** — autoetiqueta, exactamente la contribución de cada ejemplo a sus propias características que el enunciado pide evitar y explicar.
- **Corrección en el kit (22/12 noche):** residuos **leave-one-out por fila** en `entrenar_movielens.py`; casos borde sin datos inventados (película con una sola observación decae en el prior global LOO; entrenamiento de una fila sin media global LOO, contabilizado sin fabricar residuos; usuario visto sin perfil computable recibe ajuste neutro; entrenamiento vacío rechazado). El LOO **no es cronológico** (cada fila usa el resto del entrenamiento, incluidas filas posteriores) y no sustituye al corte temporal; los agregados totales para predecir validación se mantienen (perfiles congelados).
- **Pruebas:** `pruebas_entrenar_movielens.py` — **36 pruebas superadas** (exit 0, Linux; re-ejecutadas el 23/12). Incluyen LOO verificado número a número contra la variante antigua, test excluido de las estadísticas, y espionaje de apertura que confirma que el programa solo abre el ZIP sintético y ningún fichero de test.
- **Revalidación con datos reales, solo train/validación, sin abrir test:** recuentos idénticos (30 293 045 / 913 105 / 794 054); RMSE de validación: base 1,009815 (idéntica, no depende del ajuste) y modelo 0,986253; con historial 0,956562 → 0,877609 (296 549); sin historial 1,034453 (616 556, modelo idéntico a base); diagnósticos LOO 1,058798 / 0,958653. Efecto de la corrección pequeño, como se anticipó. Todo en `REFERENCIA-MODELO-LINUX.json` (leído y contrastado para este relevo).
- Las cifras antiguas del ajuste de usuario (0,986 / 0,878 en validación; 0,943 / 0,860 / 0,968 en test) corresponden al **flujo no conforme** y **no valen como evaluación final fiable**; la referencia antigua se conserva renombrada como `-no-conforme`.

## 9. Datos reales temporales: no garantizados; el equipo destino debe verificar

- `/tmp/opencode/pia-integral-20261222/` (flujo integral, variante LOO, `resultado-flujo-integral.json`, `resultado-flujo-integral-loo.json`, partición) y el directorio del primer ensayo (`/tmp/opencode/pia-movielens.SuhI2G/`) son **temporales, sin versionar y no garantizados**: en este equipo siguen presentes a 23/12, pero cualquier limpieza del sistema los elimina y **no se garantiza que existan ni en este equipo más adelante ni en el destino**.
- Reglas para el equipo destino: **no asumir que esos datos existen**; no usar los scripts ni los JSON de `/tmp` como base de trabajo sin releerlos; si se necesita regenerar la partición o el flujo, hacerlo desde el ZIP del kit verificando antes su SHA-256; la evidencia durable está en la carpeta del kit (`REFERENCIA-*.json`) y en la plantilla, no en `/tmp`.

## 10. Propuesta de evaluación: privada y parcialmente aprobada

- `03-machine-learning/99-profesor/PROPUESTA-EVALUACION-CAPSTONE-PELICULAS.md` (22/12) es un **documento docente privado**: ya están aprobadas la suma y la precedencia para regresión (§§ 2.1–2.2), y el test de clasificación (§ 2.3). También está aprobada la operativa de autoetiqueta (§ 3): detección y explicación valoradas por descriptores en problema, datos y preparación, sin puntos fijos, aunque no se resuelva; métricas y comparaciones contaminadas no válidas, evidencias fiables valoradas y sin deducción adicional por el mismo fallo. Quedan pendientes las preguntas post-entrega ya decididas (canal, momento, valor probatorio); checklist docente de trazabilidad individual; no entrega y cero (opciones sin decidir); ponderaciones de CE.
- **Nada de su contenido es vinculante** hasta que el profesor lo apruebe expresamente y se registre en la hoja. Los acuerdos vigentes (sección 6) se mantienen tal cual. Este relevo **no adopta ninguna** de esas propuestas.

## 11. Test reservado: ya consultado una vez y **no reutilizar para selección**

- El test **se abrió una sola vez**, en el ensayo integral no conforme del 22/12 (tarde). **No se ejecuta de nuevo**; cualquier revalidación se limita a validación.
- Sus resultados (RMSE 0,943 global, MAE 0,717; con historial 0,860 sobre 188 022; sin historial 0,968 sobre 606 032) quedan registrados como salida de un flujo **no conforme** y **no valen como evaluación final fiable**.
- Coherente con lo acordado: el test no puede usarse para **volver a seleccionar ni ajustar** el modelo principal, ni en el recorrido obligatorio ni en el progresivo. En el kit, del test solo se lee la marca temporal para el recuento, nunca sus valoraciones.

## 12. ZIP del kit: hash vigente y **no confundir con antiguos**

Verificados el 23/12 con `sha256sum` y `stat` sobre el fichero actual, y coincidentes con `capstone-movielens-aula.zip.sha256`:

| ZIP | Tamaño | SHA-256 | Estado |
|---|---|---|---|
| `capstone-movielens-aula.zip` (regenerado 23/12) | **238 990 482 bytes** | **`2d242c71ba461e21f2b4717ca181062fdbed2c2f44efde3f0baf370aca11a4d2`** | **vigente**: scripts corregidos (LOO), guía y registro actualizados |
| ZIP del kit anterior (22/12) | 238 983 225 bytes | `ac1cf338…80efb` | **obsoleto**: contenía scripts no conformes; no usar |
| `ml-32m.zip` oficial GroupLens | 238 950 008 bytes | `e4a68655d7386b8f95f2f2424b2ff975dfdd15ffd59e0d864a14dca43e99d6ee` | dataset original; va **dentro** del kit ZIP intacto byte a byte |

En el equipo destino, antes de usar el kit: `sha256sum -c capstone-movielens-aula.zip.sha256` y comprobar tamaño y hash contra esta tabla. Si no coincide, no es el paquete vigente.

## 13. Próximo paso concreto: revisión por un compañero y pasada de publicación

Ya se aprobaron la suma, la precedencia para regresión, el tratamiento del test de clasificación y la operativa de autoetiqueta (§§ 2.1–2.3 y 3) y, el 24/12, la operativa de las **preguntas individuales**, la **acreditación individual por CE**, la **política de entrega, retrasos y no entrega** y la **ponderación de CE**. El 25/12 quedaron decididos el **cuestionario de IA** (cuatro ensayos; el cuarto, individual, sobre el propio uso de IA, sin peso propio) con el régimen «libre con bitácora», el **tratamiento del resto de incumplimientos** en cuatro familias, y las **fechas y la visibilidad**: presentación en clase el lunes 11/01/2027 (primer día de clase; el 7 y el 8 son festivos provinciales en Cádiz), entrega abierta desde la publicación, **cierre el miércoles 27/01/2027 a las 23:59** (evaluación del módulo el 4/02; notas 24 h antes, el 3; corrección del 28/01 al 2/02 con cuestionario individual del 30/01 al 2/02) y la rama alternativa indicada en el `README.md`. Las parejas están sorteadas, cotejadas y **aprobadas por el profesor** (25/12): semilla fija **2027**, censo de **20 personas** —cotejado 20/20 con la lista oficial de Séneca `99-profesor/evaluaciones/2026-2027/Primera/Alumnos-PIA_2026_27.csv`; la hoja `Resumen_CE` del seguimiento usa seudónimos y no vale como censo—, orden por `sha256("2027:" + nombre)`, **10 parejas sin trío**; script verificable, parejas y revisión del censo en `03-machine-learning/99-profesor/sorteo-parejas-capstone/`, **fuera de Git por contener nombres de alumnado**, pendientes solo del anuncio en Moodle junto a la tarea al publicarse. La **política de cambios** quedó decidida e incorporada al enunciado (25/12): el sorteo es definitivo; cambio solo con causa razonada presentada como muy tarde el **miércoles 13 de enero** y decisión final del profesor —normalmente como intercambio entre dos parejas—, con los ajustes admitidos publicados junto a las parejas; y si una pareja deja de funcionar durante el proyecto, aviso cuanto antes y solución caso a caso, quedando la calificación individual (entrega propia, documento individual y cuestionario) capaz de dar notas distintas dentro de la pareja. El 25/12 por la noche quedaron además cerrados: la **verificación ejecutable de la plantilla** (13 pruebas OK, 0 enlaces rotos, ruta del `README.md` reproducida con el conjunto real y recuentos idénticos: 30 293 045 / 913 105 / 794 054), las **decisiones menores** (preguntas orientadoras del documento individual —«si tuvieras más tiempo…» y «qué harías distinto…»—; sin copia adicional del documento en Moodle; acreditación por CE registrada en la hoja `Registro_CE` del `SEGUIMIENTO_CURSO_PIA.xlsx`, una fila por estudiante y CE) y el **repositorio plantilla creado** en la organización del centro (`IES-Rafael-Alberti/plantilla-capstone-peliculas`, interno, marcado como plantilla, con el contenido en borrador; **sin publicar ni visible al alumnado**). El siguiente paso es la **revisión por un compañero** —dosier preparado en `03-machine-learning/99-profesor/REVISION-COMPANERO-CAPSTONE-PELICULAS.md`— y, con su resultado, la **pasada de publicación**: retirar las cabeceras de borrador (enunciado, README de la plantilla, protocolo y guías de ampliaciones), decidir la visibilidad definitiva del repositorio plantilla, crear la tarea en Moodle con el anuncio de las parejas y el script del sorteo, y pedir la autorización expresa de publicación y distribución. El ensayo en un puesto Windows sigue como recomendable y no bloqueante. Cada decisión que se adopte debe registrarse en `ESTADO_ACTUAL_Y_PENDIENTES.md` y, si cambia texto, en el enunciado, en un turno explícito.

Las demás alternativas y su estado están en la propuesta y en la hoja; no se aprueban por anticipado.

---

## Checklist mínima al llegar al equipo destino

1. `git switch teacher; git status --short; git log --oneline -3` — comparar con la sección 1; no asumir remotos al día (sin `fetch` previo no se sabe).
2. Verificar presencia de los ficheros de la sección 5 (no viajan por Git).
3. `sha256sum -c capstone-movielens-aula.zip.sha256` y tamaño 238 990 482 (sección 12).
4. Ejecutar `python3 pruebas_entrenar_movielens.py` (36 OK) y las 13 pruebas de la plantilla antes de usar nada.
5. No abrir `test.csv` ni reutilizar el test para seleccionar o ajustar (sección 11).
6. No escribir en la bóveda ni usar la copia de disco sin confirmar sincronización (secciones 3 y 4).
7. Continuar por la evaluación (sección 13), sin aprobar nada por encima del profesor.
