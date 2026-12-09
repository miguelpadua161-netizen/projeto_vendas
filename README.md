# Projeto Vendas: NumPy + Pandas

Projeto de estudo para praticar limpeza e análise de dados.

## O que o projeto faz

1. `gerar_dados.py`: gera 200 vendas fictícias (produto, cidade e valor) utilizando NumPy e deixa 10 valores em branco na coluna `produto`.
2. `limpar_dados.py`: preenche os valores ausentes com a média do próprio produto.
3. `analise_vendas.py`: utiliza `groupby` para calcular o total de vendas por cidade, a média por produto e identificar a cidade que mais vendeu tênis.

## Resultados

- Qual cidade vendeu mais tênis e quantas unidades? Os resultados indicaram que foi Franca.
- Qual é a média de cada produto?
  - Calça: 120.56
  - Camisa: 48.62
  - Tênis: 251.72

## Como rodar

```bash
pip install numpy pandas
python gerar_dados.py
python limpar_dados.py
python analise_vendas.py
```

## O que aprendi

- Como identificar dados ausentes e preenchê-los sem gerar erros.
- Como utilizar o NumPy para realizar cálculos com dados em arrays.
- O que a função `fillna()` faz e por que é necessário guardar o resultado.
- A diferença entre `size()` e `sum()`.
- Por que o `groupby()` precisa de uma função de agregação no final.


## Gráficos

### Total de vendas por cidade
![Total de vendas por cidade](vendas_por_cidade.png)

### Média de valor por produto
![Média de valor por produto](Media_por_produto.png)

### Distribuição dos valores
Os três grupos correspondem aos três produtos (Camisa, Calça e Tênis).

![Histograma dos valores](histograma_de_valores.png)