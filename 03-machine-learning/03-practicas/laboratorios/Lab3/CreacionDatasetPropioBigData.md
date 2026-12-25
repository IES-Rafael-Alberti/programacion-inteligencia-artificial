# 🧪 Actividad opcional: Construcción de tu propio dataset con fuentes abiertas

**Objetivo:** Construir un dataset original utilizando fuentes de datos reales y abiertas (API, portales open data, CSV públicos…), centrado en un ámbito diferente al de las películas.

> **Para qué sirve esta actividad:** es una actividad **opcional de recuperación o mejora**, no un laboratorio más del recorrido ordinario (la creación de datasets ya se practicó con Lab1 y el cuaderno de vuelos y meteorología). Quien la entregue **completa, con la ampliación de selección de variables o PCA**, acredita los criterios de evaluación de RA2 que le falten, con la evidencia correspondiente en la rúbrica de datasets y en la propia ampliación; **no añade puntos extra sobre otras tareas**. Si se usa para recuperar, se hace **individualmente**.

---

## 🔎 Temáticas sugeridas

Puedes elegir **cualquier fuente de datos** que permita automatizar la recogida de información y que no sea el dominio cinematográfico. Algunas ideas:

| Tema               | Fuente sugerida                                                                | Observaciones                          |
| ------------------ | ------------------------------------------------------------------------------ | -------------------------------------- |
| Clima              | Open-Meteo API, WeatherAPI, MeteoStat                                          | Gratis, sin login (algunas)            |
| Calidad del aire   | OpenAQ, BreezoMeter (limitado)                                                 | Algunos países más cubiertos que otros |
| Energía eléctrica  | REE (Red Eléctrica Española), ESIOS API                                        | REE requiere token gratuito            |
| Transporte público | Datos abiertos municipales (EMT, TMB, etc.)                                    | En formato GTFS o JSON                 |
| Consumo energético | ENTSO-E, portales energéticos autonómicos                                      | Tiempos, demanda, generación           |
| Salud / COVID      | [https://ourworldindata.org/covid-data](https://ourworldindata.org/covid-data) | CSV descargable                        |

---

## 📦 Instrucciones generales

1. **Elegir la fuente de datos** y consultar si se accede vía API, CSV o web scraping
2. **Documentar** qué datos ofrece, de qué país/ciudad, y en qué formato
3. **Obtener los datos** automáticamente con código en Python:

   * Si es API: usar `requests`, `httpx`, etc.
   * Si es archivo abierto: automatizar descarga/lectura
4. **Procesar los datos**: dejar limpio, ordenado y preparado en CSV/Parquet
5. (Opcional) **Servir el dataset** con FastAPI como hicimos en la actividad principal
6. **Documentar** el proceso: qué se ha usado, qué dificultades surgieron, posibles mejoras

---

## 🧩 Ampliación opcional: entender tus variables (selección o PCA)

Con el dataset construido, analiza **qué variables importan**. La referencia es el trabajo hecho con Wine: las lecturas `05j` (selección de modelos) y `05l` (PCA) y el cuaderno `18`.

- **Si tu dataset tiene una variable objetivo:** aplica **selección de variables** antes de modelar y compara el modelo con todas las variables frente al modelo con la selección. La ampliación «Selección frente a PCA» del proyecto de películas es la referencia de ese contraste.
- **Si no la tiene (o además):** haz un **PCA descriptivo**: escala primero, decide cuántas componentes resumen los datos (varianza acumulada, p. ej. 95 %) e interpreta las dos primeras componentes con sus **cargas**: qué variables pesan, con qué signo y qué significa esa combinación con tus palabras.

En la plantilla de entrega, la ampliación se documenta en su apartado: qué variables sobreviven a la selección o cuántas componentes explican los datos, y una interpretación del resultado.

---

## 📁 Estructura mínima del proyecto

```
mi_dataset_custom/
├── data/                    # Dataset final
├── src/
│   └── mi_dataset_custom/
│       ├── fetch.py         # Código para obtener los datos
│       ├── clean.py         # Código para limpieza y transformación
│       └── build.py         # Script principal
├── requirements.txt         # Dependencias declaradas (o el manifiesto de tu gestor)
└── README.md
```

---

## ▶️ Entorno reproducible

Declara el entorno como prefieras: venv (o conda/uv) con un `requirements.txt` o el manifiesto equivalente, o Pixi si ya lo usas. Lo importante es que otra persona pueda instalar y ejecutar. Por ejemplo, con venv:

```bash
python -m venv .venv && source .venv/bin/activate
# instala las dependencias declaradas (pandas, requests, python-dotenv…)
PYTHONPATH=src python -m mi_dataset_custom.build
```

Versiona el manifiesto de dependencias (y el lock si tu gestor lo genera); conserva las claves en `.env` y entrega un `.env.example` sin secretos.

## 🧠 Evaluación

* ✔️ Claridad y originalidad en la elección de datos
* ✔️ Correcta obtención y almacenamiento de los datos
* ✔️ Código ordenado y documentado
* ✔️ Explicación razonada del proceso seguido
* ✔️ Calidad del dataset final generado

---
