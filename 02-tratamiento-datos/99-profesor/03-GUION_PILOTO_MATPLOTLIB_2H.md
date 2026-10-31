# Piloto 2 h — Matplotlib con caso real

> Documento interno del profesorado. Prueba del formato: caso + demo + práctica + galería. No publicar en el repositorio del alumnado.

## 1. Qué se prueba

- Un **caso conductor** en lugar de un temario de gráficos.
- **Máximo 20 min de explicación por tramo**, con dos presentaciones cortas.
- **Demo del profesor con datos distintos** para modelar el proceso.
- Práctica en parejas con **checkpoints** y una galería final.
- Reutilizar los notebooks y la teoría existentes, sin reescribirlos.

**No** se prueba cubrir todo Matplotlib. Se prueba que el alumnado **elija, construya e interprete** gráficos para un problema.

## 2. Caso y decisión

**Caso:** informe para la dirección de una empresa de servicios digitales.

**Decisión:** la dirección va a revisar la política salarial y la carga de trabajo. Necesita evidencia visual para decidir:

- si ajusta el salario base por departamento;
- si usa media o mediana como referencia;
- si la experiencia se está premiando;
- si hay meses con sobrecarga.

**Datos:** 240 empleados sintéticos y una tabla mensual. El cuaderno los genera; no hay descargas.

**Entregable:** un panel 2×2 con cuatro gráficos, tres frases y una recomendación.

## 3. Material y reutilización

| Material actual | Uso en el piloto | Acción |
|---|---|---|
| `01-teoria/06-matplotlib-fundamentos.md` | Recordatorio de 5 min | Se queda como referencia. No se reescribe. |
| `02-ejemplos/07_matplotlib_fundamentos.ipynb` | Diagnóstico inicial | Solo una celda para comprobar `fig`/`ax`. |
| `01-teoria/07-matplotlib-parte1.md` | Fuente de la presentación A | Se mantiene como teoría completa. |
| `99-profesor/presentaciones/01-elegir-grafico.md` | Presentación A (proyectar) | Ya creada: 10 diapositivas (incluida portada). |
| `02-ejemplos/08_matplotlib_parte1.ipynb` | Demo en directo | Se proyectan 6–8 celdas: líneas, barras, histograma, dispersión, boxplot y panel. |
| `01-teoria/08-matplotlib-parte2.md` | Fuente de la presentación B | Se mantiene como teoría completa. |
| `99-profesor/presentaciones/02-construir-comunicar.md` | Presentación B (proyectar) | Ya creada: 10 diapositivas (incluida portada). |
| `02-ejemplos/09_matplotlib_parte2.ipynb` | Demo de personalización | Solo 3–4 celdas: leyenda, anotación y `savefig`. No recorrer `tips`/`flights`. |
| `02-ejemplos/10_matplotlib_avanzado.ipynb` | Ampliación | Fuera del piloto; autoestudio o reto. |
| `03-practicas/02_matplotlib_hazlo_tu.ipynb` | Práctica principal | Ya adaptada al caso: 240 filas, narración, checkpoints y panel final. |
| `03-practicas/entrega-graficas.md` | Entrega | Se mantiene para Plotly; el piloto usa `caso-informe-personal.md`. |
| `03-practicas/EDA_Visual_Practicas.ipynb` | Práctica posterior | No se usa en el piloto. |
| `04-evaluacion/rubrica.md` y `checklist-entrega.md` | Criterios | Se reutilizan; se añade una checklist breve del caso. |

**No se tira nada:** los notebooks 08/09, la teoría y el material avanzado siguen siendo válidos. Las presentaciones son extractos.

## 4. Orden de la sesión (120 min)

| Min | Tramo | Qué ocurre |
|---:|---|---|
| 0–5 | Caso y entrega | Leer la ficha, identificar la decisión y el entregable. |
| 5–10 | Recordatorio | `fig`/`ax`, `subplots`, títulos y unidades. Una celda de diagnóstico. |
| 10–22 | Presentación A | «Qué gráfico para qué»: líneas, barras, histograma, dispersión, boxplot. |
| 22–30 | Demo del profesor | Datos distintos: una librería. Un gráfico de barras de principio a fin. |
| 30–55 | Práctica A | Situaciones 1 y 2 en parejas. Checkpoints a los 10 y 20 min. |
| 55–65 | Descanso | — |
| 65–77 | Presentación B | «Construir y comunicar»: bins, escalas, color, leyenda, anotación, `savefig`. |
| 77–105 | Práctica B | Situaciones 3 y 4, panel 2×2 y recomendación. |
| 105–115 | Galería | Dos parejas presentan; se comparan decisiones. |
| 115–120 | Ticket | Decisión, evidencia y qué revisar. |

**Explicación real:** 12 + 8 + 12 = 32 min. **Práctica + galería:** 63 min.

## 5. Demo del profesor con datos distintos (8–10 min)

**Por qué:** modela el proceso con un caso que no es el suyo, evita copiar y demuestra que el método se transfiere. No es una clase de Matplotlib: es «cómo pienso yo antes de escribir código».

**Contexto:** una librería con tres sedes quiere saber cuál vende más al día.

**Pregunta:** «¿Qué sede tiene mejores ventas medias y cuánto se separa de las demás?».

**Datos:**

```python
import pandas as pd
import matplotlib.pyplot as plt

libreria = pd.DataFrame({
    "sede": ["Centro"] * 4 + ["Norte"] * 4 + ["Sur"] * 4,
    "dia": ["L", "M", "X", "J"] * 3,
    "ventas": [1200, 1350, 1280, 1500,
               900, 950, 1100, 980,
               1050, 1000, 1150, 1080],
})

medias = libreria.groupby("sede")["ventas"].mean()
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(medias.index, medias.values, color=["#4C78A8", "#F58518", "#54A24B"])
ax.set(title="Ventas medias por sede", xlabel="Sede", ylabel="Ventas medias (€/día)")
ax.bar_label(ax.containers[0], fmt="%.0f")
plt.show()
```

