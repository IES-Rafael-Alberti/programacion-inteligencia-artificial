# Décima clase de PIA — Matplotlib partes 1 y 2 (120 min)

> Documento interno del profesorado. No publicar en el repositorio del alumnado ni en Moodle.
>
> **Nota (2026-10-28):** para el piloto de 2 h con formato de caso, usar `03-GUION_PILOTO_MATPLOTLIB_2H.md`. Este documento queda como referencia detallada de celdas y precauciones.

## 1. Punto de partida confirmado

Ya se han trabajado el guion de la octava clase, la sesión de entornos, EDA sin gráficas, EDA visual y `07_matplotlib_fundamentos.ipynb`. Hoy se retoma desde **`08_matplotlib_parte1.ipynb`**, después **`09_matplotlib_parte2.ipynb`**, hasta donde llegue el grupo en dos horas. No repetir completos los bloques anteriores.

**Objetivo mínimo:** elegir entre líneas, barras, histograma, dispersión y boxplot; producir una figura legible y un panel sencillo. **Objetivo si el ritmo lo permite:** entrar en anotaciones, leyendas y exportación de parte 2. No prometer terminar ambos notebooks.

**Atención a los nombres:** el fichero `08_matplotlib_parte1.ipynb` contiene secciones internas llamadas «Parte 1», «Parte 2», «Parte 3» y «Parte 4». Son secciones del mismo fichero. El segundo fichero de la sesión es `09_matplotlib_parte2.ipynb`, centrado en personalización y presentación.

## 2. Material y preparación Moodle

Rutas relativas a `02-tratamiento-datos/`:

| Uso | Material |
|---|---|
| Recordatorio breve, no repetir entero | `02-ejemplos/07_matplotlib_fundamentos.ipynb` |
| Ejemplos en directo | `02-ejemplos/08_matplotlib_parte1.ipynb`, `02-ejemplos/09_matplotlib_parte2.ipynb` |
| Consulta, no lectura lineal | `01-teoria/07-matplotlib-parte1.md`, `01-teoria/08-matplotlib-parte2.md` |
| Cierre estático al terminar ese bloque | `03-practicas/02_matplotlib_hazlo_tu.ipynb` |
| Cierre interactivo, para otra clase | `03-practicas/03_plotly_hazlo_tu.ipynb`, tras `02-ejemplos/17_plotly_express_interactivo.ipynb` |
| Qué entregar exactamente | `03-practicas/entrega-graficas.md` |
| Referencias de solución privadas | `99-profesor/practicas/02_matplotlib_hazlo_tu_SOLUCIONES.py`, `99-profesor/practicas/03_plotly_hazlo_tu_SOLUCIONES.py` |

### Antes de clase

- [ ] Publicar/verificar los notebooks **08 y 09** como recursos descargables en UD2.
- [ ] Dejar preparado el cuaderno estático y su [documento de entrega](../03-practicas/entrega-graficas.md). Activar la tarea **solo al acabar el bloque estático**, aunque sea en otra sesión.
- [ ] Tarea «Gráficas estáticas — hazlo tú»: entrega individual de ZIP según el documento; sin nota numérica, registro hecho/no hecho. Permitir completar después de clase; no fijar hoy un cierre que bloquee la continuación.
- [ ] Mantener el cierre interactivo preparado para otra clase, sin entrega exigida hoy.
- [ ] Comprobar versiones e intérprete en el **kernel del notebook**, no solo en el terminal.
- [ ] Probar antes de clase la carga de `tips` y `flights` de Seaborn que usa 09; puede requerir red/caché. Los nuevos «hazlo tú» no descargan datos.

```python
import sys
import pandas as pd
import matplotlib
print(sys.executable)
print('pandas:', pd.__version__, '| Matplotlib:', matplotlib.__version__)
```

Reutilizar el entorno de visualización ya usado; **`default` de Pixi no declara Matplotlib actualmente**. Si falta una dependencia, añadirla con el gestor de ese entorno siguiendo `01-teoria/10a-guia-proyecto-python-pixi.md`, sin instalar en el Python del sistema. No modificar hoy `pixi.toml`/`pixi.lock` del curso para resolver una incidencia de un equipo. Parte 2 necesita Seaborn; Plotly se comprueba cuando se prepare su clase.

## 3. Ritmo orientativo: 0–120 min

