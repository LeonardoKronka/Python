par = []
impar = []
decrescente = []


def verifica_par_impar(numeros):
    if (numeros%2) == 0:
        numeros = 'par'
    else: 
        numeros = 'impar'
    return numeros

while True:
    numeros = int(input("Digite um número inteiro (-1 para sair): "))
    if numeros == -1:
        break
    else:
        decrescente.append(numeros)

    if verifica_par_impar(numeros) == 'par':
        par.append(numeros)
    else:
        impar.append(numeros)

decrescente.sort(reverse=True)
par.sort()
impar.sort()
print(f"A lista de todos os números em ordem decrescente: {decrescente}")
print(f"A lista de números pares: {par}")
print(f"A lista de números ímpares: {impar}")