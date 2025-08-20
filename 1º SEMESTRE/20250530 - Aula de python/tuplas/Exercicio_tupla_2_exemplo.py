produto = []
quantidade = []
preco = []
total = 0
produto_mais_barato = 999999
produto_mais_caro = 0
media_preco = 0
produtos_baratos = []
produtos_caros = []
ciclos = 3
nome_produto_barato = ''
nome_produto_caro = ''
for i in range (ciclos):
    produto.append(input("Digite o nome do produto: "))
    quantidade.append(int(input("Digite a quantidade: ")))
    preco.append(float(input("Digite o valor por unidade: ")))

for i in range (ciclos):
    total += quantidade[i]*preco[i]
    media_preco += preco[i]
    if preco[i] < produto_mais_barato:
        produto_mais_barato = preco[i]
        nome_produto_barato = produto[i]
    if preco[i] > produto_mais_caro:
        produto_mais_caro = preco[i]
        nome_produto_caro = produto[i]

media_preco /= ciclos
for i in range (ciclos):
    if preco[i] >= media_preco:
        produtos_caros.append(produto[i])
    else:
        produtos_baratos.append(produto[i])

print(f"\n| Produto mais caro: {nome_produto_caro} |\n| Produto mais barato: {nome_produto_barato} |\n| Total da compra: R${total} |")
print(f"Média do preço de todos os produtos: R${media_preco:.2f}")
print(f"\n| Produtos abaixo da média: {produtos_baratos} |\n| Produtos acima ou igual a média: {produtos_caros} |")


