"""Referencia DOCENTE de la sesión Titanic (3 h). Ejecutar en una carpeta de trabajo.

No distribuir como enunciado. Las decisiones de gráficos admiten alternativas.
No se entrena ningún modelo: solo se prepara el preprocesado sin fuga.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotly.express as px
import seaborn as sns

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

base = Path(__file__).resolve().parents[2]
ruta = base / "05-recursos/datasets/titanic.csv"
titanic = pd.read_csv(ruta)
titanic["Survived_label"] = titanic["Survived"].map({0: "No", 1: "Sí"})
sns.set_theme(style="whitegrid", palette="muted")

print("Ruta:", ruta)
print("Filas y columnas:", titanic.shape)
print(titanic.isna().sum().sort_values(ascending=False).head(6))

# 1. Seaborn: recuento, tasa y tarifa.
fig_sns, axs = plt.subplots(1, 3, figsize=(15, 4), layout="constrained")
sns.countplot(data=titanic, x="Survived_label", hue="Sex", hue_order=["female", "male"], ax=axs[0])
axs[0].set(title="Recuento por supervivencia y sexo", xlabel="Supervivencia", ylabel="Personas")
sns.barplot(data=titanic, x="Pclass", y="Survived", hue="Sex", hue_order=["female", "male"], errorbar=None, ax=axs[1])
axs[1].set(title="Tasa de supervivencia", xlabel="Clase", ylabel="Proporción")
sns.boxplot(data=titanic, x="Pclass", y="Fare", ax=axs[2])
axs[2].set(title="Tarifa por clase", xlabel="Clase", ylabel="Tarifa (libras esterlinas)")
plt.show()

# 2. Plotly: dispersión interactiva y HTML autónomo.
fig_plotly = px.scatter(
    titanic,
    x="Age",
    y="Fare",
    color="Survived_label",
    hover_data=["Sex", "Pclass", "Embarked"],
    opacity=0.7,
    labels={"Age": "Edad (años)", "Fare": "Tarifa (libras esterlinas)", "Survived_label": "Supervivió"},
    title="Edad, tarifa y supervivencia",
)
fig_plotly.write_html("titanic_interactivo.html", include_plotlyjs=True, full_html=True)
fig_plotly.show()

# 3. EDA: tabla de tasas, nulos y tasa global.
pivot = titanic.pivot_table(index="Pclass", columns="Sex", values="Survived", aggfunc="mean")
nulos = titanic.isna().sum().sort_values(ascending=False)
tasa = titanic["Survived"].mean()
print("\nTasa de supervivencia por clase y sexo:\n", pivot.round(3))
print("Tasa global:", round(tasa, 3))

# 4. Preparación para ML: split y preprocesado sin fuga.
# El EDA global anterior es descriptivo: al evaluar un modelo, se reservaría
# test antes de explorar/seleccionar variables. Aquí se practica la mecánica.
columnas_fuera = ["PassengerId", "Name", "Ticket", "Cabin", "Survived", "Survived_label"]
X = titanic.drop(columns=columnas_fuera)
y = titanic["Survived"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

numericas = ["Age", "Fare", "SibSp", "Parch"]
categoricas = ["Pclass", "Sex", "Embarked"]

preprocesado = ColumnTransformer([
    ("num", Pipeline([
        ("imputar", SimpleImputer(strategy="median")),
        ("escalar", StandardScaler()),
    ]), numericas),
    ("cat", Pipeline([
        ("imputar", SimpleImputer(strategy="most_frequent")),
        ("codificar", OneHotEncoder(sparse_output=False, handle_unknown="ignore")),
    ]), categoricas),
])

X_train_prep = preprocesado.fit_transform(X_train)
X_test_prep = preprocesado.transform(X_test)

print("\nX_train_prep:", X_train_prep.shape)
print("X_test_prep:", X_test_prep.shape)
print("NaN en train:", int(np.isnan(np.asarray(X_train_prep)).sum()))
print("Columnas:", list(preprocesado.get_feature_names_out()))
