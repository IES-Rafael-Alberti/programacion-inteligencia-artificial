# Entrada a UD3 — checklist de preparación

> Interno del profesorado. Checklist técnica originada el 09/11/2026.
> Estado tras la clase: motores/presentaciones finalizados; CRISP-DM y preparación trabajados; primer clasificador presentado, pendiente de ejecución por el alumnado. Plan activo: `03-machine-learning/99-profesor/03-GUION_SIGUIENTE_CLASE_PRIMER_CLASIFICADOR_2H.md`. Los apartados «hoy/mañana» siguientes conservan el plan inicial; no implican que sus pendientes estén resueltos.

## 1. Orden para hoy

1. Terminar el tramo real de pandas, Seaborn, Plotly y EDA de UD2. Registrar dónde se queda el grupo.
2. Si sobran 10–15 minutos, **abrir UD3** con `01-teoria/05a-marco-crisp-dm.md`: problema, datos, preparación, modelo, evaluación y entrega. Sin explicar el marco entero como una conferencia.
3. Enlazar con la preparación ya vista: qué queremos predecir, qué son X/y y por qué no debemos aprender transformaciones del test.
4. Usar `01-teoria/05-preparacion-datos-ml.md` de UD3 como referencia del orden correcto. No ejecutar todavía su carga inicial sin adaptarla.

**Precaución para hoy:** `02-tratamiento-datos/01-teoria/05-preparacion-datos-ml.md` presenta la partición como paso final, después de escalar/codificar. Ese orden debe corregirse: separar **antes** de ajustar imputación, codificación, escalado, selección o muestreo aprendidos. No trasladar ese orden antiguo a la explicación de UD3.

## 2. Prioridad: dejar listo el primer recorrido CPU para mañana (2 h)

- [x] **Frontera UD2/UD3.** Reutilizada la idea del apartado 4 de UD2 en una práctica independiente de UD3, sin nueva tarea de sklearn en UD2.
- [x] **Datos de entrada.** CSV original de UD2 empaquetado y disponible en Moodle; ZIP verificado por descarga el 18/11.
- [x] **Guía 05 de UD3.** Sustituido el Parquet presuponible por CSV local y seleccionadas explícitamente características sin objetivo ni copia.
- [~] **Entorno.** Primer cuaderno sin Seaborn probado en `ud2` y `ud3`; comprobar el entorno del alumnado y resolver aparte el kernelspec local `ud3` obsoleto.
- [x] **Primer cuaderno.** Creada práctica autónoma de clasificación basada en los materiales existentes, con ruta local, semilla y separación estratificada.
- [x] **Preprocesado.** Split antes de ajuste aprendido; `Pipeline`/`ColumnTransformer` se ajusta solo con train.
- [x] **Primer modelo.** Un clasificador y una base, matriz y exactitud con sus límites; se reserva la comparación de cambios para validación en entrenamiento.
- [x] **Bloque GridSearch.** Sustituido por una sección independiente con `wine`, pipeline, validación cruzada estratificada en train y test reservado; comprobada en kernel aislado. Se enseña después del primer recorrido. El resto del notebook histórico conserva otras limitaciones y no es la entrada recomendada.
- [~] **Práctica del alumnado.** Cuaderno con checkpoints y propuesta de característica sin retocar test; seguimiento hecho/pendiente y copia ejecutada. Decidir más adelante si se formaliza una entrega evaluable.
- [x] **Ensayo y publicación.** Paquete ejecutado con kernels nuevos en ambos entornos; disponible en Moodle, actualizado y descargado para verificar el 18/11, sin crear otra tarea.

### Actualización 16/11: recorrido inicial preparado

- [x] Nuevo `03-practicas/01-primer-clasificador-titanic.ipynb`, inspirado en el apartado 4 de UD2 y el clasificador del ejemplo 02, sin sustituirlos: CSV local, X/y, split estratificado, pipeline, base, clasificación, matriz y checkpoints. EDA previo sobre el dataset completo: se explicita que la evaluación no es completamente independiente.
- [x] `03-practicas/titanic.csv` copiado del original de UD2; `01-primer-clasificador-LEEME.md` y ZIP autónomo `01-primer-clasificador-titanic-moodle.zip` con cuatro archivos: notebook, CSV, LEEME y guía de clasificadores. ZIP local, sin publicación en Moodle.
- [x] Guía 05 ajustada al CSV local y selección explícita sin objetivo; microdemo con otros datos y copia docente ejecutada en `99-profesor/`.
- [x] ZIP extraído y notebook ejecutado con kernel nuevo tanto en `ud2` como en `ud3`; comparación con base, índices disjuntos y ausencia del objetivo comprobados. El recorrido no usa Seaborn. `ud3` necesitó kernelspec temporal: el existente apunta a una ruta antigua. Corregirlo solo tras decidir cómo gestionar el entorno.
- [x] ZIP/CSV disponible en la tarea ya existente «Primer clasificador: Titanic» (492248); no se crean nuevas actividades ni se alteran configuración o calificaciones.
- [ ] Comprobar el entorno real y el avance del alumnado.
- [~] Cuaderno 02 histórico: GridSearch corregido y ensayado independientemente. Titanic ya separa antes de ajustar imputación/codificación en un pipeline; bloque ensayado sin red con el CSV local adaptado a sus nombres de columna. Siguen pendientes comprobar la carga real de Seaborn y revisar la dependencia OpenML/Ames; no dar por validado el notebook entero.

## 3. Después del primer recorrido

- [ ] Regresión Ames: preparar dato local y un recorrido separado; no introducir clasificación y regresión completas el primer día.
- [ ] README e índice de teoría: poner la entrada efectiva `05a → 05 → primer modelo CPU` y corregir las descripciones de capítulos (el III es no supervisado, no el capítulo de pipeline/validación).
- [ ] Revisión conceptual de la guía de preparación de UD2: además del orden anti-fuga, revisar que no se equiparen preparación y feature engineering ni se sugiera normalidad/escalado/codificación nativa como reglas universales.
- [ ] Mantener CuML/GPU, PyCaret/AutoML, Optuna y búsquedas de hiperparámetros para cuando ya se haya trabajado el flujo supervisado. Los materiales existentes se conservan como referencia y ampliación.

## 4. Resultado esperado mañana

**Problema → X/y → split → preprocesado → primer clasificador → predicción → evaluación e interpretación.** Dos explicaciones cortas y práctica entre ellas. Si falta tiempo, consolidar ese recorrido antes de añadir más algoritmos.
