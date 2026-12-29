"""Prepara la caché local de `keras.datasets.fashion_mnist` sin red.

`keras.datasets.fashion_mnist.load_data()` descarga cuatro ficheros `.gz` la
primera vez y los guarda en `~/.keras/datasets/fashion-mnist/`. En el aula no
siempre hay red: este script copia esos cuatro ficheros desde los IDX vendados
en `data/FashionMNIST/raw/` (formato torchvision) a la caché de Keras, de modo
que la llamada estándar `load_data()` funciona sin descarga.

Uso (desde la raíz del módulo, con el entorno ud4 o cualquier Python):

    python 02-ejemplos/frameworks/preparar_cache_keras.py
"""

from pathlib import Path
import shutil
import sys

RAW = Path(__file__).resolve().parent / "data" / "FashionMNIST" / "raw"
DEST = Path.home() / ".keras" / "datasets" / "fashion-mnist"

FILES = [
    "train-labels-idx1-ubyte.gz",
    "train-images-idx3-ubyte.gz",
    "t10k-labels-idx1-ubyte.gz",
    "t10k-images-idx3-ubyte.gz",
]


def main() -> int:
    faltan = [f for f in FILES if not (RAW / f).exists()]
    if faltan:
        print(f"Faltan en {RAW}:", *faltan, sep="\n  ")
        return 1
    DEST.mkdir(parents=True, exist_ok=True)
    for f in FILES:
        shutil.copy2(RAW / f, DEST / f)
    print(f"Caché preparada en {DEST}:")
    for f in FILES:
        print(f"  {f}  ({(DEST / f).stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
