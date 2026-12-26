"""Entrada Streamlit do Híbrido Premium.

O aplicativo original tem uma interface interativa extensa em HTML/CSS/JavaScript.
Para preservar os recursos e a experiência mobile, o Streamlit serve os arquivos
estáticos e redireciona a raiz do app para a interface completa em /app/static/.
"""
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
INDEX_FILE = ROOT / "static" / "index.html"
APP_URL = "/app/static/index.html"

st.set_page_config(
    page_title="Híbrido Premium",
    page_icon="🏋️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Verificação simples para mostrar um erro compreensível caso o repositório
# tenha sido enviado sem a pasta static/.
if not INDEX_FILE.is_file():
    st.error("Não encontrei static/index.html. Confira se você enviou a pasta static/ ao GitHub.")
    st.stop()

# A página real abre no domínio HTTPS do Streamlit, fora de um iframe.
# Assim, localStorage, IndexedDB, manifest e service worker usam o mesmo
# endereço estável do app, inclusive depois de fechar e reabrir o navegador.
st.markdown(
    """
    <style>
      #MainMenu, header, footer {visibility: hidden; height: 0;}
      [data-testid="stAppViewContainer"] {background: #eef0f2;}
      [data-testid="stMain"] .block-container {
        max-width: 720px;
        padding-top: 1.2rem;
        padding-bottom: 2rem;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown("## Híbrido Premium")
st.caption("Abrindo o aplicativo…")
st.markdown(f"[Clique aqui caso o redirecionamento não aconteça automaticamente]({APP_URL})")

# O conteúdo HTML/JS deste repositório é código próprio e confiável.
st.html(
    f"""
    <script>
      (() => {{
        const destination = new URL({APP_URL!r}, window.location.origin).toString();
        if (window.location.pathname !== {APP_URL!r}) {{
          window.location.replace(destination);
        }}
      }})();
    </script>
    """,
    unsafe_allow_javascript=True,
)
