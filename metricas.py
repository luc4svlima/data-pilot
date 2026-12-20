import pandas as pd


def receita_total(df):
    return df.loc[df["status"] == "concluido", "receita"].sum()


def total_pedidos(df):
    return df.loc[df["status"] == "concluido", "pedido_id"].nunique()


def ticket_medio(df):
    pedidos = total_pedidos(df)
    return receita_total(df) / pedidos if pedidos else 0


def clientes_unicos(df):
    return df.loc[df["status"] == "concluido", "cliente_id"].nunique()


def taxa_cancelamento(df):
    cancelados = df.loc[df["status"] == "cancelado", "pedido_id"].nunique()
    total = df["pedido_id"].nunique()

    return cancelados / total * 100 if total else 0

def receita_por_periodo(df, inicio, fim):

    datas = pd.to_datetime(df["data"])

    inicio = pd.to_datetime(inicio)
    fim = pd.to_datetime(fim)

    if inicio > fim:
        raise ValueError("Período inválido.")

    filtrado = df[(datas >= inicio) & (datas <= fim)]

    return receita_total(filtrado)

# Teste das funções
if __name__ == "__main__":
    df = pd.read_csv("sales_clean.csv", sep=";", decimal=",")

    print(f"Receita total: {receita_total(df):.2f}")
    print(f"Total de pedidos: {total_pedidos(df)}")
    print(f"Ticket médio: {ticket_medio(df):.2f}")
    print(f"Clientes únicos: {clientes_unicos(df)}")
    print(f"Taxa de cancelamento: {taxa_cancelamento(df):.2f}%")
    print(receita_por_periodo(df, "2025-11-01", "2025-11-30"))