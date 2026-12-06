import pandas as pd

df = pd.read_csv("vendas.csv")

#print(df.shape)         # (linhas, colunas)
#print(df.isna().sum())  # quantos valores faltam em cada coluna


media_valor = df["valor"].mean()
df["valor"] = df["valor"].fillna(
    df.groupby("produto")["valor"].transform("mean")
)
print(df)



print(df.isna().sum())


# 3) salve o resultado em "vendas_limpo.csv"
#    (dica: df.to_csv(..., index=False), igual ao arquivo anterior)
df.to_csv("vendas_limpo.csv", index=False)