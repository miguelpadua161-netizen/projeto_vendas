# Projeto Vendas: NumPy + Pandas

Projeto de estudo para praticar limpeza e análise de dados.

## O que o projeto faz
1. `gerar_dados.py`: gera 200 vendas fictícias (produto, cidade e valor) com NumPy e deixa 10 valores em branco de propósito.
2. `limpar_dados.py`: preenche os valores que faltam com a média do próprio produto.
3. `analise_vendas.py`: usa groupby para total por cidade, média por produto e cidade que mais vendeu Tênis.

## Resultados
- Qual cidade vendeu mais Tênis, e quantas unidades? os dois resultados deram franca
- Qual a média de cada produto?

## Como rodar
pip install numpy pandas
python gerar_dados.py
python limpar_dados.py
python analise_vendas.py

## O que aprendi
- fazendo esse projeto aprendi como pegar dados "sujos" e devolver eles sem nenhum erro
- bati a cabeça para conseguir fazer os calculos com os dados em pandas no arquivo "analise_vendas"
- o que o fillna faz e por que precisou guardar o resultado;
- a diferença entre .size() e .sum();
- por que o groupby precisa de uma função no final.