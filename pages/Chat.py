import streamlit as st
import pandas as pd

from agente import responder

st.set_page_config(
    page_title="Data Pilot - Assistente",
    page_icon="💬",
    layout="wide"
)

st.title("Assistente de vendas")
st.caption("Consultas em linguagem natural sobre a base completa.")

df = pd.read_csv(
    "sales_clean.csv",
    sep=";",
    decimal=","
)

# Histórico
if "historico" not in st.session_state:
    st.session_state.historico = []

if st.sidebar.button("Limpar conversa"):
    st.session_state.historico = []

pergunta_sugerida = None

# Sugestões de perguntas
if not st.session_state.historico:

    st.subheader("O que deseja analisar?")

    c1, c2, c3 = st.columns(3)

    if c1.button("Receita total"):
        pergunta_sugerida = "Qual foi nossa receita total?"

    if c2.button("Receita de novembro"):
        pergunta_sugerida = "Qual foi a receita de novembro de 2025?"

    if c3.button("Taxa de cancelamento"):
        pergunta_sugerida = "Qual foi a taxa de cancelamento?"

# Exibir histórico
for mensagem in st.session_state.historico:

    with st.chat_message(mensagem["role"]):
        st.markdown(mensagem["content"])

# Receber pergunta
pergunta_digitada = st.chat_input("Pergunte sobre suas vendas")

pergunta = pergunta_digitada or pergunta_sugerida

if pergunta:

    st.session_state.historico.append({
        "role": "user",
        "content": pergunta
    })

    with st.chat_message("user"):
        st.markdown(pergunta)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Consultando ferramentas..."):
                resposta = responder(pergunta, df)

            if not resposta:
                resposta = "O modelo não retornou uma resposta."

        except Exception as erro:
            print(type(erro).__name__)
            resposta = "Não foi possível consultar o modelo."

        st.markdown(resposta)

    st.session_state.historico.append({
        "role": "assistant",
        "content": resposta
    })

    st.rerun()