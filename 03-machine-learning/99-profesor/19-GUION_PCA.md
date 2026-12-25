# Guion — PCA: reducir dimensiones sin perder de vista qué se pierde

> PIA · UD3 · 120 min orientativos, sin fecha. Sesión independiente de clustering. [LOCAL]
>
> Rutas desde la raíz de PIA.

## Punto de partida y objetivo

Wine ya se usa para selección de modelos; aquí se usa para **describir** 13 variables con menos dimensiones, no para predecir la clase. Al terminar, distinguir selección de variables de creación de componentes, leer una gráfica de varianza acumulada y justificar el escalado. Mínimo: explicar por qué mostrar dos componentes no significa conservarlo todo.

## Preparación y orden de apertura

| Orden | Ruta | Uso |
|---|---|---|
| 1 | `03-machine-learning/01-teoria/05l-pca-wine.md` | Explicación docente de entrada y lectura autónoma. |
| 2 | `03-machine-learning/02-ejemplos/18-pca-wine.ipynb` | Único cuaderno, con datos incluidos y notas Markdown junto al código. |

Seleccionar kernel `ud2`. Tener a mano una copia ejecutada con los gráficos por si falla un puesto. No se requiere haber ejecutado clustering, ni instalar nada, ni usar GPU.

**Checklist verbal (nombrar en voz alta):** componente principal/cargas, score/proyección, «PCA centra pero no escala», ortogonalidad y suma de varianza, *scree* + regla del menor *k*…; y preguntar «¿qué mide PC1?» mirando los loadings escalados (§7 bis). Las fórmulas están en el apéndice de la guía 05l por si alguien pregunta; no son necesarias para seguir la sesión.

## En el aula

| Minutos | Tipo | Acción y comprobación |
|---|---|---|
| 0–15 | **EXPLICACIÓN** | Guía, §§1–3: Wine tiene variables en escalas distintas; dos nuevas coordenadas permiten visualizar, pero son combinaciones, no dos columnas originales. Preguntar qué pasaría si una magnitud dominara por sus unidades. |
| 15–30 | **LECTURA AUTÓNOMA** | Guía, §§4–6: cómo leer las gráficas, qué significa el umbral y por qué varianza explicada no es capacidad para predecir. El resto queda como lectura de consulta. |
| 30–45 | **PRÁCTICA GUIADA** | Cargar Wine y comprobar las 13 variables. Seguir el tramo de escalado y PCA; las clases se usan solo para colorear, no para ajustar. |
| 45–85 | **TRABAJO AUTÓNOMO** | Ejecutar las vistas con y sin escalado y leer PC1, PC2 y la curva acumulada. En parejas, alternar teclado e interpretación; anotar las cifras y una diferencia entre las dos vistas. |
| 85–105 | **TRABAJO AUTÓNOMO** | Cuaderno, §8: cambiar `UMBRAL_VARIANZA` de 0,95 a 0,90 y registrar cuántos componentes hacen falta (10 → 8). Explicar qué responde ese número y qué no. |
| 105–115 | **PUESTA EN COMÚN** | Dos parejas comparan conclusiones: «¿por qué elegir dos para dibujar y más para conservar información?». |
| 115–120 | **CIERRE** | Guardar cuaderno y una conclusión breve. Registrar el tramo realmente ejecutado; no hay entrega nueva ni cuestionario de PCA en este plan. |

**Si falta tiempo:** conservar dos componentes, la curva acumulada y la comparación de escala; aplazar cualquier uso predictivo. **Si falla el entorno:** interpretar los gráficos del profesor sin dar por ejecutado el cuaderno. Si se usa PCA en predicción más adelante, el escalado y PCA tendrán que ajustarse dentro del pipeline de entrenamiento, no sobre un análisis descriptivo de todos los datos.
