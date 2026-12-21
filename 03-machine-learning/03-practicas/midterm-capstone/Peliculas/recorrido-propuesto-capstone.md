# Propuesta docente: recorrido del capstone Películas

**Para revisión del profesor; no publicar al alumnado.** Este documento propone etapas para una única tarea integradora CRISP-DM hasta evaluación, sin despliegue. No es un enunciado, una rúbrica ni una decisión cerrada. Primero se revisará el recorrido; después se diseñará la plantilla autónoma.

## Alcance y punto de partida

El objetivo acordado es predecir la **valoración individual observada** de un usuario para una película, entre 0,5 y 5 estrellas, con MovieLens 32M completo. Evaluar esas predicciones no demuestra que se haya construido un sistema recomendador completo ni que se ordene bien un catálogo: tampoco mide qué películas verá el usuario.

**Paso 1 acordado con el profesor (21/12):** una plataforma desea estimar qué valoración daría un usuario a una película utilizando únicamente información disponible antes de esa valoración. Se compararán las predicciones con valoraciones conocidas para evaluar su error. El acuerdo no convierte esta tarea en una evaluación de ranking ni de las películas que el usuario verá.

**Paso 2 acordado con el profesor (21/12):** examinar qué representa cada fila, la información de usuarios y películas, y la distribución de valoraciones e historiales. Una valoración ausente no equivale a una valoración baja ni a una preferencia negativa. Reservar por fecha validación y test antes del análisis exploratorio; realizar el EDA sobre entrenamiento. Los cortes comunes se indican más abajo.

**Paso 3 acordado con el profesor (21/12):** separar temporalmente entrenamiento, validación y test antes del EDA; justificar qué información está disponible al predecir; ajustar transformaciones y estadísticas solo con entrenamiento; y explicar cómo tratar usuarios o películas sin historial. La validación sirve para comparar y elegir modelos; el test se reserva para el final. Los cortes comunes se indican más abajo.

**Paso 4 acordado con el profesor (21/12):** construir dos referencias a partir de entrenamiento: media global y media por película, recurriendo a la media global para películas sin historial. Para dar el paso por válido, explicar el cálculo, comparar ambas en las mismas valoraciones de validación y justificar qué ocurre con una película nueva. Pistas opcionales: considerar si la media de una película con una sola valoración puede resultar engañosa y cómo acercarla a la media global; no se ha impuesto un método de suavizado.

**Paso 5 acordado con el profesor (21/12):** construir al menos un modelo que incorpore información del usuario, explicar qué utiliza y cómo trata a un usuario sin historial, ajustarlo solo con entrenamiento y compararlo con las referencias en las mismas valoraciones de validación. Justificar si mejora y en qué casos. Pista opcional: considerar si algunos usuarios suelen valorar por encima o por debajo de la media de las películas que ven. No se impone un algoritmo concreto.

**Paso 6 acordado con el profesor (21/12):** comparar referencias y modelo con la misma métrica y las mismas valoraciones de validación; comunicar error y número de valoraciones globalmente y para usuarios con y sin historial. Para dar el paso por válido, explicar si mejora frente a las referencias y para quién, y justificar el modelo elegido sin consultar el test. Pista opcional: considerar si una mejora global puede ocultar que no se ayuda a usuarios nuevos.

**Métrica acordada (21/12):** se sugiere RMSE, pero el alumnado puede estudiar otra métrica. Deberá explicar qué error mide la métrica que utilice, cómo se interpreta y por qué resulta adecuada; si estudia otra, justificará en qué puede ser más o menos adecuada al problema. Para comparar modelos, usar cada métrica elegida sobre las mismas filas. No comparar directamente los valores numéricos de métricas diferentes como si un número más bajo demostrase que una métrica es mejor.

**Paso 7 acordado con el profesor (21/12):** una vez fijado el modelo elegido con validación, evaluarlo una sola vez sobre el test reservado. Para dar el paso por válido, mostrar error global y por usuarios con y sin historial, incluyendo tamaños de grupo; comparar con validación y explicar posibles diferencias; e indicar las conclusiones y límites del resultado. Pista opcional: pensar qué podría haber cambiado entre ambos períodos si el resultado empeora. No volver a elegir ni ajustar el modelo con test.

**Paso 8 acordado con el profesor (21/12):** cerrar con una reflexión que resuma qué modelo se eligió y por qué, apoyándose en los resultados; identifique al menos una limitación de los datos y otra de la evaluación; y proponga una mejora o pregunta futura sin presentarla como comprobada. Pista opcional: qué información o evaluación adicional haría falta para pasar a recomendar películas ordenadas.

**Acuerdo transversal (21/12):** cada etapa distinguirá los puntos a cumplir, explícitos y comprobables, de las pistas opcionales para orientar sin imponer una única solución. Lo evaluable deberá figurar en la tarea y su rúbrica; los criterios concretos, pesos y formatos de evidencia aún se tienen que definir.

El profesor consideró viable el primer ajuste. La lectura funcionó en un puesto Windows; el entrenamiento de media por película más sesgo de usuario se ensayó solo en Linux. En validación, el RMSE pasó de 1,010 a 0,986 globalmente y de 0,957 a 0,878 para usuarios con historial; para usuarios sin historial permaneció en 1,034. Es una referencia de viabilidad y comparación, no una solución obligatoria ni una garantía para modelos más costosos o para Windows.

## Recorrido propuesto

