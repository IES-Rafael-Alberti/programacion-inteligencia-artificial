# Ejemplos de frameworks (UD4)

Colección de notebooks, datos y material de ampliación sobre **redes neuronales** y **optimizadores** en Keras, PyTorch y JAX.

## Estructura

```text
frameworks/
├── README.md
├── requirements.txt          # Referencia orientativa; la ruta de aula es el entorno Pixi `ud4`
├── data/
│   └── FashionMNIST/         # IDX de Fashion-MNIST en local (evita la descarga con torchvision)
├── notebooks/
│   ├── redes-neuronales/     # La misma red en tres frameworks
│   │   ├── keras/            # UD4_01, UD4_02, UD4_03 (primera ruta)
│   │   ├── pytorch/          # UD4_04, UD4_05
│   │   └── jax/              # UD4_05_Jax y apéndice JAX
│   └── optimizadores/       # Práctico de optimizadores por framework
└── actividades/             # Ampliación: Lightning con rúbrica propia
```

## Orden didáctico

**Keras primero** (el modelo por capas se parece a la teoría), PyTorch después
(forward, backward y bucle de entrenamiento explícitos) y JAX como apéndice. La
numeración de los notebooks refleja ese orden: UD4_01-03 (Keras), UD4_04-05
(PyTorch), apéndice JAX.

## Referencias cruzadas

La documentación teórica de frameworks vive en `01-teoria/02-frameworks-deep-learning/`; cada carpeta de notebooks enlaza la suya:

| Notebooks | Documentación relacionada |
|-----------|--------------------------|
| `redes-neuronales/keras/` | `frameworks-docs/introduccion/UD4_Intro_Keras.md` |
| `redes-neuronales/pytorch/` | `frameworks-docs/introduccion/UD4_Intro_PyTorch.md` y `UD4_Intro_PyTorch_DataLoader.md` |
| `redes-neuronales/jax/` | `frameworks-docs/introduccion/UD4_Intro_JAX.md` |
| `optimizadores/*/` | `frameworks-docs/optimizadores/OPTIMIZADORES_Teorico.md` + intro del framework |

## Ejecución local

La ruta local es el entorno Pixi `ud4`, con Keras (TensorFlow), PyTorch, scikit-learn y matplotlib:

```bash
pixi install --environment ud4
pixi run --environment ud4 jupyter lab
```

Sigue el orden didáctico: abre primero `notebooks/redes-neuronales/keras/`, después `pytorch/` y, como apéndice, `jax/`. Para Fashion-MNIST sin red, ejecuta antes `python preparar_cache_keras.py` (en esta misma carpeta); con red, la descarga es automática. En Windows, TensorFlow llega por PyPI: misma API, instalación distinta.

Las recetas de `requirements.txt` y `05-recursos/modelado-entornos/` quedan como referencia docente, no como flujo principal del alumnado.
