import math

def menu():
    print('Bem-vindo ao Menu!')
    print('\n1- Calcular Bhaskara\n2- Calcular Área do quadrado\n3- Calcular volume do cubo\n4- Sair')

def bhaskara(a, b, c):
    delta = (b**2) - (4 * a * c)

    if delta < 0:
        return "Não tem raizes reais"
    elif delta == 0:
        raiz = -b / (2*a)
        return raiz
    else:
        raiz_delta = math.sqrt(delta)
        x1 = (-b + raiz_delta) / (2*a)
        x2 = (-b - raiz_delta) / (2*a)
        return x1, x2

def area_quadrado(n1,n2):
    area = n1*n2
    return area

def volume_cubo(n1):
    n1 = float(input("Digite o lado do cubo: "))
    volume = n1**3
    return volume

while True:
    #PROGRAMA PRINCIPAL
    print(menu())

    opcao = int(input("Digite uma opção: "))
    if opcao == 1:
        a = int(input("Valor de A: "))
        b = int(input("Valor de B: "))
        c = int(input("Valor de C: "))
        print(f"\nOs valores de x1 e x2 são respectivamente: {bhaskara(a,b,c)}")
    elif opcao == 2:
        n1 = float(input("Digite o valor de um lado: "))
        n2 = float(input("Digite o valor do outro lado: "))
        if n1 == n2:
            print(f"A área do quadrado é: {area_quadrado(n1,n2)}")
        else:
            print(f"A área do retângulo é:{area_quadrado(n1,n2)}")
    elif opcao == 3:
        n1 = float(input("Digite o valor do lado do cubo: "))
        print(f"O volume do cubo é: {volume_cubo(n1)}")
    else: 
        break




