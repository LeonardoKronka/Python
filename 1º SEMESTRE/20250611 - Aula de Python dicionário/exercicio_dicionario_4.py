letras = {}
print("\n--- CONTADOR DE LETRAS ---")
palavra = str(input("Digite uma palavra: "))

for letra in palavra:
    if letra in letras:
        letras[letra]+=1
    else:
        letras[letra]=1

print(letras)
