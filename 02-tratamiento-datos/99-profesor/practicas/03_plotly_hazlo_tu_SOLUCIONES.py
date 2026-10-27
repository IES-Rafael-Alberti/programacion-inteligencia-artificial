"""Referencia DOCENTE del cierre interactivo, para otra clase.

Ejecutar en una carpeta de trabajo. No distribuir como enunciado.
El HTML debe probarse en navegador; crear el archivo no verifica el hover.
"""
from pathlib import Path

import pandas as pd
import plotly.express as px


empleados = pd.DataFrame({
    "id": range(1, 13),
    "departamento": ["Datos"] * 4 + ["Web"] * 4 + ["Sistemas"] * 4,
    "edad": [25, 32, 41, 50, 24, 30, 38, 46, 26, 34, 42, 54],
    "experiencia": [1, 5, 12, 20, 1, 4, 10, 18, 2, 7, 15, 25],
    "salario": [1800, 2200, 2800, 3600, 1700, 2100, 2600, 3400, 1900, 2300, 3000, 4200],
})
mensual = pd.DataFrame({
    "mes": [1, 2, 3, 4, 5, 6],
    "proyectos": [8, 10, 9, 13, 14, 16],
    "soporte": [12, 11, 14, 13, 15, 17],
})
salida = Path("salidas_interactivas")
salida.mkdir(exist_ok=True)
unidades = {"edad": "Edad (años)", "salario": "Salario mensual (€)",
            "departamento": "Departamento", "experiencia": "Experiencia (años)"}

fig_hist = px.histogram(empleados, x="salario", nbins=6, labels=unidades,
                       title="Distribución salarial")
fig_hist.update_layout(yaxis_title="Empleados")
fig_hist.show()
fig_hist_cambio = px.histogram(empleados, x="salario", nbins=4, labels=unidades,
                              title="Distribución salarial: otra agrupación")
fig_hist_cambio.show()

fig_interactiva = px.scatter(empleados, x="edad", y="salario", color="departamento",
                             hover_data=["id", "experiencia"], opacity=0.7,
                             labels=unidades, title="Edad y salario por departamento")
fig_interactiva.show()
fig_facetas = px.scatter(empleados, x="edad", y="salario", color="departamento",
                         facet_col="departamento", hover_data=["id", "experiencia"],
                         labels=unidades, title="Comparación por departamento")
fig_facetas.show()
fig_box = px.box(empleados, x="departamento", y="salario", points="all",
                 labels=unidades, title="Distribución por departamento")
fig_box.show()

fig_interactiva.write_html(salida / "dispersion_interactiva.html",
                           include_plotlyjs=True, full_html=True)
print("HTML autónomo:", (salida / "dispersion_interactiva.html").resolve())

# Comprobación manual posterior: hover id12 (54,4200, experiencia25), leyenda
# Web (4 puntos), zoom y restauración. Ocultar traza no modifica empleados.
# HTML con JS incluido funciona sin CDN y pesa más. Un PNG sirve para imprimir,
# pero no conserva hover ni la posibilidad de explorar puntos.
