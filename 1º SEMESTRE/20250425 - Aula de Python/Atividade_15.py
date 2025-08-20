nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
if idade >= 18: 
    carteira = input("Você tem CNH? (responda com sim ou nao) ")
    if carteira == 'sim' or 'Sim':
        veiculo = input("Você tem algum veículo? (responda com sim ou nao) ")
        if veiculo == 'sim' or 'Sim':
            print(f"Você pode dirigir, {nome}!")
        else:
            print(f"Compre um veículo para dirigir, {nome}!")
    else:
        print(f"Você precisa tirar cateira para dirigir, {nome}!")
else:
    print(f"Muito jovem para dirigir, {nome}!")
