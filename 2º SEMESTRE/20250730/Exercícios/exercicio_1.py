nome_arquivo = "nomes.txt"

with open(nome_arquivo, "w") as arquivo:
    for i in range (3):
        nome = input("Digite um nome: ")
        arquivo.write(f"{nome}\n")

