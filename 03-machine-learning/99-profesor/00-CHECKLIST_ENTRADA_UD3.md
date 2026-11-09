# Entrada a UD3 — checklist de preparación

> Interno del profesorado. Plan acordado el 09/11/2026. Hoy predomina UD2; mañana se empieza el recorrido práctico de ML dentro de UD3.

## 1. Orden para hoy

1. Terminar el tramo real de pandas, Seaborn, Plotly y EDA de UD2. Registrar dónde se queda el grupo.
2. Si sobran 10–15 minutos, **abrir UD3** con `01-teoria/05a-marco-crisp-dm.md`: problema, datos, preparación, modelo, evaluación y entrega. Sin explicar el marco entero como una conferencia.
3. Enlazar con la preparación ya vista: qué queremos predecir, qué son X/y y por qué no debemos aprender transformaciones del test.
4. Usar `01-teoria/05-preparacion-datos-ml.md` de UD3 como referencia del orden correcto. No ejecutar todavía su carga inicial sin adaptarla.

**Precaución para hoy:** `02-tratamiento-datos/01-teoria/05-preparacion-datos-ml.md` presenta la partición como paso final, después de escalar/codificar. Ese orden debe corregirse: separar **antes** de ajustar imputación, codificación, escalado, selección o muestreo aprendidos. No trasladar ese orden antiguo a la explicación de UD3.

## 2. Prioridad: dejar listo el primer recorrido CPU para mañana (2 h)

- [ ] **Frontera UD2/UD3.** Reutilizar el apartado 4 de `02-tratamiento-datos/03-practicas/04_sesion_titanic.ipynb` y su solución como base del inicio práctico de UD3. Ajustar instrucciones, enlaces, registro y entrega allí; no exigir una segunda tarea de sklearn dentro de UD2.
- [ ] **Datos de entrada.** Elegir el Titanic crudo local `05-recursos/datos/titanic.csv`, comprobar esquema y procedencia y versionarlo/distribuirlo explícitamente. Existe localmente; no está en Git. Evitar depender de Seaborn/OpenML o de un Parquet limpio que todavía no se ha generado.
- [ ] **Guía 05 de UD3.** Sustituir la carga presupuesta `datos/titanic_limpio.parquet` por el dato de entrada elegido. Separar objetivo antes del split; excluir también cualquier copia del objetivo como `Survived_label`.
- [ ] **Entorno.** Alinear las dependencias con el primer cuaderno y probar imports. `ud3` declara sklearn, Matplotlib y XGBoost, pero el notebook 02 importa Seaborn sin declararlo. Resolverlo usando solo Matplotlib al inicio o declarando Seaborn si se conserva ese uso. No instalar paquetes en el Python del sistema.
- [ ] **Primer cuaderno.** Reutilizar `02-ejemplos/02-bloque2-scikitlearn-modelos-basicos.ipynb`: empezar solo con clasificación Titanic, rutas locales y explicaciones breves. Fijar semilla, separación estratificada y nombres de variables que no se sobrescriban al pasar a otro problema.
- [ ] **Preprocesado.** Conservar el split antes de cualquier ajuste aprendido, seguido de `Pipeline`/`ColumnTransformer`; ajustar solo con train y transformar los datos nuevos con lo aprendido. Evitar que el atajo actual de codificar todo el DataFrame antes del split se convierta en el patrón docente.
- [ ] **Primer modelo.** Un único clasificador, `fit` → `predict`, y una comparación sencilla con una predicción base. Leer matriz de confusión y una métrica sin presentar el porcentaje aislado como garantía de calidad. Guardar los ajustes/comparaciones para la validación de entrenamiento, no para retocar hasta mejorar test.
- [ ] **Bloque GridSearch.** Corregir o separar el bloque final: actualmente usa `RandomForestClassifier` después de que `X_train`/`y_train` se hayan sobrescrito con regresión Ames. No ejecutar el notebook entero en ese estado. La búsqueda se enseña después del primer recorrido.
- [ ] **Práctica del alumnado.** Preparar un «hazlo tú» pequeño dentro de UD3: ejecutar el flujo, modificar una selección/configuración, explicar qué se aprende con train y leer errores de predicción. Añadir documento de entrega y solución privada, con el mismo método de seguimiento ya usado.
- [ ] **Ensayo y publicación.** Reiniciar y ejecutar el tramo inicial en el entorno acordado, con datos locales, verificar que el objetivo no aparece en X, revisar la entrega y publicar material del alumnado/Moodle cuando se autorice. No darlo por probado solo porque haya salidas antiguas.

## 3. Después del primer recorrido

- [ ] Regresión Ames: preparar dato local y un recorrido separado; no introducir clasificación y regresión completas el primer día.
- [ ] README e índice de teoría: poner la entrada efectiva `05a → 05 → primer modelo CPU` y corregir las descripciones de capítulos (el III es no supervisado, no el capítulo de pipeline/validación).
- [ ] Revisión conceptual de la guía de preparación de UD2: además del orden anti-fuga, revisar que no se equiparen preparación y feature engineering ni se sugiera normalidad/escalado/codificación nativa como reglas universales.
- [ ] Mantener CuML/GPU, PyCaret/AutoML, Optuna y búsquedas de hiperparámetros para cuando ya se haya trabajado el flujo supervisado. Los materiales existentes se conservan como referencia y ampliación.

## 4. Resultado esperado mañana

**Problema → X/y → split → preprocesado → primer clasificador → predicción → evaluación e interpretación.** Dos explicaciones cortas y práctica entre ellas. Si falta tiempo, consolidar ese recorrido antes de añadir más algoritmos.
