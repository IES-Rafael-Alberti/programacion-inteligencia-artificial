---
marp: true
paginate: true
theme: default
---

# Construir y comunicar

## Del dato a una figura que se entiende

---

## 1. `fig` y `ax`

- `fig`: la figura completa.
- `ax`: cada zona de dibujo.
- `fig, ax = plt.subplots(...)`.
- Varios gráficos: `fig, axs = plt.subplots(2, 2, ...)`.

**Regla:** modifica el `ax` que corresponde; no mezcles `plt.*` y `ax.*` sin saber dónde dibujas.

---

## 2. Títulos, ejes y unidades

- Título: qué se ve, no «Gráfico 1».
- Eje X: variable y unidad.
- Eje Y: variable y unidad.
- Leyenda: solo si hay más de una serie.

**Prueba:** si alguien ve la figura sin el código, ¿entiende qué mide?

---

## 3. Bins y escalas

- Prueba varios `bins`; no hay uno universal.
- `density=True` cambia el eje Y a densidad.
- No trunques el eje Y para exagerar diferencias.
- Log solo con valores positivos y si la pregunta lo justifica.

**Un eje truncado puede convertir una diferencia pequeña en una montaña.**

---

## 4. Color y transparencia

- Color con significado: grupo, intensidad o categoría.
- `alpha` para solapes; no para esconder datos.
- Evita arcoíris y combinaciones rojo/verde sin necesidad.
- Máximo dos o tres colores si no hay una variable que los justifique.

---

## 5. Leyenda y anotación

- Leyenda: nombres claros, sin tapar datos.
- `annotate`: señala un punto concreto y explica por qué.
- `axhline`/`axvline`: referencias como la mediana o un umbral.
- No anotes coordenadas arbitrarias como si fueran datos.

---

## 6. Guardar la figura

```python
fig.savefig("panel.png", dpi=150, bbox_inches="tight")
fig.savefig("panel.svg", bbox_inches="tight")
```

- Guarda **antes** de `plt.show()`.
- PNG para pantalla; SVG para ampliar sin perder nitidez.
- Abre el archivo fuera del notebook: no basta con que exista.

---

## 7. Checklist de 5 puntos

- [ ] Responde a la pregunta.
- [ ] El tipo está justificado.
- [ ] Título, ejes, unidades y leyenda.
- [ ] Sin escalas engañosas.
- [ ] Conclusión con una limitación.

---

## 8. Trampas frecuentes

- Línea para categorías sin orden.
- Tarta con diez categorías.
- Histograma con dos bins.
- Eje Y truncado.
- Dispersión que afirma causalidad.
- Colores que no significan nada.

**Si el gráfico exagera o confunde, no es un buen gráfico.**

---

## 9. Cierre

Primero la pregunta. Después el gráfico. Al final, la decisión y la limitación.

**Ahora te toca: elige, construye, etiqueta e interpreta.**
