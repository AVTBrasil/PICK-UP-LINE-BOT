import hashlib
import json
import pickle
import re
import unicodedata
from pathlib import Path

import numpy as np
import tensorflow as tf
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder

BASE_DIR = Path(__file__).resolve().parent
CANTADAS_PATH = BASE_DIR / "dados" / "cantadas.json"
INTENCOES_PATH = BASE_DIR / "dados" / "intencoes.json"
PICKLE_PATH = BASE_DIR / "data.pickle"

with open(CANTADAS_PATH, encoding="utf-8") as file:
    data = json.load(file)


def limpar(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9\s]", " ", sem_acento).strip()


def vetorizar_texto(texto: str, vectorizer: TfidfVectorizer) -> np.ndarray:
    return vectorizer.transform([limpar(texto)]).toarray().astype("float32")


def preparar():
    if not INTENCOES_PATH.exists():
        raise FileNotFoundError(f"Crie o arquivo {INTENCOES_PATH} antes de rodar.")

    hash_atual = hashlib.sha256(INTENCOES_PATH.read_bytes()).hexdigest()

    if PICKLE_PATH.exists():
        with open(PICKLE_PATH, "rb") as f:
            cache = pickle.load(f)
        if isinstance(cache, dict) and cache.get("hash") == hash_atual:
            return cache["vectorizer"], cache["encoder"], cache["X"], cache["y"], False

    with open(INTENCOES_PATH, encoding="utf-8") as f:
        intencoes_data = json.load(f)

    textos = [limpar(item["texto"]) for item in intencoes_data]
    intencoes = [item["intencao"] for item in intencoes_data]

    vectorizer = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)
    X = vectorizer.fit_transform(textos).toarray().astype("float32")

    encoder = LabelEncoder()
    y = tf.keras.utils.to_categorical(encoder.fit_transform(intencoes))

    with open(PICKLE_PATH, "wb") as f:
        pickle.dump(
            {"hash": hash_atual, "vectorizer": vectorizer, "encoder": encoder, "X": X, "y": y},
            f,
        )

    return vectorizer, encoder, X, y, True