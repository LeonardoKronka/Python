quant = 0 
soma = 0
menor = 9999
maior = 0
for contador in range (10):
    numero = int(input("Digite valores inteiros {contador}: "))
    # se o numero for menor que o menor ele vira o menor
    if menor > numero: 
        menor = numero
    # se o numero for maior que o maior ele vira o maior
    if maior < numero:
        maior = numero
    
    soma = numero + soma
    quant = quant + 1
print(f"A média dos números é: {soma/quant}")
print(f"O menor número é: {menor}")
print(f"O maior número lido é: {maior}")
