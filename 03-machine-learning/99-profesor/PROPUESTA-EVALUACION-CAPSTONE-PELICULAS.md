# Propuesta de evaluación — Capstone Películas (documento docente privado)

> **Documento privado del profesor. No publicado, no distribuible al alumnado.**
> **Fecha:** 22/12/2026. **Estado:** propuestas para revisión y decisión docente. Nada de lo que aquí se propone como *propuesta* está aprobado mientras el profesor no lo confirme y no se registre en la hoja de ruta.
> **Actualización 23/12:** el profesor aprobó únicamente los apartados 2.1 y 2.2: suma de los cinco criterios con decimales y precedencia de la deducción por uso indebido del test de regresión. Al fijar el nivel se valoran las demás evidencias sin validar el resultado contaminado; después se aplica una sola deducción, de hasta 0,5 si detecta y explica el error o hasta 1 si no lo detecta o presenta el resultado como válido, con mínimo 0 en el bloque. La clasificación (2.3) quedó aplazada entonces; véase la decisión posterior de 24/12. Las demás propuestas no se aprueban por esta decisión. El texto original siguiente se conserva como propuesta histórica.
>
> **Qué es y qué no es este documento:**
> - **No altera** el enunciado en borrador `03-machine-learning/03-practicas/midterm-capstone/Peliculas/plantilla-capstone/ProyectoIntegrador_AnalisisValoracionesPeliculas.md` ni ninguno de los archivos de la plantilla. El enunciado es la fuente de los acuerdos; aquí solo se contrasta con él y se proponen operativas pendientes.
> - **No aprueba criterios, descriptores, pesos, fechas ni reglas.** Los acuerdos vigentes se citan tal cual están registrados; las operativas que faltan se presentan como alternativas con sus ventajas e inconvenientes, sin imponer números ni reglas no acordadas.
> - **No sustituye** a la hoja de ruta `ESTADO_ACTUAL_Y_PENDIENTES.md`. La sección final devuelve un bloque listo para incorporar a esa hoja, porque la edición de la hoja corresponde a otro agente con exclusividad en este turno.
> - **No propone cambios silenciosos:** cada punto indica dónde está lo ya acordado (enunciado y hoja) y qué quedaría pendiente si se adopta una propuesta.

---

## 1. Marco ya acordado (se cita, no se propone de nuevo)

Todo lo siguiente está registrado en el enunciado en borrador y en `ESTADO_ACTUAL_Y_PENDIENTES.md` (sección «Capstone Películas — relevo para 22/12/2026»). Se lista solo para fijar la base de contraste y evitar reproponer lo decidido:

| Acuerdo vigente | Dónde está registrado |
|---|---|
| Reparto de la tarea: regresión hasta 8, clasificación hasta 1, agrupamiento hasta 1; sin ampliaciones el máximo es 8 | Enunciado, «Objetivo y alcance»; hoja, entrada «Reparto confirmado por el profesor (22/12)» |
| Reparto de regresión: 2 (problema, datos y preparación) + 3 (referencias y modelo) + 3 (evaluación y reflexión) | Enunciado, rúbrica; hoja, entrada «Reparto de regresión acordado (22/12)» |
| Niveles y porcentajes: Avanzado 100 %, Adecuado 75 %, En desarrollo 50 %, Muy incompleto 25 %, Sin evidencia evaluable 0 %, aplicados al máximo de cada criterio, también en ampliaciones (ejemplo en criterio de 2: 2 / 1,5 / 1 / 0,5 / 0) | Enunciado, «Rúbrica cualitativa»; hoja, entrada «Niveles acordados por el profesor (22/12)» |
| Descriptores de los cinco criterios aprobados (22/12), incluidos los tres niveles inferiores de los dos primeros criterios de regresión | Enunciado, rúbrica; hoja, entrada «Confirmación docente de los tres niveles inferiores (22/12)» |
| Uso de test para ajustar o seleccionar: fallo grave; penalización graduada dentro del bloque de evaluación y reflexión (máximo 3): hasta 0,5 si se detecta y explica, hasta 1 si no se detecta o se presenta como válido; son máximos, no descuentos automáticos; sin doble descuento, sin bloque negativo y sin anulación automática del proyecto | Enunciado, etapa 7; hoja, entrada «Uso de test para ajustar o seleccionar modelo (22/12)» |
| Autoetiqueta: exigencia incorporada; puntuación parcial si se identifica y explica el riesgo sin resolverlo correctamente, sin validar un modelo con fuga; sin puntos fijados | Enunciado, «Datos y protocolo común» y contenido de `docs/preparacion.md`; hoja, entrada «Puntuación parcial por análisis de autoetiqueta (22/12)» |
| Uso de IA: permitido como apoyo; una impresión de uso de IA no recorta la nota por sí sola; la comprensión se valora con evidencias individuales, reflexión personal y trazabilidad, pidiendo explicación si hace falta, reflejando lo observado en los criterios pertinentes | Enunciado, «Entrega principal»; hoja, entrada «Redondeo y uso de IA en la calificación (22/12)» |
| Redondeo: decimales en calificaciones intermedias (criterios, bloques y suma de la tarea); redondeo habitual solo en la nota final media que se introduce en plataforma; sin regla de nota mínima; pendiente el cero y la no entrega | Enunciado, «Redondeo acordado (22/12)»; hoja, entrada homónima |
| Entrega individual del enlace en Moodle; «sin entrega individual no hay nota», sin cero automático ni sanción por retraso; tratamiento pendiente | Enunciado, «Entrega principal»; hoja, entrada «Entrega y modalidad acordadas (22/12)» |
| CE separados de los puntos de la tarea: correspondencia cualitativa con RA2.c/d/e; ponderaciones de Séneca no se transfieren por defecto; pendientes ponderaciones de CE y revisión individual por CE | Enunciado, «Correspondencia orientativa de evidencias con RA y CE»; hoja, entradas de pendientes |
| Versiones de corrección: último commit anterior al cierre; procedimiento verificable de disponibilidad pendiente | Enunciado, «Entrega principal»; hoja, entrada «Versión de corrección acordada (22/12)» |

