import os
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"

import random
import numpy as np

from dados import data, preparar, vetorizar_texto
from modelo import obter_modelo
from sons import tocar

vectorizer, encoder, X, y, retreinar = preparar()
model = obter_modelo(X, y, retreinar=retreinar)

CATEGORIAS = {"romântica", "engraçada", "nerd", "vergonhosa"}


def prever_intencao(texto: str):
    X_in = vetorizar_texto(texto, vectorizer)
    probs = model.predict(X_in, verbose=0)[0]
    idx = int(np.argmax(probs))
    return encoder.classes_[idx], float(probs[idx])


def sortear_sem_repetir(categoria: str, usadas: set[str]) -> str:
    todas = [c["texto"] for c in data if c["categoria"] == categoria]
    opcoes = [t for t in todas if t not in usadas]

    if not opcoes:
        usadas.difference_update(todas)
        opcoes = todas

    escolhida = random.choice(opcoes)
    usadas.add(escolhida)
    return escolhida


def gerar_resposta(texto: str, usadas: set[str], ultima_categoria: str | None):
    intencao, confianca = prever_intencao(texto)

    if confianca < 0.45:
        return "Não entendi. Quer romântica, engraçada, nerd ou vergonhosa?", "confuso", ultima_categoria, False

    if intencao == "sair":
        return "Tá bom, parei!", "sair", ultima_categoria, True

    if intencao == "oi":
        return "Oi! Quer romântica, engraçada, nerd ou vergonhosa?", "oi", ultima_categoria, False

    if intencao == "reacao_boa":
        return "Ele goooosta!", "reacao_boa", ultima_categoria, False

    if intencao == "reacao_ruim":
        return "Hoje não, Faro...", "reacao_ruim", ultima_categoria, False

    if intencao == "outra":
        if ultima_categoria is None:
            return "Qual estilo você quer primeiro? Romântica, engraçada, nerd ou vergonhosa?", "confuso", None, False
        tag = ultima_categoria
    elif intencao in CATEGORIAS:
        tag = intencao
        ultima_categoria = tag
    else:
        return "Não entendi. Quer romântica, engraçada, nerd ou vergonhosa?", "confuso", ultima_categoria, False

    return sortear_sem_repetir(tag, usadas), tag, ultima_categoria, False


def chat():
    print("Comece a falar com o Bot das cantadas")
    tocar("inicio")
    usadas = set()
    ultima_categoria = None

    while True:
        try:
            inp = input("Você: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Tá bom, parei!")
            break
        if not inp:
            continue

        resposta, som, ultima_categoria, sair = gerar_resposta(inp, usadas, ultima_categoria)
        print("Bot:", resposta)
        tocar(som, esperar=sair)
        if sair:
            break


if __name__ == "__main__":
    chat()