# Scripts — Generación de imágenes y backpropagation

## Scripts en esta carpeta

| Script | Descripción |
|--------|-------------|
| `generate_images_cap01.py` … `generate_images_cap08.py` | Generan las imágenes de los **bloques 01 a 08** de la Parte I (el prefijo `cap` es histórico; corresponden uno a uno con los bloques) |
| `backpropagation.py` | Implementación de backpropagation from scratch |
| `gradient_descent_animation.py` | Animación matplotlib del descenso de gradiente |

## Regenerar las imágenes

Los scripts guardan cada imagen en `images/` **relativa al directorio desde el
que se ejecutan**. Ejecútalos desde
`01-teoria/01-fundamentos-redes-neuronales/Parte-I-Fundamentos/` para que las
imágenes caigan junto a los bloques que las referencian:

```bash
cd 01-teoria/01-fundamentos-redes-neuronales/Parte-I-Fundamentos
for cap in $(seq -w 1 8); do
    python ../../../02-ejemplos/fundamentos-scripts/generate_images_cap${cap}.py
done
```

> Los bloques referencian las imágenes con rutas relativas `images/NN_*.png`.

## Documentación relacionada

- 📄 **Bloque 08 — Backpropagation** → [`../../01-teoria/01-fundamentos-redes-neuronales/Parte-I-Fundamentos/UD4_Bloque_08_Backpropagation.md`](../../01-teoria/01-fundamentos-redes-neuronales/Parte-I-Fundamentos/UD4_Bloque_08_Backpropagation.md)
- 📄 **Índice de la Parte I** → [`../../01-teoria/01-fundamentos-redes-neuronales/Parte-I-Fundamentos/UD4_Indice_Parte_I.md`](../../01-teoria/01-fundamentos-redes-neuronales/Parte-I-Fundamentos/UD4_Indice_Parte_I.md)
