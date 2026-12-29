"""Versión orientada a objetos de una red neuronal con backpropagation.

Compañera de `backpropagationRNAscratch.py` (versión funcional): mismo
problema (clasificación de semillas de trigo, `wheat-seeds.csv`), misma
idea (forward -> pérdida -> backward -> actualización), para que ambas
implementaciones puedan compararse directamente.

Solo usa NumPy. Cada método corresponde a una fase del algoritmo, en el
mismo orden en que se estudian en la teoría:

    forward()   propagación hacia delante (activaciones capa a capa)
    loss()      cálculo de la función de pérdida (MSE)
    backward()  retropropagación del error (regla de la cadena)
    step()      actualización de pesos con el learning rate

Nota metodológica: el escalado min-max se ajusta SOLO con los datos de
entrenamiento y se aplica después a los de test; la versión funcional
normaliza todo el dataset antes de separar. Comparar ambas es parte del
análisis del laboratorio.
"""

from pathlib import Path

import numpy as np

SEED = 42


def load_wheat_seeds(path):
    """Devuelve (X, y_onehot, clases) a partir del CSV de semillas."""
    data = np.loadtxt(path, delimiter=",")
    X = data[:, :-1]
    labels = data[:, -1].astype(int)  # clases 1, 2, 3
    classes = sorted(set(labels.tolist()))
    y = np.zeros((len(labels), len(classes)))
    for i, label in enumerate(labels):
        y[i, classes.index(label)] = 1.0
    return X, y, classes


class NeuralNetwork:
    """MLP con una capa oculta, entrenado con backpropagation a mano."""

    def __init__(self, n_inputs, n_hidden, n_outputs, seed=SEED):
        rng = np.random.default_rng(seed)
        # Inicialización: pesos pequeños aleatorios, sesgos a cero.
        self.W1 = rng.normal(scale=np.sqrt(2.0 / n_inputs),
                             size=(n_inputs, n_hidden))
        self.b1 = np.zeros(n_hidden)
        self.W2 = rng.normal(scale=np.sqrt(2.0 / n_hidden),
                             size=(n_hidden, n_outputs))
        self.b2 = np.zeros(n_outputs)

    # ------------------------------------------------------------------
    # FORWARD PASS: de la entrada a la predicción
    # ------------------------------------------------------------------
    def forward(self, X):
        # Capa oculta: transformación lineal + activación no lineal (sigmoid).
        self.z1 = X @ self.W1 + self.b1
        self.a1 = 1.0 / (1.0 + np.exp(-self.z1))
        # Capa de salida: una neurona por clase, activación sigmoid.
        self.z2 = self.a1 @ self.W2 + self.b2
        self.a2 = 1.0 / (1.0 + np.exp(-self.z2))
        return self.a2

    # ------------------------------------------------------------------
    # PÉRDIDA: cuánto se equivoca la red (MSE por muestra)
    # ------------------------------------------------------------------
    def loss(self, y_true):
        self.diff = self.a2 - y_true  # se reutiliza en backward
        return float(np.mean(self.diff ** 2))

    # ------------------------------------------------------------------
    # BACKWARD PASS: repartir el error hacia atrás (regla de la cadena)
    # ------------------------------------------------------------------
    def backward(self, X, y_true):
        m = len(X)
        # Delta de salida: derivada de la pérdida respecto de z2.
        delta2 = (2.0 / m) * self.diff * self.a2 * (1.0 - self.a2)
        # Regla de la cadena: el error de la oculta depende del de la salida.
        delta1 = (delta2 @ self.W2.T) * self.a1 * (1.0 - self.a1)
        # Gradientes de pesos y sesgos de cada capa.
        self.dW2 = self.a1.T @ delta2
        self.db2 = delta2.sum(axis=0)
        self.dW1 = X.T @ delta1
        self.db1 = delta1.sum(axis=0)

    # ------------------------------------------------------------------
    # ACTUALIZACIÓN: dar un paso en dirección contraria al gradiente
    # ------------------------------------------------------------------
    def step(self, lr):
        self.W1 -= lr * self.dW1
        self.b1 -= lr * self.db1
        self.W2 -= lr * self.dW2
        self.b2 -= lr * self.db2

    def train(self, X, y, epochs=1000, lr=0.5, every=100):
        """Bucle de entrenamiento: forward, pérdida, backward, step."""
        for epoch in range(1, epochs + 1):
            self.forward(X)
            loss = self.loss(y)
            self.backward(X, y)
            self.step(lr)
            if epoch % every == 0:
                print(f"epoch {epoch:4d}  loss {loss:.4f}")

    def predict(self, X):
        """Clase predicha: la neurona de salida con mayor activación."""
        return np.argmax(self.forward(X), axis=1)


def main():
    path = Path(__file__).with_name("wheat-seeds.csv")
    X, y, classes = load_wheat_seeds(path)

    # Hold-out reproducible: 70 % entrenamiento, 30 % test.
    rng = np.random.default_rng(SEED)
    idx = rng.permutation(len(X))
    cut = int(0.7 * len(X))
    X_train, y_train = X[idx[:cut]], y[idx[:cut]]
    X_test, y_test = X[idx[cut:]], y[idx[cut:]]

    # Escalado min-max ajustado SOLO con entrenamiento (ver docstring).
    x_min, x_max = X_train.min(axis=0), X_train.max(axis=0)
    scale = lambda A: (A - x_min) / (x_max - x_min)
    X_train, X_test = scale(X_train), scale(X_test)

    net = NeuralNetwork(X.shape[1], 8, len(classes))
    net.train(X_train, y_train)

    hits = net.predict(X_test) == np.argmax(y_test, axis=1)
    print(f"\naccuracy en test: {hits.mean():.2%} ({hits.sum()}/{len(hits)})")


if __name__ == "__main__":
    main()
