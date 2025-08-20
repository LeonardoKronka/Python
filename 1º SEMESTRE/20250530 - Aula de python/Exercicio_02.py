nova = []

print("=====LISTA=====")
while True:
    palavra = input("Digite uma palavra (0 para sair):")
    if palavra == '0':
        break
    else:
        nova.append(palavra)
contar = input("Qual palavra deseja contar? ")
print(f"Quantidade de vezes que {contar} aparece na lista: {nova.count(contar)}")
    