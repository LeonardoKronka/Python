
#função soma
def soma(n1,n2):
    soma = n1+n2
    return soma
#função subtração
def subtracao(n1,n2):
    sub = n1-n2
    return sub

def multiplicacao(n1,n2):
    mult = n1*n2
    return mult

def divisao(n1,n2):
    div = n1/n2
    return div

def resto(n1,n2):
    rest = n1%n2
    return rest

def inteiro(n1,n2):
    valor = int(n1/n2)
    return valor

def raiz_quadrada(n1, n2):
    raiz = n1**(1/n2)
    return raiz

def exponencial(n1, n2):
    exp = n1**n2
    return exp
#codigo principal
while True:
    print('\n| 1- Soma |\n| 2- Subtração |\n| 3- Multiplicação |\n| 4- Divisão |\n| 5- Resto da divisão |\n| 6- Valor inteiro da divisão |\n| 7- Raiz |\n| Exponenciação |')
    op = int(input("Qual opção deseja(se deseja sair digite 'sair'): "))
    if op == 'sair':
        break
    if op == 1:
        print('Bem vindo a calculadora')
        num1=int(input('Digite o primeiro numero: '))
        num2=int(input('Digite o segundo numero: '))
        print(f"O valor de soma {num1} + {num2} = {soma(num1,num2)}")
    elif op == 2:
        print('Bem vindo a calculadora')
        num1=int(input('Digite o primeiro numero: '))
        num2=int(input('Digite o segundo numero: '))
        print(f"O valor da subtração {num1} - {num2} = {subtracao(num1,num2)}")
    elif op == 3:
        print('Bem vindo a calculadora')
        num1=int(input('Digite o primeiro numero: '))
        num2=int(input('Digite o segundo numero: '))
        print(f"O valor da multiplicação de {num1} x {num2} = {multiplicacao(num1,num2)}")
    elif op == 4:
        print('Bem vindo a calculadora')
        num1=int(input('Digite o primeiro numero: '))
        num2=int(input('Digite o segundo numero: '))
        print(f"O valor da divisão entre {num1} e {num2} = {divisao(num1, num2)}")
    elif op == 5:
        print('Bem vindo a calculadora')
        num1=int(input('Digite o primeiro numero: '))
        num2=int(input('Digite o segundo numero: '))
        print(f"O resto da divisão entre {num1} e {num2} = {resto(num1,num2)}")
    elif op == 6:
        print('Bem vindo a calculadora')
        num1=int(input('Digite o primeiro numero: '))
        num2=int(input('Digite o segundo numero: '))
        print(f"O valor inteiro da divisão entre {num1} e {num2} = {inteiro(num1, num2)}")
    elif op == 7:
        num1 = int(input('Digite um número: '))
        num2 = int(input("Digite o expoente, raiz quadrada(2), raiz cubica(3) e etc :"))
        print(f"A raiz quadrada de {num1} = {raiz_quadrada(num1, num2)}")
    elif op == 8:
        print('Bem vindo a calculadora')
        num1=int(input('Digite o primeiro numero: '))
        num2=int(input('Digite o segundo numero: '))
        print(f"{num1} elevado a {num2} = {exponencial(num1,num2)}")

    else:
        print("Comando inválido!!")



        
