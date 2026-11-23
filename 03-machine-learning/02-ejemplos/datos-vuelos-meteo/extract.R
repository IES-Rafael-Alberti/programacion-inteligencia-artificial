#!/usr/bin/env Rscript

# Cargar datos desde .rda (usa el entorno de nycflights13)
flights_file <- "flights.rda"
weather_file <- "weather.rda"

load(flights_file)
load(weather_file)

# Filtrar enero 2013, aeropuertos JFK y LGA
flights_sub <- subset(flights, month == 1 & year == 2013 & origin %in% c("JFK", "LGA"))
weather_sub <- subset(weather, month == 1 & year == 2013 & origin %in% c("JFK", "LGA"))

# Seleccionar columnas relevantes
cols_flights <- c("year", "month", "day", "hour", "minute",
                  "origin", "dest", "carrier", "dep_time", "arr_time",
                  "dep_delay", "arr_delay", "air_time", "distance",
                  "time_hour")
cols_weather <- c("origin", "year", "month", "day", "hour",
                  "temp", "dewp", "humid", "wind_dir", "wind_speed",
                  "wind_gust", "precip", "pressure", "visib",
                  "time_hour")

flights_sub <- flights_sub[, cols_flights]
weather_sub <- weather_sub[, cols_weather]

# Escribir CSVs
flights_sub$time_hour <- format(flights_sub$time_hour, "%Y-%m-%dT%H:%M:%SZ", tz="UTC")
weather_sub$time_hour <- format(weather_sub$time_hour, "%Y-%m-%dT%H:%M:%SZ", tz="UTC")
write.csv(flights_sub, "vuelos_nyc_enero2013.csv", row.names = FALSE)
write.csv(weather_sub, "meteo_nyc_enero2013.csv", row.names = FALSE)

cat("Extracción completada.\n")
cat("Vuelos:", nrow(flights_sub), "filas\n")
cat("Meteorología:", nrow(weather_sub), "filas\n")