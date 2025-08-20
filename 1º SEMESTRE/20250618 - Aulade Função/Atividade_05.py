def aplicar_desconto(preco,percentual):
    aplicado = preco - (preco*(percentual/100))
    return aplicado

while True:
    preco = float(input("Digite o preço do produto: "))
    percentual = float(input("Qual o percentual de desconto para o produto digitado: "))
    if percentual <= 0 :
        print(f"Percentual inválido! Como não houve desconto, o valor a ser pago pelo produto é R$ {preco}")
        break

    else:
        print(f"O valor final a ser pago no produto, após a aplicação do desconto, é R$ {aplicar_desconto(preco, percentual)}")
    
