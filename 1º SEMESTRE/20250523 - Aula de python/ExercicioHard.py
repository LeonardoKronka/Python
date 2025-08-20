acertos = 0
erros = 0

numero = int(input("Digite um número de 1 a 10: "))
if numero > 10 and numero < 1:
    print("Valor inválido, tente novamente!")
resultado_tabuada_1 = int(input(f"{numero} x 1 = "))
if resultado_tabuada_1 == numero*1:
    print("CORRETO!")
    acertos = acertos + 1
else:
    print(f"Que pena, você errou, o resultado correto é {numero*1}")
    erros = erros + 1
resultado_tabuada_2 = int(input(f"{numero} x 2 = "))
if resultado_tabuada_2 == numero*2:
    acertos = acertos + 1
    print("CORRETO!")
else:
    erros = erros + 1
    print(f"Que pena, você errou, o resultado correto é {numero*2}")
resultado_tabuada_3 = int(input(f"{numero} x 3 = "))
if resultado_tabuada_3 == numero*3:
    acertos = acertos + 1
    print("CORRETO!")
else:
    erros = erros + 1
    print(f"Que pena, você errou, o resultado correto é {numero*3}")
resultado_tabuada_4 = int(input(f"{numero} x 4 = "))
if resultado_tabuada_4 == numero*4:
    acertos = acertos + 1
    print("CORRETO!")
else:
    erros = erros + 1
    print(f"Que pena, você errou, o resultado correto é {numero*4}")
resultado_tabuada_5 = int(input(f"{numero} x 5 = "))
if resultado_tabuada_5 == numero*5:
    acertos = acertos + 1
    print("CORRETO!")
else:
    erros = erros + 1
    print(f"Que pena, você errou, o resultado correto é {numero*5}")
resultado_tabuada_6 = int(input(f"{numero} x 6 = "))
if resultado_tabuada_6 == numero*6:
    acertos = acertos + 1
    print("CORRETO!")
else:
    erros = erros + 1
    print(f"Que pena, você errou, o resultado correto é {numero*6}")
resultado_tabuada_7 = int(input(f"{numero} x 7 = "))
if resultado_tabuada_7 == numero*7:
    acertos = acertos + 1
    print("CORRETO!")
else:
    erros = erros + 1
    print(f"Que pena, você errou, o resultado correto é {numero*7}")
resultado_tabuada_8 = int(input(f"{numero} x 8 = "))
if resultado_tabuada_8 == numero*8:
    acertos = acertos + 1
    print("CORRETO!")
else:
    erros = erros + 1
    print(f"Que pena, você errou, o resultado correto é {numero*8}")
resultado_tabuada_9 = int(input(f"{numero} x 9 = "))
if resultado_tabuada_9 == numero*9:
    acertos = acertos + 1
    print("CORRETO!")
else:
    erros = erros + 1
    print(f"Que pena, você errou, o resultado correto é {numero*9}")
resultado_tabuada_10 = int(input(f"{numero} x 10 = "))
if resultado_tabuada_10 == numero*10:
    acertos = acertos + 1
    print("CORRETO!")
else:
    erros = erros + 1
    print(f"Que pena, você errou, o resultado correto é {numero*10}")

print(f"Total de acertos {acertos}, Total de erros {erros}")