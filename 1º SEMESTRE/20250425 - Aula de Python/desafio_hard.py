altura = float(input("Digite a altura do reservatório (em cm): "))
largura = float(input("Digite a largura do reservatório (em cm): "))
comprimento = float(input("Digite o comprimento do reservatório (em cm): "))
consumo = float(input("Qual o consumo (em litros/dia): "))
volume = (altura*largura*comprimento)/1000
print(f"Este reservatório tem capacidade para {volume} Litros")
dias = volume / consumo
print(f"A autonomia do reservatório é de {dias:.0f} dias")
if dias < 2:
    print("Consumo elevado")
elif dias >= 2 and dias < 7:
    print("Consumo moderado")
else:
    print("Consumo reduzido")

