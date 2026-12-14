from pathlib import Path
import random
import time

import pygame

BASE_DIR = Path(__file__).resolve().parent
MUSICA_FUNDO = BASE_DIR / "sons" / "vai-dar-namoro.mp3"


def obter_musica_fundo() -> str | None:
    return str(MUSICA_FUNDO) if MUSICA_FUNDO.exists() else None


def sortear_som(grupo: str) -> str | None:
    if grupo not in SONS:
        return None
    caminho = BASE_DIR / "sons" / f"{random.choice(SONS[grupo])}.mp3"
    return str(caminho) if caminho.exists() else None


def tocar(grupo, esperar=False):
    caminho = sortear_som(grupo)
    if not caminho:
        if grupo in SONS:
            print(f"(som não encontrado para grupo: {grupo})")
        return
    if not pygame.mixer.get_init():
        pygame.mixer.init()
    pygame.mixer.stop()
    som = pygame.mixer.Sound(caminho)
    som.play()
    if esperar:
        time.sleep(som.get_length())

# cole aqui o dicionário SONS
SONS = {
    "inicio": [
        "que-isso-meu-filho-calma-vai-dar-namoro",
    ],
    "romântica": [
        "ele-g0sta",
        "ele-gosta-faro_xdjJDzn",
        "olha-ele-ae-faro",
        "rodrigo-faro---demais-made-with-Voicemod",
        "danca-gatinho-vai-dar-namoro-2022",
        "aoo-potencia-vai-dar-namoro-2022",
    ],
    "engraçada": [
        "esse-homem-e-um-cavalo-faro",
        "festa-junina-sinistra",
        "comedy-male-yelling-yee-ha-sound-effects-free-download-mp3cut",
        "iiirraa-vai-dar-namoro-2022",
        "ui-rodrigo-faro",
        "rodrigo-faro---cavalo-made-with-Voicemod",
        "rodrigo-faro---tome-made-with-Voicemod",
        "rodrigo-faro---tapa-made-with-Voicemod",
    ],
    "nerd": [
        "rodrigo-faro---ai-made-with-Voicemod",
        "stop-everything",
        "esqueca-tudo-rodrigo-faro",
        "rapaz-vai-dar-namoro-2022",
    ],
    "vergonhosa": [
        "papelao-faro",
        "que-cara-mais-sem-graca-rodrigo-faro",
        "hoje-nao-faro-kkkkkkkkkkkkkk",
        "nao-rodrigo-faro",
        "rodrigo-faro---não-made-with-Voicemod",
        "rodrigo-faro---ira-made-with-Voicemod",
        "rodrigo-faro---xiiiiii-made-with-Voicemod",
        "xiiiiiiiiii",
        "rapaz-vai-dar-namoro-2022",
        "fail-vai-dar-namoro-2022",
    ],
    "oi": [
        "rodrigo-faro-falando-gugu",
        "danca-gatinho-vai-dar-namoro-2022",
    ],
    "reacao_boa": [
        "aoo-potencia-vai-dar-namoro-2022",
        "danca-gatinho-vai-dar-namoro-2022",
        "ele-g0sta",
        "ele-gosta-faro_xdjJDzn",
        "rodrigo-faro---demais-made-with-Voicemod",
    ],
    "reacao_ruim": [
        "fail-vai-dar-namoro-2022",
        "hoje-nao-faro-kkkkkkkkkkkkkk",
        "que-cara-mais-sem-graca-rodrigo-faro",
        "papelao-faro",
        "xiiiiiiiiii",
    ],
    "confuso": [
        "pigmeu-voce-tem-algum-disturbio",
        "fail-vai-dar-namoro-2022",
    ],
    "sair": [
        "rodrigo-faro---cheeeega-made-with-Voicemod",
        "rodrigo-faro---pare-made-with-Voicemod",
    ],
}