| Minutos | Trabajo | Comprobación y práctica |
|---|---|---|
| 0–8 | Recordatorio de entornos | Cada estudiante muestra `sys.executable` y versiones; explica dónde instalaría una dependencia. |
| 8–15 | Recuperar EDA, EDA visual y fundamentos | Pregunta → dato/resumen → gráfico → interpretación. Reconocer Figure y Axes; no repetir el EDA. |
| 15–35 | 08: líneas y barras | Predicción → ejecutar → cambiar marcador/orden/título. Distinguir evolución de categorías. |
| 35–55 | 08: histograma, dispersión y boxplot | Cambiar bins y alpha; explicar qué muestra cada gráfico. Tarta: mención breve, no prioridad. |
| 55–65 | Descanso | — |
| 65–85 | 08: tamaño, ejes y panel | Pasar de pyplot a `fig, axs`; construir un 1×2 y ampliar a 2×2 si sale. |
| 85–100 | Entrar en 09 si la base está asentada | Una anotación real, leyenda y `fig.savefig`. Si no, consolidar el panel de 08. |
| 100–115 | Continuación o comienzo del cierre estático | Si el bloque estático está acabado, empezar el «hazlo tú»; si no, seguir el punto real. No forzar su finalización hoy. |
| 115–120 | Ticket y registro del avance | Guardar notebooks y anotar el encabezado exacto desde el que continuar. |

No son 120 minutos de explicación: cada tramo alterna **encuadre de 2–3 min → ejecutar con predicción → modificar por el alumnado durante 3–5 min → interpretar**. Se recortan ejemplos repetidos, no el tiempo de escribir y probar.

## 4. Guía de conducción

### Arranque: recordar lo útil de entornos y EDA (0–15)

Preguntas rápidas: «¿el kernel usa el mismo Python que tu terminal?», «¿qué harías si falta Matplotlib?», «¿por qué un histograma y un gráfico de barras no contestan lo mismo?».

El alumnado ejecuta la celda de diagnóstico. Recuperar una gráfica del EDA visual ya visto: qué pregunta responde, qué variables usa y qué no permite concluir. Un minuto para recordar `plt.subplots()` y etiquetas con unidades.

### Líneas y barras (15–35)

En 08 abrir «Gráfico de Líneas» y «Gráfico de Barras». Antes de ejecutar, anticipar puntos/categorías. Después, cada estudiante modifica un marcador y un título, y cambia la altura de una barra para comprobar qué representa.

- Líneas: hay orden en X; no unir categorías arbitrarias como si fueran tiempo.
- Barras: decidir si se representa recuento, suma o media antes de dibujar.
- Pregunta de salida: «¿qué parte es cálculo con pandas y qué parte es representación?».

### Distribuciones y relaciones (35–55)

En 08 ir a «Histograma», «Gráfico de Dispersión» y «Boxplot». No enseñar cada parámetro del catálogo.

- **Histograma:** probar `bins=10` y `bins=30`. El ejemplo existente usa `density=True`: su eje Y es **densidad**, no frecuencia. Para contar, usar `density=False` y rotular «Número de observaciones».
- **Dispersión:** cambiar alpha; una nube no implica causalidad. Evitar atribuir tendencias a datos aleatorios independientes.
- **Boxplot:** mediana, caja y bigotes; los puntos fuera de bigotes son candidatos a revisar, no errores automáticamente. El ejemplo horizontal de 08 lleva rótulos intercambiados: X es valor y Y grupo. Se puede omitir `vert` para el vertical por defecto y evitar su deprecación en versiones recientes.
- Tarta: mostrar para qué sirve en un minuto si cabe; barras suelen facilitar comparaciones. No perder práctica por decoraciones.

### Panel, tamaño y ejes (65–85)

En **el mismo fichero 08**, abrir «Ajuste del Tamaño», «Múltiples Gráficas» y «Configuración de Gráficos Múltiples».

```python
fig, axs = plt.subplots(1, 2, figsize=(10, 4), layout='constrained')
axs[0].bar(['A', 'B', 'C'], [5, 8, 3])
axs[0].set(title='Recuento por categoría', xlabel='Categoría', ylabel='Recuento')
axs[1].scatter([1, 2, 3, 4], [2, 5, 4, 7], alpha=0.7)
axs[1].set(title='Relación entre variables', xlabel='X', ylabel='Y')
plt.show()
```

Cada estudiante cambia el gráfico derecho y explica qué `Axes` está modificando. Después, si hay soltura, 2×2 y acceso `axs[fila, columna]`.

