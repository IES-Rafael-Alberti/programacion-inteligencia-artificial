# Ejemplos de frameworks (UD4)

Colección de notebooks, datos y material de ampliación sobre **redes neuronales** y **optimizadores** en Keras, PyTorch y JAX.

## Estructura

```text
frameworks/
├── README.md
├── requirements.txt          # Referencia orientativa; la ruta de aula es el entorno Pixi `ud4`
├── notebooks/
│   ├── redes-neuronales/     # La misma red en tres frameworks
│   │   ├── keras/            # UD4_01, UD4_02, UD4_03 (primera ruta)
│   │   ├── pytorch/          # UD4_04, UD4_05
│   │   └── jax/              # UD4_05_Jax y apéndice JAX
│   └── optimizadores/       # Práctico de optimizadores por framework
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

Sigue el orden didáctico: abre primero `notebooks/redes-neuronales/keras/`, después `pytorch/` y, como apéndice, `jax/`. Fashion-MNIST se descarga automáticamente al ejecutar los notebooks. Si el aula no tiene red, el profesorado puede preparar la caché local de Keras con `preparar_cache_keras.py` a partir de los ficheros comprimidos de Fashion-MNIST (no se distribuyen en el ZIP de ejemplos). En Windows, TensorFlow llega por PyPI: misma API, instalación distinta.

Las recetas de `requirements.txt` y `05-recursos/modelado-entornos/` quedan como referencia docente, no como flujo principal del alumnado.