**Guion de la demo (8 min):**

1. **Leer la pregunta (1 min).** «No preguntan por la sede más grande, sino por ventas medias al día. La decisión sería dónde reforzar personal.»
2. **Elegir el gráfico (1 min).** «Comparo tres categorías; barras. Una línea no tiene sentido porque las sedes no son tiempo.»
3. **Construir (3 min).** Calcular la media con pandas y dibujar. Pensar en voz alta: «pandas calcula, Matplotlib representa».
4. **Etiquetar (1 min).** Título con unidades, ejes y valores sobre las barras.
5. **Interpretar (1 min).** «Centro ronda 1332 €/día; Norte, 982; Sur, 1070. Centro supera a Norte en torno a un 35 %.»
6. **Limitar (1 min).** «Son cuatro días; no sé si es estable. No puedo concluir que Centro sea mejor en general.»

**Qué no hacer:** no resolver las cinco situaciones, no enseñar todos los parámetros y no corregir el código de nadie durante la demo.

**Cierre:** «Ahora haréis lo mismo con los datos de empleados. Primero la pregunta, después el gráfico».

## 6. Situaciones y orden de trabajo

| Orden | Situación | Tiempo | Modo | Producto |
|---:|---|---:|---|---|
| 1 | Evolución mensual de proyectos y soporte | 8 min | Parejas | Gráfico de líneas |
| 2 | Salario por departamento: media y mediana | 12 min | Parejas | Barras |
| 3 | Distribución salarial y valores extremos | 8 min | Parejas | Histograma + boxplot |
| 4 | Experiencia y salario | 8 min | Parejas | Dispersión |
| 5 | Panel 2×2 y recomendación | 12 min | Parejas | Figura + PNG/SVG |
| 6 | Ticket | 5 min | Individual | Registro |

**Checkpoints:**

- **Minuto 40:** cada pareja tiene el gráfico de líneas y el de barras, con título y unidades.
- **Minuto 50:** el histograma y el boxplot están ejecutados; saben qué outliers ven.
- **Minuto 90:** la dispersión está ejecutada y anotado el punto máximo.
- **Minuto 102:** el panel está montado y exportado.

Si un checkpoint falla, se recorta la situación 1 o la 4, no el panel ni la interpretación.

## 7. Entregables y orden

El alumnado entrega **un único ZIP** con esta estructura:

```text
apellido_nombre_informe_personal/
├── informe_personal.ipynb
└── salidas_estaticas/
    ├── panel_personal.png
    └── panel_personal.svg
```

**Orden obligatorio dentro del cuaderno:**

1. Preparación y comprobación del entorno.
2. Situación 1: líneas.
3. Situación 2: barras con media y mediana.
4. Situación 3: histograma y boxplot.
5. Situación 4: dispersión.
6. Panel 2×2.
7. Tres frases: qué muestra cada bloque, qué no permite concluir.
8. Una recomendación para la dirección.
9. Ticket y registro de ayuda.

**Nombre del ZIP:** `apellido_nombre_informe_personal.zip`.

**Valoración:** binaria (hecho/no hecho). Entregar acredita asistencia; completo acredita seguimiento. No se corrige acierto ni se usa como prueba.

## 8. Evaluación del piloto

Checklist de 5 puntos para la galería:

- [ ] El gráfico responde a la pregunta.
- [ ] El tipo elegido está justificado.
- [ ] Título, ejes, unidades y leyenda son legibles.
- [ ] No hay escalas engañosas.
- [ ] La conclusión se apoya en el gráfico y menciona una limitación.

En la galería se eligen **dos parejas**: una con una decisión clara y otra con una mejora evidente. No se corrigen los 30 cuadernos uno a uno.

## 9. Contingencias

- **Si la explicación se alarga:** se recortan diapositivas, nunca la práctica.
- **Si falla el proyector:** la presentación se sustituye por dos celdas del notebook y la pizarra.
- **Si falla la descarga de datos:** no hay descarga; los datos se generan en el cuaderno.
- **Si el grupo va lento:** panel 1×2 con líneas y barras; se dejan histograma y dispersión para casa.
- **Si el grupo va rápido:** reto de crítica de un gráfico engañoso o comparación media/mediana con datos filtrados.
- **Si hay preguntas que desvían:** lista de dudas aparcadas y se resuelven en la galería.

## 10. Métricas del piloto

Al terminar, anotar solo tres cosas:

1. Minutos reales de cada explicación.
2. Cuántas parejas terminan la práctica base.
3. Cuántas llegan al panel completo o al reto.

Y una frase de valoración: qué funcionó, qué sobró y qué falta.

## 11. Antes de clase

- [x] Cuaderno `02_matplotlib_hazlo_tu.ipynb` adaptado al caso: 240 filas, narración, checkpoints y panel.
- [x] Presentaciones cortas creadas en `99-profesor/presentaciones/`.
- [ ] Publicar `caso-informe-personal.md` y el cuaderno en Moodle.
- [ ] Crear la tarea de entrega del ZIP y permitir reentrega.
- [ ] Probar el kernel, `pandas` y `matplotlib` en el equipo del aula.
- [ ] Tener preparada la demo de la librería y el cronómetro visible.
- [ ] Imprimir o compartir la ficha del caso; no proyectar el cuaderno entero.
