# Lunes — cierre cooperativo de Titanic y entrada a ML (3 h)

> **Histórico, no usar como siguiente guion.** El profesor confirma motores y
> presentaciones terminados, CRISP-DM y preparación trabajados, y primer
> clasificador presentado pero pendiente de ejecución. Plan activo:
> `03-machine-learning/99-profesor/03-GUION_SIGUIENTE_CLASE_PRIMER_CLASIFICADOR_2H.md`.

> Guion docente preparado el 15/11/2026 para el lunes 16/11.
> No modifica la tarea de motores que el alumnado ya tiene en marcha.
> Primera hora: continuar los grupos mixtos. Después: abrir UD3.

## 1. Punto de partida y meta realista

- El alumnado recibió la tarea y estuvo trabajando con los motores.
- Queda continuar la mezcla de expertos; no dar por terminados informes ni exposiciones.
- cuDF funciona en Colab. No plantear instalación ni recuperación de RAPIDS como actividad.
- La sesión no busca terminar una comparativa exhaustiva ni recorrer muchos algoritmos.
- Meta: compartir una conclusión respaldada por datos y entender el paso de **describir** a **predecir**.
- Meta práctica de ML, si el recorrido está preparado: **X/y → separación → preparación → un modelo CPU → predicción → lectura de errores**.

## 2. Preparación docente antes del lunes

### Materiales que se reutilizan

- [Actividad de motores](../../02-tratamiento-datos/03-practicas/actividad-comparativa-motores-titanic.md) y sus cuadernos/entrega: conservar la versión distribuida.
- [CRISP-DM](../01-teoria/05a-marco-crisp-dm.md): referencia para una apertura breve.
- [Preparación para ML](../01-teoria/05-preparacion-datos-ml.md): referencia conceptual del orden sin fuga.
- [Checklist técnica de entrada](00-CHECKLIST_ENTRADA_UD3.md): estado y requisitos pendientes.
- [Primera práctica de clasificación](../03-practicas/01-primer-clasificador-LEEME.md): cuaderno y CSV autónomos.
- [Microdemo antifuga con otros datos](02-DEMO_ANTIFUGA_DATOS_DISTINTOS.md): ejemplo ejecutado de mediana.
- Copia docente ejecutada: `01-primer-clasificador-titanic-ejecutado.ipynb`.
- [Sesión Titanic previa, apartado 4](../../02-tratamiento-datos/03-practicas/04_sesion_titanic.ipynb): base que se puede reutilizar dentro de UD3, no una nueva entrega de UD2.
- [Cuaderno de modelos básicos](../02-ejemplos/02-bloque2-scikitlearn-modelos-basicos.ipynb): referencia posterior; GridSearch corregido e independiente.
- [Primeros clasificadores](../01-teoria/05b-primeros-clasificadores.md): explicación breve para acompañar la práctica.

### Condición para la práctica ejecutable de ML

Recorrido preparado y ejecutado el 16/11. Antes de clase:

- [x] CSV original empaquetado con el cuaderno y README; no hace falta el árbol del repositorio.
- [x] Paquete autónomo ejecutado desde carpeta temporal con kernel nuevo en `ud2` y `ud3`; sin Seaborn ni red en el recorrido.
- [x] Comprobadas separación, ausencia del objetivo en X y estructura del pipeline ajustado con train.
- [x] Predicción base y modelo fijados antes de consultar test; copia docente ejecutada disponible.
- [ ] Distribuir por el canal habitual el ZIP `03-practicas/01-primer-clasificador-titanic-moodle.zip` y confirmar que el alumnado dispone de Python/Jupyter, pandas, NumPy y scikit-learn. No se ha subido a Moodle.
- [ ] Revisar el kernel Jupyter del equipo docente: el kernelspec existente de `ud3` apunta a una ruta antigua. El ensayo de `ud3` usó un kernelspec temporal correcto, sin modificar la configuración existente. El kernel `ud2` sí se utilizó en el ensayo ordinario.

### Arranque rápido para esta tarde

1. Facilitar el ZIP de **ML de UD3**, no el antiguo de motores. Contiene cuaderno,
   CSV, LEEME y guía de clasificadores. Extraerlo antes de abrir el notebook.
2. En el equipo docente usar el entorno `ud2` que ya ejecutó el recorrido
   (contiene scikit-learn). No seleccionar el kernelspec `ud3` obsoleto.
   Desde la raíz del repositorio se puede abrir Jupyter con el Python correcto:

   ```bash
   .pixi/envs/ud2/bin/python -m jupyterlab
   ```

   Elegir el kernel que corresponde a ese entorno. Si hay duda, comprobar en una
   celda `import sys; print(sys.executable)`; debe apuntar a `.pixi/envs/ud2/bin/python`
   en este equipo. El comando anterior es solo para el equipo docente Linux,
   no una receta que deba copiar el alumnado.
3. Hacer que cada pareja ejecute la primera celda antes de la explicación larga.
   Comprobar imports, tamaño 891×12 y que se encuentra el CSV en la carpeta.
   Si falla, revisar primero archivo extraído y kernel, no reinstalar paquetes
   sobre el entorno que ya usan.