**Contraste:** no se detectan discrepancias entre estos acuerdos y el texto del enunciado en borrador. Las discrepancias conocidas ya están registradas como hallazgos en la hoja (sección «Hallazgos a revisar», 22/12) y se retoman abajo solo como contexto de las propuestas.

---

## 2. Propuesta de regla operativa de cálculo de la nota (PENDIENTE DE APROBACIÓN)

La hoja y el enunciado coinciden en que **todavía no existe una regla operativa completa para calcular la nota**. Esto es una propuesta de estructura de cálculo; no fija niveles ni penalizaciones nuevas, solo ordena cómo combinar lo ya acordado.

### 2.1. Fórmula propuesta (propuesta, no decisión)

1. Valorar cada uno de los cinco criterios con su descriptor y aplicar el porcentaje del nivel al máximo del criterio:
   - Regresión: `P1 ∈ [0, 2]`, `P2 ∈ [0, 3]`, `P3 ∈ [0, 3]`.
   - Clasificación: `C ∈ [0, 1]` si se realiza; 0 si no.
   - Agrupamiento: `A ∈ [0, 1]` si se realiza; 0 si no.
2. Nota de la tarea: `nota = P1 + P2 + P3 + C + A`, entre 0 y 10, con decimales conservados (redondeo ya acordado: solo en la nota final media de plataforma).
3. Las ampliaciones no realizadas aportan 0 y no condicionan el resto (ya recogido en el enunciado: quien no realice ampliaciones opta como máximo a 8).

**Ventaja:** mantiene separados los acuerdos ya registrados y no introduce reglas nuevas. **Inconveniente:** por sí sola no resuelve las dos interacciones que la hoja marca como hallazgos: el uso indebido de test y la operativa de autoetiqueta; para eso están 2.2 y 2.3.

### 2.2. Precedencia para evitar el doble descuento por uso indebido de test (propuesta, no decisión)

El hallazgo registrado en la hoja: los descriptores del bloque de evaluación y reflexión ya exigen «respeta test» (Avanzado) y «test reservado» (Adecuado), mientras la penalización graduada (hasta 0,5/1) se aplica «sin bajar automáticamente de nivel y volver a descontar por el mismo fallo». Un mismo fallo podría bajar el nivel por descriptor **y además** activar la deducción.

**Propuesta de procedimiento de cómputo (dos pasos, en orden):**

