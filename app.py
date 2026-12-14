import streamlit as st

from main import gerar_resposta
from sons import obter_musica_fundo, sortear_som

st.set_page_config(page_title="Bot das Cantadas", page_icon="💘", layout="centered")

st.markdown(
    """
    <style>
    .hero-card {
        background: linear-gradient(135deg, #2b1055 0%, #752092 55%, #b8297a 100%);
        padding: 1.4rem 1.6rem;
        border-radius: 16px;
        border: 1px solid rgba(255, 215, 0, 0.35);
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.25);
        margin-bottom: 1rem;
        text-align: center;
    }
    .hero-badge {
        display: inline-block;
        background: rgba(255, 215, 0, 0.18);
        color: #ffd700;
        font-size: 0.78rem;
        font-weight: 700;
        padding: 0.2rem 0.75rem;
        border-radius: 999px;
        border: 1px solid rgba(255, 215, 0, 0.45);
        letter-spacing: 0.04em;
        margin-bottom: 0.45rem;
    }
    .hero-title {
        color: #ffffff;
        font-size: 2rem;
        font-weight: 800;
        margin: 0.1rem 0;
    }
    .hero-sub {
        color: rgba(255, 255, 255, 0.86);
        font-size: 0.95rem;
        margin: 0;
    }
    div.stButton > button {
        border-radius: 999px;
        font-weight: 600;
        border: 1px solid rgba(184, 41, 122, 0.45);
        transition: transform 0.12s ease, border-color 0.12s ease;
    }
    div.stButton > button:hover {
        transform: translateY(-1px);
        border-color: #ffd700;
    }
    </style>
    <div class="hero-card">
        <div class="hero-badge">EDIÇÃO VAI DAR NAMORO</div>
        <div class="hero-title">💘 Bot das Cantadas</div>
        <p class="hero-sub">Escolha o estilo ou peça do seu jeito no chat — com efeitos do Rodrigo Faro</p>
    </div>
    """,
    unsafe_allow_html=True,
)


def iniciar_estado():
    if "mensagens" not in st.session_state:
        st.session_state.mensagens = [
            {
                "role": "assistant",
                "content": "Oi! Quer uma cantada romântica, engraçada, nerd ou vergonhosa?",
                "audio": sortear_som("inicio"),
                "eh_cantada": False,
            }
        ]
        st.session_state.ultima_categoria = None
        st.session_state.usadas = set()
        st.session_state.tocar_idx = 0


def enviar_mensagem(texto: str):
    st.session_state.mensagens.append({"role": "user", "content": texto})
    resposta, som, ultima_cat, _ = gerar_resposta(
        texto, st.session_state.usadas, st.session_state.ultima_categoria
    )
    eh_cantada = som in {"romântica", "engraçada", "nerd", "vergonhosa"} and ultima_cat == som
    st.session_state.ultima_categoria = ultima_cat
    st.session_state.mensagens.append(
        {
            "role": "assistant",
            "content": resposta,
            "audio": sortear_som(som),
            "eh_cantada": eh_cantada,
        }
    )
    st.session_state.tocar_idx = len(st.session_state.mensagens) - 1


iniciar_estado()

with st.sidebar:
    st.subheader("🎛️ Controles")
    st.metric("Cantadas usadas", len(st.session_state.usadas))

    efeitos_ativos = st.toggle("Efeitos sonoros automáticos", value=True)

    musica_fundo = obter_musica_fundo()
    if musica_fundo:
        if st.toggle("Música de fundo (Vai Dar Namoro)", value=True):
            st.audio(musica_fundo, format="audio/mp3", loop=True, autoplay=True)
    else:
        st.caption("Para música de fundo contínua, salve em `sons/vai-dar-namoro.mp3`.")

    if st.button("🗑️ Limpar conversa", use_container_width=True):
        st.session_state.clear()
        iniciar_estado()
        st.rerun()

# Atalhos rápidos de estilo
col1, col2, col3, col4, col5 = st.columns(5)
col1.button("💘 Romântica", use_container_width=True, on_click=enviar_mensagem, args=("manda uma romântica",))
col2.button("😂 Engraçada", use_container_width=True, on_click=enviar_mensagem, args=("manda uma engraçada",))
col3.button("🤓 Nerd", use_container_width=True, on_click=enviar_mensagem, args=("manda uma nerd",))
col4.button("😳 Vergonhosa", use_container_width=True, on_click=enviar_mensagem, args=("manda uma vergonhosa",))
col5.button("🔁 Outra", use_container_width=True, on_click=enviar_mensagem, args=("outra",))

if prompt := st.chat_input("Peça uma cantada ou reaja (ex: manda uma de TI, kkk boa)..."):
    enviar_mensagem(prompt)

tocar_idx = st.session_state.pop("tocar_idx", None)

for i, msg in enumerate(st.session_state.mensagens):
    avatar = "💘" if msg["role"] == "assistant" else "🧑"
    with st.chat_message(msg["role"], avatar=avatar):
        st.write(msg["content"])
        if msg.get("audio"):
            st.audio(
                msg["audio"],
                format="audio/mp3",
                autoplay=(efeitos_ativos and i == tocar_idx),
            )

# Botões de reação rápida após uma cantada
if st.session_state.mensagens and st.session_state.mensagens[-1].get("eh_cantada"):
    r1, r2, _ = st.columns([1, 1, 2])
    r1.button("🔥 Boa!", use_container_width=True, on_click=enviar_mensagem, args=("kkk muito boa",))
    r2.button("💀 Hoje não", use_container_width=True, on_click=enviar_mensagem, args=("essa foi horrível",))
