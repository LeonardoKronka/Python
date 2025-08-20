digito = input("Digite o dígito que deseja: ").lower()

if digito in 'aeiou': 
    print("O dígito é uma vogal.")
elif digito in 'bcdfghjklmnpqrstvwxyz':
    print("O dígito é uma consoante.")
else:
    print("O dígito é um símbolo.")