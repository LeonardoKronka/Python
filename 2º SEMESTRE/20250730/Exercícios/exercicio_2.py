nome_arquivo = "nomes.txt"
with open (nome_arquivo, "r") as arquivo:
    linha = arquivo.readline()
    print(f"1: {linha}")
    linha = arquivo.readline()
    print(f"2: {linha}")
    linha = arquivo.readline()
    print(f"3: {linha}")
