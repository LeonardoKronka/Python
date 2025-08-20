import string

def verificar_senha(senhas):
    maiusculo = False
    minusculo = False
    numero = False
    caracter_especial = False
    tamanho = False
    for caractere in senha:
        if len(senha) >= 8:
            tamanho = True
        if caractere.isupper():
            maiusculo = True
        if caractere.islower():
            minusculo = True
        if caractere.isdigit():
            numero = True
        if caractere in string.punctuation:
            caracter_especial = True
    if tamanho == True and maiusculo == True and minusculo == True and numero == True and caracter_especial == True:
        return True
        
        
while True:
    senha = input("Digite uma senha forte (Mínimo 8 caracteres, pelo menos 1 letra maiúscula, 1 minúscula, 1 número e 1 caractere especial): ")
    
    if verificar_senha(senha) == True:
        print("Senha válida!")
        break
    else:
        print("Senha inválida! Tente novamente...")

        

    