No compartir ejes que representen magnitudes distintas. No fijar límites que oculten extremos sin explicar el recorte. En el ejemplo logarítmico de 08 aparece cero: recordar que el logaritmo exige valores positivos; no transformar a log por estética. Spines desplazados y archivos `.mplstyle` quedan como consulta.

### Parte 2: personalizar para comunicar (85–100, condicionado al ritmo)

En 09 seleccionar «Anotaciones y texto», «Leyendas y títulos» y «Guardado y exportación». No hace falta recorrer todos sus ejemplos ni adelantar una clase de Seaborn.

1. Recuperar una figura propia y guardar referencias `fig` y `ax`.
2. Calcular el punto máximo y anotarlo; no colocar una flecha en coordenadas arbitrarias y llamarla dato observado.
3. Hacer legibles leyenda, títulos y unidades. Añadir una referencia como la mediana solo si responde a una pregunta.
4. `fig.savefig('grafica.png', dpi=150, bbox_inches='tight')` **antes de** `plt.show()`; abrir el archivo.

Si falla la descarga de los datasets de 09, usar los datos locales de preparación del «hazlo tú» para practicar estas mismas técnicas, manteniendo el trabajo en los equipos. `groupby`/`pivot_table` de categorías pueden emitir avisos de `observed`; explicar y pasar el valor explícito si se ejecutan esas celdas.

**Estilos:** consultar `plt.style.available`; `ggplot`, `bmh` y `fivethirtyeight` siguen siendo estilos válidos si aparecen en esa lista. No seguir la afirmación antigua de la teoría de 07 de que se han eliminado. `plt.style.context(...)` sirve para un cambio local; cambiar un estilo después de crear todos los Axes no los rediseña retroactivamente.

**R, comparación breve si cabe:** sobre los mismos salarios, `hist()` ↔ `ax.hist()` y `boxplot()` ↔ `ax.boxplot()`. Basta proyectar equivalencias en 1–2 minutos de este tramo. No instalar R ni exigir un segundo entregable; R sigue siendo complementario.

### Cierre o continuación (100–120)

El cierre estático está pensado para **35–50 min**, no para encajarlo entero en los últimos quince. Se activa cuando se haya trabajado elección de gráfico, panel y exportación. Hoy puede empezarse y continuarse otro día. Si falta esa base, no se activa todavía y se sigue con los ejemplos.

Ticket breve: una frase sobre barras/histograma, otra sobre `fig`/`ax`, y el punto concreto que queda por practicar. El profesor registra:

- Último encabezado y última celda trabajados de 08 o 09.
- Qué pudo ejecutar/modificar el grupo y qué incidencias quedan.
- Si el cierre estático está sin activar, iniciado o terminado.
- Siguiente comienzo: terminar 08 → seguir 09 → cierre estático → continuar el itinerario de visualización y, en otra clase, interactivas.

## 5. Dos «hazlo tú», dos momentos

### A. Gráficas estáticas

`03-practicas/02_matplotlib_hazlo_tu.ipynb`: datos pequeños sintéticos, sin archivos externos; líneas, barras/histograma, dispersión/boxplot y panel 2×2 con anotación y PNG/SVG. Tiene celdas de trabajo y reflexión. No es repetir el notebook entero ni copiar todas las soluciones.

### B. Gráficas interactivas (otra clase)

`03-practicas/03_plotly_hazlo_tu.ipynb`: reutiliza exactamente los mismos datos con Plotly Express, siguiendo el ejemplo existente `17_plotly_express_interactivo.ipynb`. Hover, leyenda, zoom, facetas y HTML autónomo. Preparado, **no activado para hoy**. Altair/Panel conservan su lugar en el itinerario; este cierre no exige instalarlos ni pretende cubrir todas las librerías interactivas.

Antes de esa futura clase, probar `import plotly.express` en su kernel. Un Plotly antiguo puede fallar con NumPy 2 por `np.bool8`: resolver la compatibilidad en el entorno elegido, no parchear NumPy ni actualizar el Python del sistema. Referencia probada: pandas 2.3.3, Plotly 6.9.0; el cierre estático se validó con Matplotlib 3.9.2 y 3.11.2.

**Ambas actividades:** trabajo en pareja, cuaderno y entrega individuales; seguimiento hecho/no hecho y registro de completitud, sin nota de acierto. No añadir ponderaciones ni pruebas nuevas. Archivos, plantilla y lista de control en [entrega-graficas.md](../03-practicas/entrega-graficas.md). No aplicar automáticamente los porcentajes de la rúbrica general de UD2 a estos cierres de seguimiento.
