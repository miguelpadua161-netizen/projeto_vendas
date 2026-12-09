import matplotlib.pyplot as plt

cidades = ["Franca", "Ribeirão Preto", "Batatais"]
vendas = [45, 70, 20]

plt.bar(cidades, vendas, color="green")
plt.title("Vendas de Tênis por cidade")
plt.xlabel("Cidade")
plt.ylabel("Quantidade")
plt.show()