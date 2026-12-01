# AutoML: cuándo usarlo y qué no delegar

**Usa AutoML cuando quieras comparar modelos o configuraciones sin programar cada ensayo a mano.** Tú sigues decidiendo qué se predice, qué datos estarán disponibles en ese momento, cómo se separan los ejemplos y qué error importa. La herramienta busca dentro del espacio que le das; no decide si la pregunta está bien planteada.

## Cuatro casos de uso

| Si necesitas… | Qué automatizar | Qué comprobar antes de decidir |
|---|---|---|
| **Explorar familias de modelos para estimar precios.** | En Ames, comparar una referencia que siempre predice la mediana con modelos lineales regularizados, árboles y métodos de conjunto. Ordenar por MAE. | Un MAE de 20 000 USD significa un error absoluto medio de 20 000 USD, no que todos los errores sean parecidos. Comprueba también dónde falla: por ejemplo, en viviendas muy caras. |
| **Priorizar contactos en una campaña con pocos positivos.** | En Bank Marketing, comparar clasificadores y reunir en una tabla F1, precisión y exhaustividad. | Excluye `duration` si decides a quién llamar **antes** de hacer la llamada. Con capacidad para contactar solo a 100 personas, mide cuántas de esas 100 contratarían; no elijas solo por exactitud o F1. |
| **Obtener un candidato antes de que se agote el tiempo.** | En una estimación de demanda, limitar el presupuesto de búsqueda y el conjunto de candidatos. Comparar lo que se consigue con un presupuesto corto frente a uno más amplio. | Valida sobre periodos posteriores a los usados para entrenar. Mide el tiempo real de extremo a extremo si tienes un plazo: el presupuesto de búsqueda no siempre incluye carga, preparación y ajuste final. |
| **Ajustar un flujo que ya has elegido.** | Si necesitas mantener un modelo lineal regularizado, buscar la intensidad de regularización dentro de un pipeline con preprocesado, sin abrir la búsqueda a otras familias. | Compara con una configuración sencilla. Si la mejora es pequeña o inestable, puede ser mejor quedarse con ella. Un optimizador de hiperparámetros no sustituye al diseño del pipeline. |

## Cómo leer una tabla que sí aporta algo

1. **Empieza por la referencia.** En regresión, prueba la mediana de entrenamiento; en clasificación, una regla trivial o la regla que ya se usa. Pregunta cuánto se gana frente a ella.
2. **Compara candidatos distintos de verdad.** Incluye familias que representen hipótesis diferentes. Dos modelos bastan para comprobar que el flujo arranca; no bastan para ilustrar una búsqueda amplia. Tampoco gana valor una tabla por tener más filas si todos los candidatos son casi iguales.
3. **Lee más de una columna.** Indica qué métrica ordena la tabla y mira también el tiempo, las métricas secundarias y, si usas pliegues, la variación entre ellos. El color ayuda a localizar valores destacados; no demuestra que la diferencia sea importante.
4. **Elige en validación y confirma en reserva.** Si dos candidatos dan resultados parecidos, valora el más sencillo de explicar, mantener o ejecutar. Una vez tomada la decisión, evalúa el candidato elegido en datos que no hayas usado para elegirlo.

**Ejemplo de lectura:** si dos modelos tienen MAE de validación de 20 000 y 20 100 USD y el error varía mucho más entre pliegues, esos 100 USD no justifican por sí solos elegir el más lento. Las cifras son ilustrativas, no resultados del cuaderno.

## Cuándo no empezar por AutoML

- **Todavía no sabes qué dato conocerás al predecir.** Define ese momento primero y descarta fugas. Una puntuación alta con datos que llegan tarde no sirve.
- **Tienes pocas observaciones independientes.** Diseña una validación respetando grupos o tiempo antes de ampliar la búsqueda. Probar más modelos no crea evidencia nueva.
- **Una regla sencilla ya cumple el objetivo.** Comprueba si la mejora compensa los costes de entrenamiento, predicción y mantenimiento.

Para ver cómo se expresa **el mismo protocolo** con herramientas distintas, consulta la [comparativa de APIs de AutoML](../02-ejemplos/automl-comparativa/README.md). Esa comparación sirve para entender qué automatiza cada herramienta y qué control conserva quien la usa, no para proclamar un ganador general.
