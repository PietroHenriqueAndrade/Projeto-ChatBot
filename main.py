import streamlit as st
from openai import OpenAI
import os

# Título do app
st.title("Lux - Chat com IA")

# Use variável de ambiente para a chave da API
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    st.error("API Key não encontrada. Defina a variável de ambiente OPENAI_API_KEY.")
    st.stop()

modelo = OpenAI(api_key=api_key)

# Inicializa o histórico de mensagens na sessão
if "lista_mensagens" not in st.session_state:
    st.session_state["lista_mensagens"] = []

# Exibe o histórico de mensagens
for mensagem in st.session_state["lista_mensagens"]:
    st.chat_message(mensagem["role"]).write(mensagem["content"])

# Input do usuário
mensagem_usuario = st.chat_input("Escreva sua mensagem")
if mensagem_usuario:
    # Adiciona mensagem do usuário ao histórico
    st.session_state["lista_mensagens"].append({"role": "user", "content": mensagem_usuario})
    st.chat_message("user").write(mensagem_usuario)

    # Solicita resposta da IA
    resposta_modelo = modelo.chat.completions.create(
        messages=st.session_state["lista_mensagens"],
        model="gpt-3.5-turbo"
    )
    resposta_ia = resposta_modelo.choices[0].message.content

    # Adiciona resposta da IA ao histórico e exibe
    st.session_state["lista_mensagens"].append({"role": "assistant", "content": resposta_ia})
    st.chat_message("assistant").write(resposta_ia)