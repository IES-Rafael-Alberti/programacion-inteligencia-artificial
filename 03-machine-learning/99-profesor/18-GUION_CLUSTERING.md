# Guion — Clustering: comparar métodos antes de decidir

> PIA · UD3 · 120 min orientativos, sin fecha. Sesión independiente de PCA. [LOCAL]
>
> Rutas desde la raíz de PIA.

## Punto de partida y objetivo

El alumnado ya tiene material de clasificación y selección de modelos. Aquí no se usan clases objetivo para ajustar ni para elegir agrupaciones. Al terminar deberá comparar grupos, ruido y cobertura, justificar una decisión de revisión de imágenes y señalar una limitación. No hace falta memorizar todos los algoritmos ni usar GPU.

## Preparación y orden de apertura

| Orden | Ruta | Uso |
|---|---|---|
| 1 | `03-machine-learning/01-teoria/05k-clustering.md` | Explicación breve y lectura del alumnado. |
| 2 | `03-machine-learning/02-ejemplos/17-clustering-comparativa.ipynb` | Ejemplo 2D: figuras y tabla; notas Markdown junto al código. |
| 3 | `03-machine-learning/03-practicas/clustering-digits/README.md` y `03-machine-learning/03-practicas/clustering-digits/clustering-digits.ipynb` | Tarea: agrupar miniaturas para organizar una revisión manual. |
| 4 | `03-machine-learning/04-evaluacion/09-clustering-digits.gift` | Solo docente; cuestionario posterior, no forma parte del tiempo de la tarea. |

Abrir los cuadernos con el entorno `ud2`; preparar copia ejecutada para proyectar si un puesto falla. No instalar cuML ni reservar GPU para esta sesión. Las anotaciones de cuML son para consulta, no una comparación de rendimiento.

## En el aula

| Minutos | Tipo | Acción y comprobación |
|---|---|---|
| 0–15 | **EXPLICACIÓN** | Con la guía: dos medias lunas son un caso visual donde los grupos no tienen por qué estar alrededor de centros. Preguntar qué diferencia hay entre un grupo, una clase conocida y un punto marcado como ruido. |
| 15–30 | **LECTURA AUTÓNOMA** | Leer la guía y señalar una diferencia entre métodos de centros y de densidad. Localizar por qué una silueta alta con poca cobertura merece cautela. |
| 30–45 | **DEMOSTRACIÓN** | En el 17, predecir qué ocurre con dos lunas, ejecutar o proyectar la figura y la tabla y contrastar un método de centros, uno de densidad y uno jerárquico. Las coordenadas son sintéticas y sin unidades físicas. No leer uno por uno todos los resultados. |
| 45–55 | **PRÁCTICA GUIADA** | Abrir la tarea Digits, §§1–3. Identificar fila, variables y qué significa que una miniatura quede sin grupo. Los 12 componentes precalculados por el cuaderno son una representación común: no hace falta saber calcular PCA para compararlos. |
| 55–105 | **TRABAJO AUTÓNOMO** | §§4–6 de Digits: una persona ejecuta y la otra contrasta las salidas; intercambiar al cambiar `EPS_PRUEBA` de 12 a 16. Guardar la comparación y justificar cómo se organizaría la revisión manual, sin prometer un ahorro no medido. La auditoría con etiquetas queda después de la decisión y es opcional. |
| 105–115 | **PUESTA EN COMÚN** | Dos parejas contrastan su propuesta: ¿qué revisarían primero y qué hicieron con el ruido? |
| 115–120 | **CIERRE** | Guardar cuaderno y conclusiones. No anunciar plazo ni entrega en Moodle si no están configurados. Anotar quién llegó a la comparación base y quién a la modificación. |

**Si falta tiempo:** conservar comparación base y decisión de revisión; dejar la ampliación y el cuestionario para después. **Si falla el entorno:** interpretar una tabla verificada del profesor o trabajar con otro puesto; no marcar como ejecución individual. No abrir el cuaderno de PCA.
