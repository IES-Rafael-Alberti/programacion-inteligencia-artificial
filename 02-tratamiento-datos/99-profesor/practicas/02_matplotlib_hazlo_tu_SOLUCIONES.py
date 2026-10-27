"""Referencia DOCENTE del cierre estático. Ejecutar en una carpeta de trabajo.

No distribuir como enunciado. Las decisiones visuales admiten alternativas.
La entrega del alumnado se valora como seguimiento, no con estos resultados
como una prueba automática de acierto.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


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
salida = Path("salidas_estaticas")
salida.mkdir(exist_ok=True)
plt.style.use("default")

# 1. Dos series ordenadas temporalmente.
fig_lineas, ax = plt.subplots(figsize=(7, 4), layout="constrained")
for columna, marcador in [("proyectos", "o"), ("soporte", "s")]:
    ax.plot(mensual["mes"], mensual[columna], marker=marcador, label=columna)
ax.set(title="Intervenciones por mes", xlabel="Mes", ylabel="Número de intervenciones")
ax.legend()
plt.show()

# 2. La media se calcula antes de representar las barras.
medias = empleados.groupby("departamento")["salario"].mean()
fig_distribucion, axs = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
axs[0].bar(medias.index, medias.values)
axs[0].set(title="Salario medio", xlabel="Departamento", ylabel="Salario mensual (€)")
cuentas, bordes, _ = axs[1].hist(empleados["salario"], bins=6, density=False)
axs[1].set(title="Distribución salarial", xlabel="Salario mensual (€)", ylabel="Empleados")
plt.show()
# Prueba de modificación: los bins cambian el dibujo, no las observaciones.
fig_bins, axs = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
for ax, bins in zip(axs, [4, 8]):
    ax.hist(empleados["salario"], bins=bins)
    ax.set(title=f"{bins} intervalos", xlabel="Salario mensual (€)", ylabel="Empleados")
plt.show()

# 3. Color cuantitativo con barra; tres distribuciones por departamento.
fig_relacion, axs = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
puntos = axs[0].scatter(empleados["edad"], empleados["salario"],
                        c=empleados["experiencia"], cmap="viridis", alpha=0.7)
fig_relacion.colorbar(puntos, ax=axs[0], label="Experiencia (años)")
axs[0].set(title="Edad y salario", xlabel="Edad (años)", ylabel="Salario mensual (€)")
nombres = sorted(empleados["departamento"].unique())
grupos = [empleados.loc[empleados["departamento"] == nombre, "salario"] for nombre in nombres]
axs[1].boxplot(grupos)
axs[1].set_xticks([1, 2, 3], nombres)
axs[1].set(title="Dispersión por departamento", xlabel="Departamento", ylabel="Salario mensual (€)")
plt.show()

# 4. Panel final: figuras independientes, no compartir unidades distintas.
with plt.style.context("ggplot"):
    fig_panel, axs = plt.subplots(2, 2, figsize=(11, 8), layout="constrained")
    for columna in ["proyectos", "soporte"]:
        axs[0, 0].plot(mensual["mes"], mensual[columna], marker="o", label=columna)
    axs[0, 0].set(title="Intervenciones por mes", xlabel="Mes", ylabel="Intervenciones")
    axs[0, 0].legend()
    axs[0, 1].bar(medias.index, medias.values)
    axs[0, 1].set(title="Salario medio", xlabel="Departamento", ylabel="Salario mensual (€)")
    axs[1, 0].hist(empleados["salario"], bins=6)
    axs[1, 0].set(title="Distribución salarial", xlabel="Salario mensual (€)", ylabel="Empleados")
    axs[1, 1].scatter(empleados["edad"], empleados["salario"], alpha=0.6)
    maximo = empleados.loc[empleados["salario"].idxmax()]
    axs[1, 1].annotate(f"Máximo: id {maximo['id']}",
                     xy=(maximo["edad"], maximo["salario"]), xytext=(34, 4000),
                     arrowprops={"arrowstyle": "->"})
    mediana = empleados["salario"].median()
    axs[1, 1].axhline(mediana, color="black", linestyle="--", label=f"Mediana: {mediana:g} €")
    axs[1, 1].set(title="Edad y salario", xlabel="Edad (años)", ylabel="Salario mensual (€)")
    axs[1, 1].legend()
    fig_panel.savefig(salida / "panel_estatico.png", dpi=150, bbox_inches="tight")
    fig_panel.savefig(salida / "panel_estatico.svg", bbox_inches="tight")
    plt.show()

# Referencias de interpretación: bins cambia agrupación; alpha, opacidad.
# Los gráficos no añaden evidencia causal; son solo 12 datos sintéticos.
# Apertura externa y declaración de ayuda: deben registrarlas los estudiantes.
print("Medias:", medias.to_dict(), "| mediana:", mediana)
print("Panel exportado en", salida.resolve())
