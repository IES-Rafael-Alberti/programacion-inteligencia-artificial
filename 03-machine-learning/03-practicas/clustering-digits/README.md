# UD3 · Tarea: agrupar miniaturas para preparar una revisión visual

Un equipo necesita inspeccionar formas de trazo en un lote de dígitos manuscritos. Probarás tres métodos de agrupamiento y propondrás cómo elegir una primera ronda de ejemplos. La tarea mide cómo justificas esa decisión con el lote disponible. No hay que clasificar dígitos ni demostrar ahorro de tiempo.

## Puesta en marcha

Abre `clustering-digits.ipynb` con el kernel de Python del entorno `ud2`. Si ya tienes el entorno preparado, arranca JupyterLab desde la raíz de PIA con `pixi run --as-is -e ud2 jupyter lab`. El cuaderno no necesita descargar datos ni leer otros archivos: puede ejecutarse también desde una carpeta que solo contenga el `.ipynb`.

## Qué hacer y entregar

1. **Ejecución base (§§ 1–4):** ejecuta las celdas en orden. Conserva la salida con la forma de los datos, la tabla de los tres métodos y las figuras de tamaños y miniaturas.
2. **Intervención (§ 5):** anota qué esperas que pase con el ruido y el tamaño del grupo mayor. Cambia `EPS_PRUEBA` de `None` a `16`, ejecuta la celda y deja a la vista la tabla y la figura que resulten. Contrasta tu predicción con los cambios observados; usa los datos de las dos filas de DBSCAN.
3. **Decisión (§ 6):** completa la celda Markdown. Aplica los dos umbrales del piloto, respalda la elección con cifras y con dos filas de ejemplos identificables, y justifica el descarte de una alternativa. Explica qué revisarías primero, qué harías con la cola de ruido si existe y cómo compararías el proceso con la selección manual en un ensayo futuro. Antes de decidir, no consultes las etiquetas del dígito escrito.
4. **Auditoría (§ 7, opcional):** después de escribir la decisión, puedes usar las etiquetas reales para contrastar tu opción con los dígitos anotados. La auditoría no puntúa.

Entrega **un solo cuaderno**: `clustering-digits.ipynb`, con `EPS_PRUEBA = 16`, salidas visibles de referencia y variante, y la celda de decisión cumplimentada. Reinicia el kernel y ejecuta todas las celdas antes de guardar para comprobar que la evidencia se reproduce.

## Rúbrica propuesta (10 puntos)

| Evidencia | Puntos |
|---|---:|
| Ejecución reproducible: lote y espacio común, tres métodos y salidas base completas. | 2 |
| Intervención ejecutada con un solo cambio; comparación numérica de las dos filas de DBSCAN y contraste de la predicción. | 2 |
| Interpretación de silueta, cobertura y ruido; dos observaciones visuales localizables en las figuras. | 2 |
| Decisión justificada: aplica ambos umbrales y contrasta una opción con una alternativa. | 2 |
| Protocolo viable de primera revisión y propuesta concreta para comprobar si ayuda frente a la selección manual, sin atribuirse un ahorro no medido. | 2 |

## Uso de IA y relación con RA/CE

- Si usaste IA de forma relevante, decláralo en el cuaderno: herramienta, partes afectadas, qué aceptaste, modificaste o descartaste, qué decidiste y cómo lo verificaste. Añade una muestra representativa de las instrucciones y de su evolución, o evidencias equivalentes del proceso si seguiste SDD, según las [normas comunes](../../../docs/normas-entregas-y-uso-de-ia.md). Debes poder reproducir y defender el resultado.
- La tarea aporta evidencia para **RA2 c** (elección de método según el problema), **RA2 d** (cuaderno ejecutable con la intervención) y **RA2 e** (análisis de resultados y límites). La nota sobre 10 no se traslada automáticamente a los criterios.
