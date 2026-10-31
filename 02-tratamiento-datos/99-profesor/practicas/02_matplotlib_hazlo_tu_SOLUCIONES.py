"""Referencia DOCENTE del piloto «informe de personal». Ejecutar en una carpeta de trabajo.

No distribuir como enunciado. Las decisiones visuales admiten alternativas.
La entrega del alumnado se valora como seguimiento, no con estos resultados
como una prueba automática de acierto.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 240
departamentos = np.array(["Datos"] * 60 + ["Web"] * 60 + ["Sistemas"] * 60 + ["Soporte"] * 60)
base = {"Datos": 2900, "Web": 2500, "Sistemas": 2700, "Soporte": 2200}

experiencia = rng.integers(0, 26, n)
salario = np.array([base[d] for d in departamentos]) + 45 * experiencia + rng.normal(0, 250, n)
idx_atipicos = rng.choice(n, 8, replace=False)
salario[idx_atipicos] *= rng.uniform(2.2, 3.2, len(idx_atipicos))

edad = np.clip(22 + experiencia + rng.integers(0, 10, n), 22, 64)
horas_semana = rng.normal(40, 3, n).round(1)
satisfaccion = rng.normal(7, 1.5, n).clip(1, 10).round(1)
satisfaccion[rng.choice(n, 12, replace=False)] = np.nan

empleados = pd.DataFrame({
    "id": np.arange(1, n + 1),
    "departamento": departamentos,
    "edad": edad,
    "experiencia": experiencia,
    "salario": salario.round(2),
    "horas_semana": horas_semana,
    "satisfaccion": satisfaccion,
})

mensual = pd.DataFrame({
    "mes": np.arange(1, 13),
    "proyectos": [9, 10, 11, 12, 13, 12, 10, 9, 12, 14, 15, 17],
    "soporte": [12, 11, 13, 12, 14, 15, 13, 12, 16, 18, 21, 23],
    "horas_extra": [6, 5, 7, 6, 9, 10, 8, 7, 12, 15, 19, 22],
})

salida = Path("salidas_estaticas")
salida.mkdir(exist_ok=True)
plt.style.use("default")

# 1. Dos series temporales.
fig_lineas, ax_lineas = plt.subplots(figsize=(7, 4), layout="constrained")
for columna, marcador in [("proyectos", "o"), ("soporte", "s")]:
    ax_lineas.plot(mensual["mes"], mensual[columna], marker=marcador, label=columna)
ax_lineas.set(title="Intervenciones por mes", xlabel="Mes", ylabel="Número de intervenciones")
ax_lineas.legend()
plt.show()

# 2. Barras agrupadas media/mediana e histograma.
medias = empleados.groupby("departamento")["salario"].mean()
medianas = empleados.groupby("departamento")["salario"].median()
fig_salarios, ax_salarios = plt.subplots(figsize=(7, 4), layout="constrained")
x = np.arange(len(medias))
ancho = 0.38
ax_salarios.bar(x - ancho / 2, medias.values, width=ancho, label="Media")
ax_salarios.bar(x + ancho / 2, medianas.values, width=ancho, label="Mediana")
ax_salarios.set_xticks(x, medias.index)
ax_salarios.set(title="Salario por departamento", xlabel="Departamento", ylabel="Salario mensual (€)")
ax_salarios.legend()
plt.show()

# 3. Distribución y cajas por departamento.
nombres = sorted(empleados["departamento"].unique())
grupos = [empleados.loc[empleados["departamento"] == nombre, "salario"] for nombre in nombres]
fig_distribucion, axs_distribucion = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
axs_distribucion[0].hist(empleados["salario"], bins=12, density=False, edgecolor="black")
axs_distribucion[0].set(title="Distribución salarial", xlabel="Salario mensual (€)", ylabel="Empleados")
axs_distribucion[1].boxplot(grupos)
axs_distribucion[1].set_xticks([1, 2, 3, 4], nombres)
axs_distribucion[1].set(title="Salario por departamento", xlabel="Departamento", ylabel="Salario mensual (€)")
plt.show()

# 4. Dispersión experiencia-salario.
fig_relacion, ax_relacion = plt.subplots(figsize=(7, 4), layout="constrained")
puntos = ax_relacion.scatter(
    empleados["experiencia"], empleados["salario"],
    c=empleados["experiencia"], cmap="viridis", alpha=0.65,
)
fig_relacion.colorbar(puntos, ax=ax_relacion, label="Experiencia (años)")
maximo = empleados.loc[empleados["salario"].idxmax()]
mediana = empleados["salario"].median()
ax_relacion.annotate(
    f"Máximo: id {maximo['id']}",
    xy=(maximo["experiencia"], maximo["salario"]),
    xytext=(maximo["experiencia"] - 7, maximo["salario"] - 1800),
    arrowprops={"arrowstyle": "->"},
)
ax_relacion.axhline(mediana, color="black", linestyle="--", label=f"Mediana: {mediana:,.0f} €")
ax_relacion.set(title="Experiencia y salario", xlabel="Experiencia (años)", ylabel="Salario mensual (€)")
ax_relacion.legend()
plt.show()

# 5. Panel final y exportación.
fig_panel, axs_panel = plt.subplots(2, 2, figsize=(12, 8), layout="constrained")
for columna in ["proyectos", "soporte"]:
    axs_panel[0, 0].plot(mensual["mes"], mensual[columna], marker="o", label=columna)
axs_panel[0, 0].set(title="Intervenciones por mes", xlabel="Mes", ylabel="Intervenciones")
axs_panel[0, 0].legend()
axs_panel[0, 1].bar(medias.index, medias.values)
axs_panel[0, 1].set(title="Salario medio", xlabel="Departamento", ylabel="Salario mensual (€)")
axs_panel[1, 0].hist(empleados["salario"], bins=12, edgecolor="black")
axs_panel[1, 0].set(title="Distribución salarial", xlabel="Salario mensual (€)", ylabel="Empleados")
axs_panel[1, 1].scatter(empleados["experiencia"], empleados["salario"], alpha=0.6)
axs_panel[1, 1].annotate(
    f"Máximo: id {maximo['id']}",
    xy=(maximo["experiencia"], maximo["salario"]),
    xytext=(maximo["experiencia"] - 7, maximo["salario"] - 1800),
    arrowprops={"arrowstyle": "->"},
)
axs_panel[1, 1].axhline(mediana, color="black", linestyle="--", label=f"Mediana: {mediana:,.0f} €")
axs_panel[1, 1].set(title="Experiencia y salario", xlabel="Experiencia (años)", ylabel="Salario mensual (€)")
axs_panel[1, 1].legend()
fig_panel.savefig(salida / "panel_personal.png", dpi=150, bbox_inches="tight")
fig_panel.savefig(salida / "panel_personal.svg", bbox_inches="tight")
plt.show()

# Referencias de interpretación: media vs mediana, cola derecha, outliers.
print("Medias:", medias.round(2).to_dict())
print("Medianas:", medianas.round(2).to_dict())
print("Máximo:", maximo[["id", "departamento", "experiencia", "salario"]].to_dict())
print("Mediana global:", round(mediana, 2))
print("Panel exportado en", salida.resolve())
