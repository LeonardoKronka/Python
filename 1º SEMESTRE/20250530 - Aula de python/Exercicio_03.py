lista = []
repete = []
nao_repete = []
while True:
    numero = int(input("Digite um número (0 para sair): "))
    if numero == 0:
        break
    else:
        lista.append(numero)

for num in lista:
    quant = lista.count(num)
    if quant > 1:
        if num not in repete:
            repete.append(num)
    else:
        nao_repete.append(num)

print(f"A lista é: {lista}")
print(f"Os numeros que não repetem são: {nao_repete}")
print(f"Números que repetem: {repete}")