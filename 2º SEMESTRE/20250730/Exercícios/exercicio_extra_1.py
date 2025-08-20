presenca_arquivo = "presenca.txt"

def menu():
    print("=== Sistema de Presença ===")
    print("1. Registrar presença\n2. Ver lista de presença\n3. Sair")

def registrar_presença():
    nome = input("Digite o nome do aluno: ")
    with open(presenca_arquivo, "a") as arquivo:  # Usar "a" para adicionar ao invés de sobrescrever
        arquivo.write(f"{nome}\n")
        print("Nome adicionado")

def lista_presença():
    try:
        with open(presenca_arquivo, "r") as arquivo:
            linhas = arquivo.readlines()
            if not linhas:
                print("Lista vazia")
                return
            cont = 1
            print("=== Lista de Presença ===")
            for i in linhas:
                print(f"{cont}. {i.strip()}")
                cont += 1
    except FileNotFoundError:
        print("Arquivo de presença não encontrado.")

while True:
    menu()
    escolha = input("Escolha uma opção: ")
    
    if escolha == "1":
        registrar_presença()
    elif escolha == "2":
        lista_presença()
    elif escolha == "3":
        print("Saindo....")
        break
    else:
        print("Opção inválida.")


