pessoas = {}
mais_18 = {}
menos_18 = {}
while True:
    nome = input("Digite o seu nome: ")
    idade = input("Digite sua idade('fim' para sair):")
    if idade == 'fim':
        break
    elif idade >= '18':
        mais_18[nome] = idade

    else:
        menos_18[nome] = idade


print("\n--- LISTA DE PESSOAS COM MAIS DE 18 ANOS---")
for mais_18, idade in mais_18.items():
    print(f"{mais_18}.- {idade}")

print("\n--- LISTA DE PESSOAS COM MENOS DE 18 ANOS--- ")
for menos_18, idade in menos_18.items():
    print(f"{menos_18}.- {idade}")