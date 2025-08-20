numero = int(input("Digite um número para saber o fatorial dele"))
fatorial = 1
for i in range (2, numero + 1):
    fatorial *= i
    print(f"O fatorial de {numero} é: {fatorial}")
