nova = []
soma = 0
multiplicacao = 1
print("=====LISTA=====")
while True:
    num = int(input("Digite um número inteiro (0 para sair):"))
    if num == 0:
        break
    nova.append(num)
    soma += num
    multiplicacao = multiplicacao * num
nova.sort()
menor = nova[0]
maior = nova[-1]
print(f"Lista: {nova}")
print(f"Multiplicação de todos números: {multiplicacao}")
print(f"A soma de Todos os números é: {soma}")
print(f"O menor número da lista é: {menor}")
print(f"O maior número da lista é: {maior}")