4. Mostrar únicamente `01-primer-clasificador-titanic.ipynb`: el notebook histórico
   de modelos básicos y GridSearch no forman parte del recorrido de hoy.
5. Si un equipo no logra ejecutar, trabajar con la pareja o con la copia docente
   ejecutada, dejando anotado que no ejecutó en su propio equipo.

No ejecutar entero el cuaderno histórico de modelos básicos como primera práctica:
mezcla problemas, Titanic depende de Seaborn y Ames depende de OpenML.
Su GridSearch ya usa datos de clasificación independientes y se ha probado por
separado; se reserva para más adelante. La guía 05 ya utiliza el CSV original local.

Si no se puede distribuir o ejecutar en clase, usar el plan alternativo del apartado 6:
no improvisar instalaciones ni presentar como validado un recorrido que no lo está.

## 3. Horario base: 180 minutos

| Minutos | Actividad | Evidencia mínima |
|---|---|---|
| 0–5 | Situarse, reunir grupos mixtos y recordar el objetivo | Cada grupo sabe qué debe contrastar |
| 5–40 | Intercambio entre expertos | Tabla común comprobada y discrepancias anotadas |
| 40–55 | Síntesis del grupo mixto | Un hallazgo, una limitación y una elección de herramienta |
| 55–60 | Guardar y registrar el punto alcanzado | Archivo guardado y pendientes concretos |
| 60–75 | Puesta en común breve y puente a ML | Evidencia compartida sin exposición larga |
| 75–85 | Descanso | |
| 85–100 | Problema de predicción y CRISP-DM aplicado | Objetivo, X/y y criterio de comparación |
| 100–130 | Trabajo por parejas: variables y separación | X sin objetivo; train/test identificados |
| 130–140 | Microdemo: preparación que aprende solo de train | Explican por qué no se ajusta con test |
| 140–170 | Primer modelo y lectura guiada de resultados | Predicción base, modelo y errores interpretados |
| 170–180 | Cierre individual y próximo paso | Registro hecho/pendiente y explicación breve |

No hay ningún bloque expositivo de más de 15 minutos. Las demos se hacen por
fragmentos breves, seguidos de ejecución y explicación del alumnado.

## 4. Primera hora: que cada experto enseñe algo

### Arranque para decir en voz alta

> «Hoy no tenéis que volver a empezar ni hacer los tres cuadernos.
> Cada experto va a enseñar al grupo cómo obtuvo un resultado, qué significa
> y con qué dificultad se encontró. Después comprobaréis si estáis comparando
> realmente lo mismo».

### Turnos dentro del grupo

Cada experto dispone de unos 5 minutos para enseñar:

1. Una consulta o fragmento que pueda explicar.
2. Su tabla con denominador, supervivientes y tasa.
3. Una dificultad o decisión relevante.

La otra persona no se limita a escuchar: debe formular una pregunta y después
reexplicar el resultado con sus palabras. En grupos de cuatro intervienen todos.
El resto del tiempo se usa para contrastar y redactar, no para repetir demos completas.

### Preguntas del profesor al circular

- «¿Qué significa este total? ¿Es el del grupo o el del archivo?».
- «¿Coinciden el CSV, los filtros y los grupos?».
- «¿Alguien que no usó ese motor puede explicar esta consulta?».
- «¿Qué conclusión podéis defender con estas cifras?».
- «¿Qué no podéis concluir, aunque las tasas sean diferentes?».

Si se atascan, priorizar una tabla común bien explicada antes que dejar muchas
salidas sin interpretar. Mantener anotado qué partes de la tarea original faltan;
esto es una prioridad de aula, no una reducción de la entrega.

## 5. Puesta en común sin convertirla en un examen oral

No exigir salir a la pizarra de entrada. Ofrecer hablar desde su sitio, con el
cuaderno abierto y una nota preparada. Pueden leer al principio; el objetivo
es que expliquen una evidencia, no medir soltura escénica.

**Formato recomendado para este tramo:** unos 90 segundos por grupo mixto,
sin preparar diapositivas nuevas:

> «Comparamos… / Observamos… de… / Esto sugiere… / No podemos afirmar…».

Una persona señala la tabla y otra aporta la limitación. Invitar a una tercera
a responder una pregunta breve y concreta, con unos segundos para pensar.
La participación de todos se observa también en los intercambios del grupo;
no hace falta que todos hagan un discurso ante la clase el primer día.

Con hasta siete grupos: unos 11 minutos para compartir y 4 para enlazar con ML.
Con más grupos: compartir primero por parejas de grupos y recoger dos o tres
conclusiones en plenario; registrar quién queda por intervenir otro día.

**Si nadie arranca:** el profesor se acerca y pregunta «¿qué dos cifras
comparasteis?». A partir de esa respuesta, pedir «¿qué os permite decir eso?».
Evitar llenar el silencio respondiendo inmediatamente por ellos.

Esta puesta en común breve **no da por cumplida ni cancela automáticamente**
la presentación de 5 + 2 minutos prevista en el enunciado. Si se mantiene la
exposición completa, programarla aparte o elegir el horario alternativo siguiente.
No cambiar ahora archivos ni requisitos de la tarea distribuida.