1. **Fijar el nivel del bloque de evaluación y reflexión valorando las demás evidencias** del bloque (métrica y elección, resultados, recuentos y desgloses, interpretación de diferencias y límites), **sin usar el respeto de test como criterio de nivel** cuando se haya detectado uso indebido de test. Es decir: al fijar el nivel, el uso indebido de test queda fuera de la lectura del descriptor.
2. **Aplicar después la deducción graduada** ya acordada (hasta 0,5 si se detecta y explica el error; hasta 1 si no se detecta o se presenta como válido), como máximo y no descuento automático, sin que la puntuación del bloque resulte negativa.

**Alternativa descartable y su inconveniente:** excluir literalmente «respeta test» de los descriptores del bloque editando el enunciado. Se descarta como vía silenciosa porque los descriptores están aprobados y modificarlos alteraría el enunciado; si el profesor prefiriera esa vía, sería un cambio de texto que exige decisión y registro explícitos, no una operativa de corrección.

**Tradeoff del procedimiento propuesto:** es coherente con la redacción actual («se valoran las demás evidencias») y no toca el enunciado; a cambio, obliga a documentar en la corrección por qué el nivel no incorporó el fallo de test (trazabilidad del graduidor, sección 6). Si no se aprueba, queda como está la hoja: riesgo de interpretación abierto, pendiente de decisión docente.

### 2.3. Test de clasificación: decisión aprobada (24/12)

El test es opcional para entregar la ampliación. Solo se opta a **1/1** con nivel avanzado y evaluación válida en test; sin test o con test inválido, máximo **0,75/1**, aplicando la rúbrica a las evidencias fiables. La explicación del fallo cuenta como comprensión; nunca se validan métricas contaminadas. No hay deducción adicional ni efecto sobre regresión. Las opciones siguientes son históricas, no la decisión adoptada.

La hoja señala que la penalización graduada está redactada **solo para el bloque de evaluación de regresión**, mientras el enunciado exige también respetar la reserva y selección previa del test de clasificación (evaluación opcional, bloque de máximo 1).

Opciones históricas, anteriores a la decisión:

- **Opción A — Analogía graduada dentro del bloque de clasificación:** aplicar el mismo sentido (hasta 0,5 del bloque si se detecta y explica; hasta 1 si no se detecta o se presenta como válido, con tope en el máximo del bloque de 1). *Ventaja:* simetría conceptual con lo acordado en regresión. *Inconveniente:* en un bloque de 1 punto la misma penalización absoluta pesa más que en uno de 3; habría que confirmar que el profesor acepta esa proporción.
- **Opción B — Mismo tope absoluto:** aplicar hasta 0,5/1 puntos de penalización a la nota total de la tarea cuando haya uso indebido del test de clasificación, independiente del bloque. *Ventaja:* refleja la gravedad del fallo con independencia de que la ampliación valga 1 punto. *Inconveniente:* crea una deducción fuera de cualquier bloque, algo que el marco acordado no contempla hoy.
- **Opción C — No graduar todavía:** mantener el respeto del test de clasificación como condición de calidad leída en los descriptores del criterio de clasificación (el 0,25/0,5 por comparaciones o explicaciones insuficientes) y dejar la penalización específica para decidir con el tratamiento de «otros incumplimientos», que ya está en pendientes. *Ventaja:* no introduce reglas nuevas sin acuerdo. *Inconveniente:* deja sin operativa concreta un caso que la hoja marca como hallazgo.

**Nota común a las tres:** sea cual se elija, no debe aplicarse doble descuento con el mismo razonamiento de 2.2 y tampoco conviene repetir aquí el debate de regresión: la decisión afecta a una ampliación opcional, no al recorrido obligatorio.

---

## 3. Autoetiqueta: operativa de la puntuación parcial (APROBADA 24/12)

Lo acordado: identificar y explicar la fuga de autoetiqueta sin resolverla correctamente permite **puntuación parcial por el análisis realizado**, sin validar un modelo con fuga y sin exigir la resolución como requisito nuevo. El profesor aprobó el 24/12 la lectura por descriptores siguiente, sin puntos fijos.

**Lectura operativa aprobada (sin puntos nuevos):**

1. **El análisis de autoetiqueta se valora dentro del criterio de problema, datos y preparación (máximo 2).** El descriptor ya recoge «incluidos autoetiqueta y casos sin historial» en el nivel Avanzado: quien identifica y explica el riesgo aunque no lo resuelva correctamente puede alcanzar el nivel que sus demás comprobaciones y justificaciones respalden, valorando el análisis como evidencia del criterio.
2. **El resultado afectado no se valida:** las métricas o comparaciones contaminadas por la fuga de autoetiqueta no son evidencias válidas en referencias y modelo ni en evaluación y reflexión. En la corrección se marcarán como no fiables; el resto de evidencias (otras comparaciones, desgloses, reflexión sobre la limitación) sí se valoran.
3. **Sin descuento adicional por la fuga en sí:** el fallo de resolverla no se penaliza como «otro incumplimiento» en esta operativa; la consecuencia es únicamente que lo afectado no es fiable y no suma como evidencia de calidad.

