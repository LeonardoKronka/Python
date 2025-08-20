lista_numeros = []
lista_par = []
lista_impar = []
soma = 0
while True:
    numero = int(input("Digite um número (0 para sair): "))
    if numero == 0:
        break
    else: 
        lista_numeros.append(numero)

for i in range(len(lista_numeros)):
    soma += lista_numeros[i]
    if lista_numeros[i]%2 == 0:
        lista_par.append(lista_numeros[i])
    else: 
        lista_impar.append(lista_numeros[i])
    

#for numero in lista_numeros:
 #   if numero%2 == 0:
  #      lista_par.append(numero)
   # else: 
    #    lista_impar.append(numero)

lista_par_organizada = lista_par.sort()
lista_impar_organizada = lista_impar.sort()
lista_numeros_organizada = lista_numeros.sort()

print(f"Lista números impar: {lista_impar}")
print(f"Lista números par: {lista_par}")
print(f"Soma da primeira lista: {soma}")
print(f"Lista completa de numeros: {lista_numeros}")


