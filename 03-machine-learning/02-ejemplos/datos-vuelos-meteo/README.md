# Datos de aula: vuelos y meteorología

Los dos CSV de entrada cubren JFK y LGA, en enero de 2013: 17 111 vuelos programados y 1 484 observaciones meteorológicas. La fase de aula usa solo esos dos ficheros; **no requiere Internet, R ni credenciales**. El cuaderno `08-construir-dataset-vuelos-meteo.ipynb` escribe el resultado integrado y su manifiesto en `salidas-vuelos-meteo/`, sin sobrescribir los originales.

- `vuelos_nyc_enero2013.csv`: una fila por vuelo programado. Origen: [Bureau of Transportation Statistics, documentado en nycflights13](https://nycflights13.tidyverse.org/reference/flights.html).
- `meteo_nyc_enero2013.csv`: una fila por aeropuerto y hora de registro. Origen: [estaciones ASOS / Iowa Environmental Mesonet, documentado en nycflights13](https://nycflights13.tidyverse.org/reference/weather.html).
- Los extractos proceden de [nycflights13, revisión df98ef2 (CC0)](https://github.com/tidyverse/nycflights13/tree/df98ef215aa8216fe0838a0b8ac5bada646d814c). La hora común se exporta en UTC; el filtro de enero usa el calendario local de origen. Los retrasos están en minutos, la temperatura en Fahrenheit y el viento en mph. Un retraso negativo significa adelanto. Un valor ausente no equivale a cero.

## Regenerar los extractos (solo para preparar el material)

Desde el directorio que contiene `extract.R`, descargar los dos originales y ejecutar:

```bash
base=https://raw.githubusercontent.com/tidyverse/nycflights13/df98ef215aa8216fe0838a0b8ac5bada646d814c/data
curl -fLO "$base/flights.rda"
curl -fLO "$base/weather.rda"
Rscript --vanilla extract.R
```

El script filtra las dos fuentes y conserva su separación. No reutilizar los ficheros resultantes como si fueran más representativos que el periodo y los aeropuertos seleccionados.
