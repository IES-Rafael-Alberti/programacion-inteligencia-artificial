---
marp: true
paginate: true
theme: default
---

# Elegir el gráfico

## Informe de personal · 2 h

La pregunta manda. El gráfico es una herramienta, no el objetivo.

---

## 1. Primero la pregunta

- ¿Evoluciona algo en el tiempo?
- ¿Comparo categorías?
- ¿Quiero ver una distribución?
- ¿Busco una relación entre dos variables?
- ¿Quiero mostrar una composición?

**Si no sabes qué pregunta respondes, no dibujes todavía.**

---

## 2. Líneas

**Para qué:** evolución o tendencia con un orden claro (meses, años, pasos).

**Cuándo no:** categorías sin orden (departamentos, sedes) o comparar magnitudes sueltas.

**Truco:** una línea por serie, marcador y leyenda; no más de 3–4 series.

---

## 3. Barras

**Para qué:** comparar categorías: salario por departamento, ventas por sede, recuentos.

**Media o mediana:** la media se mueve con los extremos; la mediana resiste mejor.

**Cuándo no:** para ver la forma de una distribución; para eso, histograma o caja.

---

## 4. Histograma

**Para qué:** ver cómo se distribuye una variable numérica: centro, dispersión, cola, huecos.

**Bins:** pocos ocultan detalle; demasiados generan ruido. Prueba y justifica.

**Cuidado:** `density=True` muestra densidad, no número de personas.

---

## 5. Dispersión

**Para qué:** estudiar la relación entre dos variables numéricas.

**Cuidado:** una nube de puntos no demuestra causalidad. Puede haber una tercera variable.

**Truco:** `alpha` para ver solapes; color solo si añade información.

---

## 6. Boxplot

**Para qué:** comparar distribuciones entre grupos y detectar valores extremos.

**Lee:** mediana, caja (Q1–Q3), bigotes y puntos fuera.

**Cuidado:** un outlier no es automáticamente un error; primero investiga.

---

## 7. Composición

**Barras apiladas:** comparar partes dentro de categorías.

**Tarta:** solo con pocas categorías y si la suma es el 100 %.

**Cuándo no:** muchas categorías o diferencias pequeñas; mejor barras.

---

## 8. Árbol de decisión

| Pregunta | Gráfico |
|---|---|
| Evolución en el tiempo | Líneas |
| Comparar categorías | Barras |
| Distribución | Histograma / caja |
| Relación entre dos variables | Dispersión |
| Composición | Barras apiladas |

**Si dudas:** prueba dos, compara y justifica cuál responde mejor.

---

## 9. Antes de pasar al código

- ¿Qué decisión va a tomar la dirección con este gráfico?
- ¿Qué gráfico responde mejor a esa pregunta?
- ¿Qué **no** va a poder concluir?

Ahora sí: datos, código y etiquetas.
