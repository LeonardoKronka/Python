contatos = {}

while True:

    nome = input("Digite seu nome ('fim' para sair): ").lower()
    if nome == 'fim':
        break
    else:
        telefone = input("Digite seu número de telefone: ")
        email = input("Digite seu e-mail: ")
        contatos[nome] = telefone, email

for nome, (telefone,email) in contatos.items():
   print(f"Nome: {nome} | Telefone: {telefone} | E-mail: {email}")


    