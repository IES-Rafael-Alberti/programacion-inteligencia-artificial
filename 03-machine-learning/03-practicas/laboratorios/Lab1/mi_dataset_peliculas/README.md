# Proyecto: Dataset de películas con TMDB + OMDb

Este proyecto forma parte del Lab1 de UD3. No necesita un entorno preparado por el
profesor: crea el tuyo con `venv`, conda o el gestor que prefieras.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install pandas requests python-dotenv
```

Las claves `TMDB_API_KEY` y `OMDB_API_KEY` deben estar en un archivo `.env` local,
copiado de `.env.example`. Ese archivo nunca se comparte ni se sube a la entrega.

La guía completa de la actividad está en [`CreacionDataset.md`](../CreacionDataset.md)
y la plantilla de entrega en [`Entrega_Proyecto_Dataset_Peliculas.md`](../Entrega_Proyecto_Dataset_Peliculas.md).

Para generar el CSV, ejecuta el paquete como **módulo** desde esta carpeta:

```bash
PYTHONPATH=src python -m mi_dataset_peliculas.build_dataset --pages 2
```

En Windows PowerShell: `$env:PYTHONPATH="src"; python -m mi_dataset_peliculas.build_dataset --pages 2`.

`build_dataset.py` genera el CSV exploratorio del laboratorio mediante emparejamiento
por título, cuya ambigüedad forma parte del análisis. No es el flujo del capstone,
que aplica un contrato estricto y empareja TMDB con OMDb exclusivamente mediante `imdb_id`.
