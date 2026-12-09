import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("vendas_limpo.csv")

total_cidade = df.groupby("cidade")["valor"].sum()

total_cidade.plot(kind="bar")
plt.title("Total de vendas por cidade")
plt.ylabel("Valor (R$)")
plt.tight_layout()
plt.savefig("vendas_por_cidade.png")
plt.show()