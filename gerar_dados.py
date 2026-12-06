import numpy as np
import pandas as pd

np.random.seed(42)

n = 200

df = pd.DataFrame({
    "produto": np.random.choice(["Camisa", "Calça", "Tênis"], n),
    "cidade" : np.random.choice(["Franca", "Ribeirão Preto", "Batatais"], n)
})

base = df["produto"].map({"Camisa": 50, "Calça" : 120, "Tênis" : 250})

df["valor"] = (base + np.random.normal(0, 10, n)).round(2)


buracos = np.random.choice(n, 10, replace=False)
df.loc[buracos, "valor"] = np.nan

df.to_csv("vendas.csv", index=False)
print(df.head())
print("Valores faltando: ", df["valor"].isna().sum())