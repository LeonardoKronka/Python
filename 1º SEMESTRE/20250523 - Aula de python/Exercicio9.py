nome = input("Qual seu nome? ")
senha = input("Crie uma senha: ")
if senha == nome:
    print("Não aceitamos senhas iguais ao nome, por favor, tente novamente")
else:
    print("Senha salva com sucesso!")