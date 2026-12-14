from pathlib import Path

import numpy as np
import tensorflow as tf

MODELO_PATH = Path(__file__).resolve().parent / "model.keras"


def obter_modelo(X, y, retreinar=False):
    if MODELO_PATH.exists() and not retreinar:
        return tf.keras.models.load_model(MODELO_PATH)

    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(X.shape[1],)),
        tf.keras.layers.Dense(64, activation="relu"),
        tf.keras.layers.Dropout(0.2),
        tf.keras.layers.Dense(32, activation="relu"),
        tf.keras.layers.Dropout(0.2),
        tf.keras.layers.Dense(y.shape[1], activation="softmax"),
    ])
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.005),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )

    idx = np.random.permutation(len(X))
    parada = tf.keras.callbacks.EarlyStopping(
        monitor="loss", patience=10, restore_best_weights=True
    )
    model.fit(
        X[idx],
        y[idx],
        epochs=150,
        batch_size=8,
        callbacks=[parada],
        verbose=0,
    )
    model.save(MODELO_PATH)
    return model