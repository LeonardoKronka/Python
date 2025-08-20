acertos = 0
erros = 0

numero = int(input("Digite um número de 1 a 10: "))
if numero > 10 and numero < 1:
    print("Opção inválida, tente novamente!")
for i in range(1,11):
    resultado = int(input(f"{numero} x {i} = "))
    if resultado == numero * i:
        acertos += 1
        print("CORRETO!")
    else: 
        erros += 1
        print(f"ERRADO! O resultado correto é {numero * i}")

print(f"TOTAL DE ACERTOS: {acertos}")
print(f"TOTAL DE ERROS: {erros}")
