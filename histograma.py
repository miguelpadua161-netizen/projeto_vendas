import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("vendas_limpo.csv")

plt.hist(df["valor"], bins=20)
plt.title("Histograma dos valores")
plt.xlabel("Valor")
plt.ylabel("Quantidade")
plt.savefig("histograma_de_valores.png")
plt.show()