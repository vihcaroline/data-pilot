import streamlit as st
import pandas as pd
import plotly.express as px
from ai_chat import responder_pergunta

from metrics import (
    calcular_receita,
    calcular_total_pedidos,
    calcular_ticket_medio,
    calcular_total_clientes,
    calcular_taxa_cancelamento,
    calcular_receita_mensal,
    calcular_receita_categoria,
    calcular_faturamento,
    gerar_resumo_indicadores
)

st.set_page_config(
    page_title="Data Pilot",
    page_icon="📊",
    layout="wide"
)

df = pd.read_csv(
    "data_processed/sales_clean.csv",
    sep=";",
    decimal=","
)

st.title("📊 Data Pilot — Dashboard de Vendas")

st.markdown("Análise de desempenho comercial — 2025")

st.sidebar.header("Filtros")

categorias = ["Todas"] + sorted(df["categoria"].unique())

categoria_selecionada = st.sidebar.selectbox(
    "Selecione uma categoria:",
    categorias
)

if categoria_selecionada == "Todas":

    df_filtrado = df.copy()

else:

    df_filtrado = df[
        df["categoria"] == categoria_selecionada
    ].copy()


receita = calcular_receita(df_filtrado)

pedidos = calcular_total_pedidos(df_filtrado)

ticket = calcular_ticket_medio(df_filtrado)

clientes = calcular_total_clientes(df_filtrado)

cancelamento = calcular_taxa_cancelamento(df_filtrado)

st.subheader("Indicadores de desempenho")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Receita total",
    f"R$ {receita:,.2f}"
)

col2.metric(
    "Pedidos",
    pedidos
)

col3.metric(
    "Ticket médio",
    f"R$ {ticket:,.2f}"
)

col4.metric(
    "Clientes",
    clientes
)

col5.metric(
    "Cancelamento",
    f"{cancelamento:.2f}%"
)

st.divider()

st.subheader("Evolução da receita mensal")

receita_mensal = (
    calcular_receita_mensal(df_filtrado)
    .reset_index()
)

fig_mensal = px.line(
    receita_mensal,
    x="mes",
    y="receita",
    markers=True,
    title="Receita mensal de vendas"
)

fig_mensal.update_layout(
    xaxis_title="Mês",
    yaxis_title="Receita (R$)"
)

st.plotly_chart(fig_mensal, use_container_width=True)

st.subheader("Receita por categoria")

receita_categoria = (
    calcular_receita_categoria(df_filtrado)
    .reset_index()
)

fig_categoria = px.bar(
    receita_categoria,
    x="categoria",
    y="receita",
    title="Faturamento por categoria",
    text_auto=".2s"
)

fig_categoria.update_layout(
    xaxis_title="Categoria",
    yaxis_title="Receita (R$)"
)

st.plotly_chart(fig_categoria, use_container_width=True)

st.divider()

st.subheader("Base de dados")

st.dataframe(
    df_filtrado,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Projeto Data Pilot | Python + Pandas + Streamlit + Plotly"
)

# Assistente de IA
st.divider()

st.subheader("🤖 Converse com o Data Pilot")

st.write(
    "Faça perguntas sobre os dados de vendas "
    "e receba respostas em linguagem natural."
)

pergunta = st.text_input(
    "Digite sua pergunta:"
)

if st.button("Perguntar à IA"):
    if pergunta:
        with st.spinner("Analisando os dados..."):

            dados_contexto = gerar_resumo_indicadores(df)
            
            resposta = responder_pergunta(
                pergunta,
                dados_contexto
            )

            st.success("Resposta da IA")
            st.write(resposta)

    else:
        st.warning("Digite uma pergunta antes de continuar.")