| Etapa | Preguntas y actividades posibles | Evidencia observable e hipótesis para discutir |
|---|---|---|
| **1. Contexto** | ¿Para quién sería útil estimar una valoración? Delimitar la predicción, su escala y qué queda fuera; identificar riesgos y límites de las valoraciones observadas. | Explicación del objetivo y de sus límites. Hipótesis: conocer la película y el historial previo del usuario ayuda a estimar su valoración. |
| **2. Comprensión de datos** | Reservar primero validación y test. Analizar **solo entrenamiento**: volumen, escala, fechas, usuarios, películas, frecuencia de interacciones y calidad; distinguir ausencia de datos de una valoración baja. | Resumen y observaciones apoyadas en entrenamiento. Hipótesis: la cantidad de historial por usuario o película afecta al error. |
| **3. Preparación** | Definir el instante de predicción, partición y variables disponibles; ajustar transformaciones y agregados solo con entrenamiento. Decidir cómo tratar entidades nuevas y valores ausentes. | Explicación reproducible de la partición, las variables y el tratamiento de casos nuevos; comprobaciones de ausencia de fuga. Hipótesis: suavizar estadísticas de entidades poco frecuentes reduce estimaciones extremas. |
| **4. Referencias simples** | Comparar referencias interpretables, como media global y medias por película o usuario calculadas con entrenamiento, con respaldo para entidades nuevas. | Métricas sobre las mismas filas de validación y explicación de cada respaldo. Hipótesis: una referencia por película mejora la media global, aunque no necesariamente para todos los grupos. |
| **5. Modelado** | Construir al menos un modelo que incorpore información del usuario y compararlo con las referencias, sin prescribir algoritmo. | Información utilizada, tratamiento de usuarios sin historial, ajuste solo en entrenamiento y comparación en las mismas filas. Explicar si mejora y en qué casos. |
| **6. Validación iterativa** | Comparar en las mismas interacciones y con la misma métrica; estudiar error global y por presencia de historial, tamaños de grupo y casos difíciles. Volver a preparación o modelado cuando esté justificado. | Resultados, recuentos, interpretación y razones de selección. Hipótesis: el resultado global oculta diferencias entre usuarios conocidos y nuevos. |
| **7. Test final** | Con la elección y el procedimiento fijados, evaluar una única vez sobre el test reservado; no usarlo para escoger ni reajustar. | Resultado global y por grupos, recuentos y comparación con validación, sin convertir el test en otra ronda de selección. |
| **8. Reflexión** | ¿Qué se aprendió, dónde falla y qué limitaciones tienen los datos y la evaluación? ¿Qué habría que estudiar para pasar a recomendaciones ordenadas? | Conclusiones conectadas con las evidencias, límites y posibles mejoras, sin afirmar capacidades no medidas. |

El uso de clustering, PCA o PyCaret puede considerarse **opcional** si aporta al problema y resulta adecuado al tiempo y los recursos; no debe forzarse su aplicación. La hoja de ruta recoge que se vio teoría de PCA y clustering, pero la finalización de las modificaciones de los cuadernos estaba por comprobar.

## Cortes temporales acordados

**Acordado con el profesor (21/12):** utilizar los mismos cortes para toda la clase: entrenamiento antes del 01/01/2022 a las 00:00 UTC; validación desde ese instante hasta antes del 01/01/2023 a las 00:00 UTC; y test desde ese último instante. En el ensayo completo hubo, respectivamente, 30 293 045, 913 105 y 794 054 valoraciones. El test permanece reservado sin puntuar.

**Escenario principal acordado (21/12): perfiles congelados.** Las estadísticas de películas y usuarios se calculan con entrenamiento y no se actualizan con valoraciones posteriores durante validación ni test. Un usuario sin historial en entrenamiento requiere un respaldo explícito; no se le debe excluir para mejorar la métrica.

- Los agregados, la selección de variables y los parámetros de preprocesado se ajustan exclusivamente con entrenamiento. La validación sí se utiliza para comparar y seleccionar modelos e hiperparámetros; el test permanece reservado para la evaluación final. Tampoco debe usarse información posterior al momento simulado de predicción, incluidas etiquetas o metadatos adquiridos después. Las fichas disponibles actualmente no acreditan por sí solas que sus datos estuvieran disponibles históricamente: comprobar su procedencia temporal o excluir las características cuya disponibilidad no pueda justificarse.
- **Ampliación opcional:** estudiar una actualización progresiva de los perfiles. Es un escenario distinto y requiere un protocolo propio: cada predicción solo puede usar información disponible estrictamente antes de ella, sin incorporar su propia valoración ni información futura. Informar los resultados por separado; no usarlos para volver a seleccionar o ajustar el modelo principal con test.

## Decisiones para el profesor antes de la plantilla

1. **Tiempo y disponibilidad:** ¿qué dedicación y recursos reales estarán disponibles, y qué comprobación adicional de los equipos conviene realizar?
2. **Andamiaje:** ¿cuánto código, preparación de datos y orientación se proporcionará y qué tendrá que resolver el alumnado?
3. **Metodologías:** ¿qué referencias, comparaciones, métricas o técnicas serán obligatorias y cuáles opcionales?
4. **Condiciones docentes:** ¿qué modalidad, entregables y rúbrica se adoptarán? También quedan por concretar fecha y canal.
5. **Ampliación:** cómo orientar y evidenciar, si se propone, la actualización progresiva sin fuga ni reutilización del test para seleccionar modelos.

## Transición a plantilla

Tras revisar las etapas y resolver las decisiones anteriores, traducir el recorrido acordado a una plantilla autónoma, adaptando los recursos existentes al nuevo objetivo y sin asumir todavía una estructura concreta. Después habrá que preparar y revisar las condiciones y materiales para el alumnado antes de cualquier publicación.

**Fuentes de trabajo:** sección «Capstone Películas — relevo para 22/12/2026» de [ESTADO_ACTUAL_Y_PENDIENTES.md](../../../../ESTADO_ACTUAL_Y_PENDIENTES.md) y [lista provisional](lista-provisional-capstone-peliculas.md).
