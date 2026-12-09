import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("vendas_limpo.csv")

media_vendas = df.groupby("produto")["valor"].mean()

media_vendas.plot(kind="bar")
plt.title("Media de vendas por produto")
plt.ylabel("Valor medio")
plt.xlabel("Produto")
plt.tight_layout()
plt.savefig("Media_por_produto.png")
plt.show()