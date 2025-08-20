import random
participantes = []
sort = []
while True:
    nome = str(input("Digite um nome (0 para sair): "))
    if nome =='0':
        break
    participantes.append(nome)
print(participantes)
for i in range (len(participantes)):
    nome_sort = random.choice(participantes)
    sort.append(nome_sort)
    participantes.remove(nome_sort)
print(sort)
cont = 1
for i in sort:
    print(f"Ordem de sorteio: {cont}º: {i}")
    cont += 1
for i in range(len(sort)):
    for j in range(i + 1, len(sort)):
        if sort[i] > sort[j]:
            temp = sort[i]
            sort[i] = sort[j]
            sort[j] = temp
print("\nNomes em ordem alfabética:")
for nome in sort:
    print(nome)