No se fija una fracción de puntos por este análisis; se aplican los descriptores existentes y se valoran las evidencias fiables.

---

## 4. Uso de IA: sin recorte por impresión (coherencia con lo acordado)

Lo acordado no recorta ni trunca la nota por la impresión de uso de IA. Lo que sigue es una propuesta de **cómo aplicarlo en la corrección**, no una regla nueva:

1. Si la trazabilidad (`docs/uso-ia.md` y la indicación individual) o la lectura del repositorio generan una impresión de uso extenso o poco transparente, **no se descuenta nada por esa sola apreciación**.
2. Se solicita al estudiante que **explique una decisión o un resultado** concretos (mecanismo ya previsto en el enunciado: «si hace falta, se solicitará al estudiante que explique una decisión o un resultado»).
3. Lo observado y lo resultante de esa explicación **se refleja en los criterios pertinentes** de la rúbrica: por ejemplo, comprensión limitada puede bajar el nivel de los criterios de referencias y modelo o de evaluación y reflexión, según qué evidencia esté afectada; la ausencia de reflexión personal propia afecta al documento individual y a la revisión individual por CE.
4. La impresión se registra en la corrección (qué se observó, qué se preguntó, qué se respondió) para que la nota tenga trazabilidad y sea defendible en revisión.

**Decidido (25/12):** el cuestionario posterior a la entrega incorpora una **cuarta pregunta de Ensayo**, individual, sobre el propio uso de IA: describir un uso concreto —qué aportó, cómo se comprobó, qué se cambió de lo aportado— o justificar el no uso. **Sin peso propio**: la respuesta cuenta como evidencia solo si demuestra algo pertinente, igual que las otras tres; no contradice el acuerdo de no añadir pesos o presunción de uso de IA. Además, el enunciado etiqueta el régimen de IA como **«libre con bitácora»** (uso libre documentado), cumpliendo la pauta común del 20/12 de fijar el régimen antes de publicar, sin cambiar las reglas de fondo.

---

## 5. Preguntas sobre el proyecto propio después de la entrega (decididas; operativa pendiente)

**Decisión del 22/12:** formular a cada estudiante preguntas sobre **su propio proyecto** después de la entrega, durante la ventana de corrección, como herramienta de verificación de la comprensión individual.

- **Base ya acordada:** el enunciado ya prevé pedir al estudiante que explique una decisión o un resultado. Estas preguntas serían la forma operativa de esa previsión, no un añadido nuevo de evaluación.
- **Alcance propuesto:** preguntas solo sobre lo entregado por el equipo y el documento individual del estudiante (su aportación, sus conclusiones, sus dificultades). Reutilizable el espíritu del banco de preguntas de la defensa oral antigua (`DefensaOralPeliculas.md`, referida al capstone anterior de dataset de películas: no es el enunciado vigente ni debe copiarse tal cual).
- **Lo que esta propuesta NO hace:** no impone una defensa oral con formato, duración ni guion fijos; no asigna peso ni puntos a las preguntas; no convierte la contestación en requisito de entrega. Si el profesor decidiera después que una defensa o un cuestionario puntúan, sería una decisión nueva con registro en la hoja.
- **Tradeoff:** las preguntas individuales son la herramienta más directa para individualizar la nota en equipos (hallazgo de la hoja sobre el mecanismo de diferenciación), pero exigen disponibilidad del profesor tras el plazo y una regla clara de qué ocurre si alguien no contesta; esa regla tampoco se fija aquí.

**Decisión pendiente:** su canal (presencial, telemático, escrito), su momento dentro de la corrección y qué valor probatorio se da a la respuesta para la revisión individual por CE.

---

## 6. Trazabilidad individual para la corrección (propuesta de checklist docente)

Mecanismos ya acordados en el enunciado, recordados como insumos de la corrección individual:

