import pandas as pd

def tratar_dados(df):
    df = df.copy()

    df["data"] = pd.to_datetime(df["data"])
    df["status"] = df["status"].str.strip().str.lower()

    df = df.drop_duplicates()

    df["receita"] = df["quantidade"] * df["preco_unitario"]

    return df


if __name__ == "__main__":
    df = pd.read_csv("sales.csv")
    df_limpo = tratar_dados(df)

    print(df_limpo.head())
    print(df_limpo["status"].value_counts())

    df_limpo.to_csv(
        "sales_clean.csv",
        index=False,
        sep=";",
        decimal=","
    )