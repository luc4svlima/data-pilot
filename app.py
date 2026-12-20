import streamlit as st
import pandas as pd
import plotly.express as px

from metricas import *

st.set_page_config(
    page_title="Data Pilot",
    page_icon="📊",
    layout="wide"
)

df = pd.read_csv(
    "sales_clean.csv",
    sep=";",
    decimal=",",
    parse_dates=["data"]
)

def moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


st.title("Data Pilot")
st.caption("Inteligência de vendas e desempenho comercial")

# Filtros
st.sidebar.header("Filtros")

categorias = st.sidebar.multiselect(
    "Categorias",
    options=sorted(df["categoria"].unique()),
    default=sorted(df["categoria"].unique())
)

df = df[df["categoria"].isin(categorias)]

if df.empty:
    st.warning("Selecione pelo menos uma categoria.")
    st.stop()

# Indicadores monetários
c1, c2 = st.columns(2)

c1.metric("Receita total", moeda(receita_total(df)), border=True)
c2.metric("Ticket médio", moeda(ticket_medio(df)), border=True)

# Indicadores operacionais
c3, c4, c5 = st.columns(3)

c3.metric("Pedidos concluídos", total_pedidos(df), border=True)
c4.metric("Clientes únicos", clientes_unicos(df), border=True)
c5.metric(
    "Cancelamento",
    f"{taxa_cancelamento(df):.2f}%".replace(".", ","),
    border=True
)

st.divider()

# Preparação dos gráficos
vendas = df[df["status"] == "concluido"].copy()
vendas["mes"] = vendas["data"].dt.to_period("M").astype(str)

mensal = vendas.groupby("mes", as_index=False)["receita"].sum()

por_categoria = (
    vendas.groupby("categoria", as_index=False)["receita"]
    .sum()
    .sort_values("receita")
)

# Gráfico mensal
fig = px.bar(
    mensal,
    x="mes",
    y="receita",
    title="Evolução mensal da receita",
    labels={"mes": "Período", "receita": "Receita (R$)"}
)

fig.update_traces(marker_color="#38BDF8")

st.plotly_chart(fig)

# Gráfico por categoria
fig_categoria = px.bar(
    por_categoria,
    x="receita",
    y="categoria",
    orientation="h",
    title="Receita por categoria",
    labels={"receita": "Receita (R$)", "categoria": ""}
)

fig_categoria.update_traces(marker_color="#22D3EE")

st.plotly_chart(fig_categoria)

from streamlit_extras.metric_cards import style_metric_cards
from streamlit_extras.dataframe_explorer import dataframe_explorer

# Personalização dos cards
style_metric_cards(
    background_color="#1E293B",
    border_color="#334155",
    border_left_color="#38BDF8",
    border_radius_px=12,
    box_shadow=False
)

st.divider()

# Explorador interativo
with st.expander("Explorar dados de vendas"):

    df_explorado = dataframe_explorer(df, case=False)

    st.dataframe(df_explorado, hide_index=True)

    st.download_button(
        label="Exportar dados filtrados",
        data=df_explorado.to_csv(
            index=False,
            sep=";",
            decimal=","
        ).encode("utf-8-sig"),
        file_name="vendas_filtradas.csv",
        mime="text/csv"
    )