- Entrega individual del enlace y del identificador de commit en Moodle (sin entrega individual no hay nota).
- `docs/individual/` con un documento identificado por integrante (aportación personal, conclusiones, lo aprendido, dificultades; indicación de uso o no uso de IA).
- `docs/uso-ia.md` con trazabilidad común del equipo (herramientas, usos relevantes, comprobaciones y selección de prompts).
- Reflexión personal de cada integrante; la coincidencia de conclusiones entre integrantes no se penaliza por sí sola.

**Propuesta de checklist por estudiante durante la corrección (herramienta del profesor, no requisito nuevo para el alumnado):**

1. ¿Entrega individual y versión identificadas en Moodle? Si no → sección 7.
2. ¿Documento individual presente y coherente con el trabajo del repositorio?
3. ¿Trazabilidad de IA del equipo e indicación individual presentes? Si generan impresión dudosa → sección 4.
4. ¿Qué evidencias concretas respaldan cada CE (RA2.c/d/e) para **esta persona**? Registrar evidencia por CE, sin presumir la aportación individual del producto compartido (exigencia ya escrita en el enunciado).
5. ¿Se ha pedido explicación individual de alguna decisión o resultado? Registrar pregunta y respuesta.

**Pendiente que esta checklist no cierra:** el «procedimiento verificable de revisión individual por CE» ya listado en la hoja; esta propuesta es un esbozo de trabajo, no el procedimiento acordado.

---

## 7. No entrega y cero (DECIDIDO 24/12; las opciones de abajo son históricas)

> **Decisión registrada (24/12, `9b79daec`):** registro del estado remoto de cada repositorio a la hora de cierre como prueba de disponibilidad; reenvíos hasta el cierre (cuenta el último); retraso ≤48 h = −0,5 puntos una sola vez; falta de entrega individual = contacto por Moodle y 3 días lectivos para entregar o justificar, y si no, tarea no presentada vía medias del período, con el contacto documentado y sin cero automático; excepciones justificadas documentadas. Las opciones A/B/C de abajo se conservan como registro del razonamiento previo.

Lo ya acordado: **sin entrega individual no hay nota**, y eso «no significa automáticamente un cero, un suspenso definitivo ni una sanción por retraso». La hoja y el enunciado dejan pendiente cómo se trata un cero o la no entrega. Este documento **no decide cero** y presenta opciones:

- **Opción A — Registrar la situación y agotar vías antes de nota:** ante falta de entrega individual, contactar al estudiante, documentar la situación y aplazar la calificación en plataforma hasta agotar un procedimiento de contacto y plazo extraordinario que habría que definir. *Ventaja:* coherente con «no implica automáticamente cero». *Inconveniente:* necesita plazos y registro que hoy no existen; puede retrasar el cierre de evaluación del período.
- **Opción B — No evaluable en la tarea:** consignar la tarea como no entregada/no evaluable en la corrección del capstone, y trasladar las consecuencias a la nota del período con las medias establecidas, sin regla nueva para esta tarea. *Ventaja:* no crea reglas ad hoc. *Inconveniente:* la consecuencia real depende de cómo pese la tarea en la media del período, que tampoco está fijada.
- **Opción C — Cero en la tarea al cierre:** fijar 0 en la nota de la tarea transcurrido el plazo, sin perjuicio de lo que la media del período haga después. *Ventaja:* cierre operativo simple. *Inconveniente:* contradice en la práctica el sentido acordado de «no automáticamente cero» si se aplica sin procedimiento previo; exigiría al menos previsión de excepciones justificadas.

Cualquier opción exige además resolver el procedimiento verificable de disponibilidad anterior al cierre (ya pendiente en la hoja): sin él, ni siquiera la «no entrega» queda probada de forma robusta.

---

## 7-bis. Otros incumplimientos (DECIDIDO 25/12)

**Regla de cuatro familias**, incorporada al enunciado, para lo no cubierto por los acuerdos previos (test de regresión, clasificación, autoetiqueta, retrasos y no entrega, rama/commit e IA):