### Si se quieren exposiciones completas el lunes

Después de los 60 minutos de mezcla, reservar hasta 50 minutos para siete grupos
a 5 + 2 minutos, más 10 de descanso. Quedan 60 minutos: dedicar 15 al puente,
35 a X/y y separación, y 10 al cierre. El entrenamiento pasa a la siguiente clase.
No intentar encajar además el recorrido completo del horario base.

## 6. Entrada a UD3: del hallazgo a una predicción

### 85–100: problema primero, algoritmo después

Pregunta de apertura:

> «Hasta ahora sabemos describir qué pasó en este archivo.
> Si oculto el resultado de un pasajero, ¿cómo intentamos predecirlo
> y cómo comprobamos que no nos estamos engañando?».

En la pizarra, solo cuatro ideas:

1. **Objetivo:** predecir `Survived`; es clasificación, no explicación causal.
2. **Datos disponibles:** qué características conoceríamos al predecir.
3. **Aprendizaje:** reservar pasajeros para comprobar el comportamiento fuera del entrenamiento.
4. **Evaluación:** comparar con una predicción sencilla y mirar en qué se equivoca.

Situar estas ideas en CRISP-DM sin recorrer todo el documento. No explicar
todavía todas las familias de modelos, GPU, AutoML ni búsqueda de hiperparámetros.

### 100–130: trabajo por parejas

Cada pareja propone una selección de características y justifica una exclusión.
No incluir `Survived` ni una copia de su contenido entre las características.
No asumir que una correlación garantiza utilidad ni que un identificador predice
por tener números.

Con el tramo preparado, ejecutar X/y y la separación fijada. Comprobar:

- Qué datos contienen las características y cuáles las respuestas.
- Qué filas se usan para aprender y cuáles quedan reservadas.
- Que las particiones no se solapan.
- Por qué no se calcula la imputación sobre el archivo entero antes de separar.

**Checkpoint oral en pareja:** una persona explica X/y y la otra explica
para qué se reserva test. Cambiar los papeles al revisar otra pareja.

### 130–140: microdemo docente

Mostrar el mecanismo de aprender una mediana o una codificación con un pequeño
ejemplo de datos distintos de Titanic. Aplicar lo aprendido a un dato nuevo.
Preguntar qué cambiaría incorrectamente si se usara ese dato para ajustar.

Después identificar ese mismo papel en el pipeline de Titanic; no exigir
memorizar toda la sintaxis en esta primera sesión.

### 140–170: primer recorrido, sin competición de métricas

Con el material previamente preparado:

1. Ejecutar la predicción base y un único clasificador CPU.
2. Identificar preparación, ajuste y predicción en el flujo.
3. Comparar con la base sobre la misma partición reservada.
4. Leer una matriz de confusión y localizar qué errores representa.
5. Escribir una conclusión y una limitación.

No inventar un porcentaje esperado ni prometer mejora sobre la base.
No retocar características o parámetros mirando repetidamente test.
Si se quiere experimentar después, las decisiones se compararán con validación
dentro de entrenamiento y la evaluación final se reservará.

**Si falta tiempo:** ejecutar y comprender una única configuración.
Es preferible saber qué aprendió el modelo a copiar tres algoritmos.

### Plan alternativo si el recorrido técnico aún no está listo

Mantener los bloques de problema y trabajo por parejas, sin ejecutar los
fragmentos antiguos con rutas rotas. En los últimos 30 minutos:

- Diseñar en una tabla el flujo de datos y qué se aprende en cada fase.
- Razonar una predicción base a partir de las frecuencias de entrenamiento.
- Interpretar un ejemplo pequeño de predicciones proporcionado por el profesor,
  claramente identificado como ejemplo didáctico, no ejecución del modelo Titanic.
- Registrar que el entrenamiento real queda para la siguiente sesión.

## 7. Cierre: diez minutos, evidencia pequeña

En su cuaderno de trabajo, sin crear otra entrega formal:

- **Motores:** qué he explicado y qué falta a mi grupo.
- **ML:** cuál es el objetivo y qué no debe aparecer en X.
- **Separación:** qué aprendemos con entrenamiento y para qué reservamos test.
- **Si se ejecutó el modelo:** una comparación con la base y un error interpretado.
- **Estado:** hecho / pendiente y bloqueo concreto, si lo hay.

Seguimiento de completitud, no corrección automática ni nuevas ponderaciones.
No dar por acreditada la ejecución de un grupo porque la haya mostrado otro.

## 8. Al terminar la clase

- Registrar hasta dónde llegaron realmente los grupos mixtos y la puesta en común.
- Anotar si se llegó a X/y, separación, preparación, entrenamiento o evaluación.
- Mantener exposiciones/informes que falten como pendientes reales.
- Actualizar `ESTADO_ACTUAL_Y_PENDIENTES.md` con lo ocurrido, no con lo previsto.
- Siguiente clase: consolidar el primer recorrido donde se haya quedado; no
  avanzar a más algoritmos solo por haberlos incluido en la planificación.
