def filtrar_concluidos(df):

    return df[df["status"] == "concluido"].copy()

def calcular_receita(df):

    df_concluidos = filtrar_concluidos(df)

    return df_concluidos["receita"].sum()

def calcular_total_pedidos(df):

    df_concluidos = filtrar_concluidos(df)

    return df_concluidos["pedido_id"].nunique()

def calcular_ticket_medio(df):

    receita = calcular_receita(df)

    pedidos = calcular_total_pedidos(df)

    if pedidos == 0:
        return 0

    return receita / pedidos

def calcular_total_clientes(df):

    df_concluidos = filtrar_concluidos(df)

    return df_concluidos["cliente_id"].nunique()

def calcular_taxa_cancelamento(df):

    total = len(df)

    if total == 0:
        return 0

    cancelados = (df["status"] == "cancelado").sum()

    return (cancelados / total) * 100

def calcular_receita_mensal(df):

    df_concluidos = filtrar_concluidos(df)

    return (
        df_concluidos.groupby("mes")["receita"]
        .sum()
    )

def calcular_receita_categoria(df):

    df_concluidos = filtrar_concluidos(df)

    return (
        df_concluidos.groupby("categoria")["receita"]
        .sum()
        .sort_values(ascending=False)
    )


def calcular_faturamento(df):
    """
    Calcula o faturamento total das vendas concluídas.
    """
    df_concluidos = filtrar_concluidos(df)

    return df_concluidos["receita"].sum()

def gerar_resumo_indicadores(df):

    receita = calcular_receita(df)
    pedidos = calcular_total_pedidos(df)
    ticket = calcular_ticket_medio(df)
    clientes = calcular_total_clientes(df)
    cancelamento = calcular_taxa_cancelamento(df)
    pontos_atencao = analisar_pontos_atencao(df)


    receita_mensal = calcular_receita_mensal(df)
    receita_categoria = calcular_receita_categoria(df)
    receita_produto = calcular_receita_produto(df)
    receita_cidade = calcular_receita_cidade(df)
    receita_canal = calcular_receita_canal(df)
    comparacao_produtos = comparar_dois_maiores_produtos(df)
    participacao_canal = calcular_participacao_canal(df)
    menores_produtos = calcular_tres_menores_produtos(df)


    resumo = f"""
    INDICADORES GERAIS

    Faturamento das vendas concluídas: R$ {receita:,.2f}
    Total de pedidos concluídos: {pedidos}
    Ticket médio: R$ {ticket:,.2f}
    Total de clientes: {clientes}
    Taxa de cancelamento: {cancelamento:.2f}%

    FATURAMENTO POR MÊS:
    {receita_mensal.to_string()}

    FATURAMENTO POR CATEGORIA:
    {receita_categoria.to_string()}
    
    FATURAMENTO POR PRODUTO:
    {receita_produto.to_string()}

    FATURAMENTO POR CIDADE:
    {receita_cidade.to_string()}
    
    FATURAMENTO POR CANAL:
    {receita_canal.to_string()}

    COMPARAÇÃO ENTRE OS DOIS MAIORES PRODUTOS:
    {comparacao_produtos}

    PARTICIPAÇÃO DOS CANAIS NO FATURAMENTO:
    {participacao_canal.to_string()}

    TRÊS PRODUTOS COM MENOR FATURAMENTO:
    {menores_produtos.to_string()}
    
    PONTOS DE ATENÇÃO IDENTIFICADOS:
    {chr(10).join(pontos_atencao)}
    """

    return resumo

def calcular_receita_produto(df):
    df_concluidos = filtrar_concluidos(df)

    return (
        df_concluidos.groupby("produto")["receita"]
        .sum()
        .sort_values(ascending=False)
    )

def calcular_receita_cidade(df):
    df_concluidos = filtrar_concluidos(df)

    return (
        df_concluidos.groupby("cidade")["receita"]
        .sum()
        .sort_values(ascending=False)
    )
def calcular_receita_canal(df):
    df_concluidos = filtrar_concluidos(df)

    return (
        df_concluidos.groupby("canal")["receita"]
        .sum()
        .sort_values(ascending=False)
    )

def comparar_dois_maiores_produtos(df):
    receita_produto = calcular_receita_produto(df)

    if len(receita_produto) < 2:
        return "Não há produtos suficientes para comparação."

    dois_maiores = receita_produto.head(2)
    diferenca = dois_maiores.iloc[0] - dois_maiores.iloc[1]

    return (
        f"Produto com maior faturamento: {dois_maiores.index[0]} "
        f"(R$ {dois_maiores.iloc[0]:,.2f})\n"
        f"Segundo produto: {dois_maiores.index[1]} "
        f"(R$ {dois_maiores.iloc[1]:,.2f})\n"
        f"Diferença de faturamento: R$ {diferenca:,.2f}"
    )

def calcular_participacao_canal(df):
    receita_canal = calcular_receita_canal(df)

    faturamento_total = receita_canal.sum()

    if faturamento_total == 0:
        return receita_canal

    participacao = (receita_canal / faturamento_total) * 100

    return participacao.sort_values(ascending=False)

def calcular_tres_menores_produtos(df):
    receita_produto = calcular_receita_produto(df)

    return receita_produto.sort_values(ascending=True).head(3)

def analisar_pontos_atencao(df):
    pontos = []

    taxa_cancelamento = calcular_taxa_cancelamento(df)

    if taxa_cancelamento >= 30:
        pontos.append(
            f"Taxa de cancelamento elevada: "
            f"{taxa_cancelamento:.2f}% dos pedidos foram cancelados."
        )

    receita_produto = calcular_receita_produto(df)

    if not receita_produto.empty:
        maior_produto = receita_produto.index[0]
        maior_receita = receita_produto.iloc[0]

        menor_produto = receita_produto.index[-1]
        menor_receita = receita_produto.iloc[-1]

        pontos.append(
            f"Produto com maior faturamento: {maior_produto} "
            f"(R$ {maior_receita:,.2f})."
        )

        pontos.append(
            f"Produto com menor faturamento: {menor_produto} "
            f"(R$ {menor_receita:,.2f}). "
            "Avaliar seu desempenho antes de tomar decisões."
        )

    participacao_canal = calcular_participacao_canal(df)

    if not participacao_canal.empty:
        maior_canal = participacao_canal.index[0]
        maior_participacao = participacao_canal.iloc[0]

        pontos.append(
            f"Canal com maior participação no faturamento: "
            f"{maior_canal} ({maior_participacao:.2f}%)."
        )

    return pontos
