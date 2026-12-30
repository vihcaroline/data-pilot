import pandas as pd

df = pd.read_csv("data/sales.csv")

print(df.head())
print(df.shape)
print(df.dtypes)

df["data"] = pd.to_datetime(df["data"], errors="coerce")
print(df.dtypes)

df["mes"] = df["data"].dt.to_period("M").astype(str)
print(df[["data", "mes"]].head())

df["status"] = df["status"].str.strip().str.lower()
print(df["status"].value_counts())

df["receita"] = df["quantidade"] * df["preco_unitario"]

print(df[["quantidade", "preco_unitario", "receita"]].head())

df_concluidos = df[df["status"] == "concluido"]

print(df_concluidos.shape)

df_concluidos = df[df["status"] == "concluido"].copy()

print("\n--- Pedidos concluídos ---")
print(df_concluidos.shape)

receita_total = df_concluidos["receita"].sum()

total_pedidos = df_concluidos["pedido_id"].nunique()

ticket_medio = receita_total / total_pedidos

total_clientes = df_concluidos["cliente_id"].nunique()

taxa_cancelamento = (
    (df["status"] == "cancelado").sum() / len(df)
) * 100

print("\n--- MÉTRICAS DE VENDAS ---")

print(f"Receita total: R$ {receita_total:,.2f}")
print(f"Total de pedidos: {total_pedidos}")
print(f"Ticket médio: R$ {ticket_medio:,.2f}")
print(f"Total de clientes: {total_clientes}")
print(f"Taxa de cancelamento: {taxa_cancelamento:.2f}%")

receita_mensal = df_concluidos.groupby("mes")["receita"].sum()

print("\n--- RECEITA MENSAL ---")
print(receita_mensal)

receita_categoria = (
    df_concluidos.groupby("categoria")["receita"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- RECEITA POR CATEGORIA ---")
print(receita_categoria)

print("\n--- VALORES AUSENTES ---")
print(df.isnull().sum())

print("\n--- PEDIDOS DUPLICADOS ---")
print(df.duplicated(subset=["pedido_id"]).sum())

data_inicial = df["data"].min()
data_final = df["data"].max()

print("\n--- PERÍODO DA BASE ---")
print(f"Data inicial: {data_inicial}")
print(f"Data final: {data_final}")

quantidades_invalidas = (df["quantidade"] <= 0).sum()
precos_invalidos = (df["preco_unitario"] <= 0).sum()

print("\n--- VERIFICAÇÃO DE VALORES ---")
print(f"Quantidades inválidas: {quantidades_invalidas}")
print(f"Preços inválidos: {precos_invalidos}")

import os

os.makedirs("data_processed", exist_ok=True)

print("\nPasta de dados tratados criada!")

df.to_csv(
    "data_processed/sales_clean.csv",
    index=False,
    sep=";",
    decimal=","
)

print("Arquivo sales_clean.csv salvo com sucesso!")

df_verificacao = pd.read_csv(
    "data_processed/sales_clean.csv",
    sep=";",
    decimal=","
)

print("\n--- VERIFICAÇÃO DO ARQUIVO ---")
print(df_verificacao.shape)
print(df_verificacao.head())

print("\nProcessamento concluído!")

from metrics import (
    calcular_receita,
    calcular_total_pedidos,
    calcular_ticket_medio,
    calcular_total_clientes,
    calcular_taxa_cancelamento,
    calcular_receita_mensal,
    calcular_receita_categoria
)


print("\n--- TESTANDO FUNÇÕES MODULARES ---")

print(f"Receita: R$ {calcular_receita(df):,.2f}")

print(f"Pedidos: {calcular_total_pedidos(df)}")

print(f"Ticket médio: R$ {calcular_ticket_medio(df):,.2f}")

print(f"Clientes: {calcular_total_clientes(df)}")

print(f"Cancelamento: {calcular_taxa_cancelamento(df):.2f}%")


print("\n--- RECEITA MENSAL COM FUNÇÃO ---")

print(calcular_receita_mensal(df))


print("\n--- RECEITA POR CATEGORIA COM FUNÇÃO ---")

print(calcular_receita_categoria(df))
