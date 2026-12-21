"""Regenera el CSV sintético del taller, sin datos reales."""
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

rng = random.Random(37)
inicio = datetime(2026, 1, 1)
destino = Path(__file__).with_name("tickets.csv")
with destino.open("w", newline="", encoding="utf-8") as archivo:
    escritor = csv.writer(archivo, lineterminator="\n")
    escritor.writerow(["ticket_id", "apertura", "categoria", "prioridad",
                       "canal", "escalado_2h", "valoracion_cierre", "resuelto_mas_24h"])
    for i in range(768):
        apertura = inicio + timedelta(hours=i)
        categoria = rng.choice(["acceso", "facturacion", "tecnico"])
        prioridad = rng.choice(["normal", "alta"])
        canal = rng.choice(["web", "telefono"])
        complejo = rng.random() < (0.50 if categoria == "tecnico" else 0.30)
        duracion = rng.randint(28, 72) if complejo else rng.randint(3, 24)
        escalado = rng.random() < (0.75 if complejo else 0.20)
        valoracion = rng.choice([1, 2, 3]) if complejo else rng.choice([3, 4, 5])
        escritor.writerow([i + 1, apertura.isoformat(timespec="minutes"),
                           categoria, prioridad, canal, int(escalado), valoracion,
                           int(duracion > 24)])