1. **Calidad o forma del trabajo** (documentos pobres o ausentes, instrucciones incompletas, análisis parcial): los gradúa la rúbrica con las evidencias fiables, sin penalización aparte. Evita el doble conteo.
2. **Ausencias de evidencia individual** (documento individual o trazabilidad de IA no creados): sin deducción; lo no demostrable no acredita y se pide la pieza que falte antes de cerrar la corrección. Coherente con la pauta común del 20/12: material no inspeccionable = pendiente, no sanción.
3. **Integridad** (copia entre equipos; texto o trabajo presentado como propio sin serlo): lo copiado o no propio no cuenta como evidencia; se pide explicación individual; **única deducción de escala paralela a la del test** —hasta 0,5 sobre el bloque afectado si el fallo se explica al pedirlo, hasta 1 si se presenta como propio a sabiendas o se disimula—, fijando primero el nivel con las demás evidencias fiables y con mínimo 0. Define la «posible penalización» que el enunciado dejaba sin concretar para el texto copiado.
4. **Instrucciones logísticas** (versionar dataset o salidas, claves o datos sensibles, rama sin avisar): aviso y corrección dentro del plazo, sin deducción; claves o datos sensibles retirados y rotados inmediatamente.

Principios conservados: una sola consecuencia por fallo; quien lo intenta puntúa más que quien no; el punto completo solo para trabajo completo.

---

## 8. CE separados de los puntos de la tarea (coherencia y pendientes)

- La correspondencia con RA2.c/d/e es cualitativa y está **separada de los puntos**: la suma 0–10 de la tarea no es la calificación de CE.
- Las ponderaciones de CE (Séneca) **siguen pendientes de decisión** y no se transfieren por defecto de los puntos de la tarea; este documento no propone pesos.
- La revisión de evidencias por persona para cada CE es exigencia ya escrita; el procedimiento concreto sigue pendiente (sección 6).

---

## 9. Contraste documento ↔ hoja de ruta (actualizado parcialmente)

Comprobación de coherencia entre el enunciado en borrador («documento») y `ESTADO_ACTUAL_Y_PENDIENTES.md` («hoja»), limitada a lo que afecta a este documento de propuestas:

| Punto | Enunciado (borrador) | Hoja de ruta | Coherencia |
|---|---|---|---|
| 8 + 1 + 1 y 2 + 3 + 3 | Registrados y marcados como acordados | Registrados con fecha 22/12 | ✔ coinciden |
| Niveles 100/75/50/25/0 y descriptores aprobados | Registrados en la rúbrica del borrador | Registrados (entradas de niveles y confirmación) | ✔ coinciden |
| Penalización test 0,5/1 sin doble descuento | Registrada en etapa 7 y nota de la rúbrica | Registrada (entrada de uso de test) | ✔ coinciden; el riesgo de doble descuento por descriptores está registrado como hallazgo en la hoja y se aborda en 2.2 |
| Autoetiqueta parcial sin validar modelo | Registrada en protocolo y `docs/preparacion.md` | Registrada (entrada de puntuación parcial) | ✔ coinciden; operativa por descriptores aprobada (§ 3) |
| IA sin recorte por impresión | Registrado en «Entrega principal» | Registrado (entrada de redondeo y uso de IA) | ✔ coinciden |
| Sin entrega individual no hay nota, sin cero automático | Registrado en «Entrega principal» | Registrado (entrada de entrega y modalidad) | ✔ coinciden; tratamiento del cero/no entrega pendiente en ambas fuentes |
| CE separados de los puntos | Registrado en la sección de RA y CE | Registrado en pendientes (ponderaciones de CE, revisión individual por CE) | ✔ coinciden |
| Test de clasificación | Opcional; nivel avanzado y test válido para optar a 1; sin test o inválido, máximo 0,75 | Decisión aprobada y registrada | ✔ coinciden; sin deducción adicional ni efecto sobre regresión |
| Perfiles progresivos llamados «ampliación» sin puntos | No recogidos como ampliación evaluable en el enunciado | Hallazgo registrado en la hoja | ⚠ fuera del alcance de este documento: exige decisión docente sobre el enunciado, no operativa de nota |
| Mecanismo de diferenciación de notas entre integrantes | Enunciado declara que pueden diferir, sin mecanismo | Hallazgo registrado en la hoja | ⚠ las preguntas post-entrega (sección 5) y la checklist (sección 6) son piezas propuestas, no el mecanismo acordado |

**Conclusión del contraste:** el test de clasificación y la operativa de autoetiqueta quedaron resueltos el 24/12; los demás hallazgos señalados conservan su estado anterior y requieren revisión según corresponda.

---

## 10. Estado de decisiones y pendientes (resumen; actualizado 25/12, noche)

