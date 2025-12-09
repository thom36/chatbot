import os
import webbrowser

import streamlit as st
from dotenv import load_dotenv
from pyngrok import ngrok

from rag_core.builder import build_rag_pipeline
from rag_core.rag_pipeline import RagPipeline

# Charger le .env
load_dotenv()
NGROK_AUTH_TOKEN = os.getenv("NGROK_AUTH_TOKEN")

# Définir le token Ngrok
if NGROK_AUTH_TOKEN:
    ngrok.set_auth_token(NGROK_AUTH_TOKEN)

#@st.cache_resource
def load_pipeline():
    return build_rag_pipeline()

pipeline = load_pipeline()

st.title("Chatbot")
st.caption("Based on sustainable finance")

st.markdown("## Ask a question")
query = st.text_area("Question :", height=120)

if st.button("Get response"):
    if not query.strip():
        st.error("Please, ask a question")
    else:
        with st.spinner("Answer Generation ..."):
            try:
                answer = pipeline.ask(query.strip(), 3, 50, 0.2)
            except Exception as e:
                st.error(f"Error during answer generation : {e}")
            else:
                st.markdown("### Answer")
                st.write(answer)

# ---------------- Ngrok Integration ----------------
# Crée le tunnel une seule fois et ouvre l'URL publique dans le navigateur.
# Ne pas afficher l'URL dans l'interface Streamlit.
if NGROK_AUTH_TOKEN:
    if "ngrok_url" not in st.session_state:
        public_url = ngrok.connect(addr=8501)
        st.session_state["ngrok_url"] = str(public_url)
        # Détecter si nous sommes dans un conteneur Docker / environnement headless.
        in_docker = False
        try:
            if os.path.exists("/.dockerenv"):
                in_docker = True
            else:
                # /proc/1/cgroup peut contenir 'docker' ou 'kubepods' dans des environnements containerisés
                if os.path.exists("/proc/1/cgroup"):
                    with open("/proc/1/cgroup", "r") as f:
                        content = f.read()
                    if "docker" in content or "kubepods" in content:
                        in_docker = True
        except Exception:
            in_docker = False

        # Ouvrir le navigateur uniquement si on n'est pas dans un conteneur
        if not in_docker:
            try:
                webbrowser.open(st.session_state["ngrok_url"])
            except Exception:
                # Si l'ouverture automatique échoue, on n'affiche rien dans l'UI.
                pass
