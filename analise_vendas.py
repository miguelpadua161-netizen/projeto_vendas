import pandas as pd

df = pd.read_csv("vendas_limpo.csv")

print(df.groupby("cidade")["valor"].sum())
print(df.groupby("produto")["valor"].mean())

mais_vendas = df[df["produto"] == "Tênis"].groupby("cidade")["produto"].size()
maior_faturamento = df[df["produto"] == "Tênis"].groupby("cidade")["valor"].sum()
print(f"Cidade que mais vendeu em quantidade: {mais_vendas.idxmax()}")
print(f"Cidade que mais vendeu em valor: {maior_faturamento.idxmax()}")


print(df.groupby("produto")["valor"].size())