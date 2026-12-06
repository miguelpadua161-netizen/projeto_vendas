import pandas as pd

df = pd.read_csv("vendas_limpo.csv")

print(f"Soma das vendas de cada cidade: {df.groupby("cidade")["valor"].sum().round(2)}")
print(f"Média das vendas de cada produto: {df.groupby("produto")["valor"].mean().round(2)}")

mais_vendas = df[df["produto"] == "Tênis"].groupby("cidade")["produto"].size()
maior_faturamento = df[df["produto"] == "Tênis"].groupby("cidade")["valor"].sum()
print(f"Cidade que mais vendeu em quantidade: {mais_vendas.idxmax()}")
print(f"Cidade que mais vendeu em valor: {maior_faturamento.idxmax()}")


print(df.groupby("produto")["valor"].size())