1. **Regla operativa de nota:** §§ 2.1 y 2.2 aprobados (23/12).
2. **Test de clasificación:** resuelto (§ 2.3, 24/12).
3. **Autoetiqueta:** resuelta por descriptores (§ 3, 24/12).
4. **Preguntas individuales post-entrega:** decididas (24/12): cuestionario único Moodle, ensayos individuales, sin nota propia; actividad aún no creada.
5. **No entrega / cero:** decidido (24/12, § 7).
6. **Ponderaciones de CE** decididas (24/12) y revisión individual por CE con regla de atribución y registro por estudiante y CE (24/12); el procedimiento operativo de la revisión se ejecutará durante la corrección.
7. **Cuestionario asociado al uso de IA** decidido (25/12, § 4): cuarta pregunta de ensayo sin peso propio; régimen «libre con bitácora».
8. **Otros incumplimientos** decididos (25/12, § 7-bis): regla de cuatro familias.
9. Quedan como pendientes reales de la hoja: **revisión por un compañero** (dosier en `03-machine-learning/99-profesor/REVISION-COMPANERO-CAPSTONE-PELICULAS.md`), **pasada de publicación** (retirar cabeceras de borrador, visibilidad definitiva del repositorio plantilla `IES-Rafael-Alberti/plantilla-capstone-peliculas`, tarea en Moodle con el anuncio de parejas y script del sorteo) y **autorización de publicación**; el ensayo en Windows sigue como recomendable y no bloqueante. Cerrados el 25/12 por la noche: verificación ejecutable de la plantilla (pruebas, enlaces y ruta reproducida), preguntas orientadoras del documento individual, sin copia en Moodle del documento, registro por CE en la hoja `Registro_CE`, fechas (cierre 27/01/2027 23:59, presentación 11/01, evaluación 4/02) y creación del repositorio plantilla.

---

## Bloque histórico propuesto para la hoja (22/12; no incorporar)

*(Registro histórico sustituido por las decisiones posteriores de los §§ 2.1–2.3 y por la hoja vigente.)*

```markdown
- [~] **Documento docente de propuestas para cerrar la evaluación del capstone (22/12):** creado `03-machine-learning/99-profesor/PROPUESTA-EVALUACION-CAPSTONE-PELICULAS.md`, privado, sin alterar el enunciado en borrador ni aprobar criterios. Contrastado el enunciado con esta hoja: sin contradicciones escritas concluyentes; los hallazgos previos quedan como están. Contiene: marco acordado citado tal cual (8+1+1, 2+3+3, niveles 100/75/50/25/0, redondeo, entrega individual, IA sin recorte por impresión); propuesta de regla operativa de nota con precedencia de dos pasos para la penalización de test (fijar nivel con las demás evidencias y aplicar después la deducción) para evitar doble descuento; opciones A/B/C sin decidir para un uso indebido del test de clasificación; lectura operativa de la puntuación parcial por autoetiqueta dentro del criterio de problema, datos y preparación, sin validar resultados con fuga; aplicativa del acuerdo de IA (explicación individual y reflejo en criterios, sin recorte por impresión); propuesta de preguntas sobre el proyecto propio después de la entrega, sin imponer defensa oral ni peso; opciones A/B/C sin decidir para no entrega y cero; checklist docente de trazabilidad individual por CE. Todas las propuestas quedan marcadas como pendientes de aprobación docente.
- **Pendientes nuevos derivados del documento de propuestas (22/12; actualizado 25/12, noche):** resueltos entre el 23 y el 25/12 la regla operativa de nota y la precedencia de la penalización de test, el tratamiento del test de clasificación, la operativa de autoetiqueta, las preguntas post-entrega con su canal y valor probatorio, la opción de no entrega junto al procedimiento verificable de disponibilidad, las ponderaciones de CE y la revisión individual por CE, el cuestionario de IA y su peso (cuarta pregunta de ensayo sin peso propio; régimen etiquetado «libre con bitácora») y el tratamiento de otros incumplimientos (regla de cuatro familias, § 7-bis). Quedan pendientes: sorteo de parejas con semilla fija y su anuncio, comprobación de entregables, revisión por un compañero, repositorio plantilla y autorización de publicación (las fechas y la visibilidad quedaron decididas el 25/12 por la noche: cierre el 27/01/2027 a las 23:59, presentación en clase el 11/01, entrega abierta desde la publicación). Ruta del documento: `03-machine-learning/99-profesor/PROPUESTA-EVALUACION-CAPSTONE-PELICULAS.md`; privado, sin publicación prevista.
```
