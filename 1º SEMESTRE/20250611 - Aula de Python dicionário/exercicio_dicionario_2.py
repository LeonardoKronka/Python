frutas = {}

for i in range(3):
    nome = input("Digite o nome da fruta:").upper()
    valor = int(input(f"Digite o valor da fruta {nome} por quilo: R$"))
    frutas[nome] = valor

for fruta, valor in frutas.items():
    print(f"{fruta}: R${valor:.2f} por kg")