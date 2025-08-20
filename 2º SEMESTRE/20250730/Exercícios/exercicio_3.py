with open("nomes.txt", "r") as arquivo:
    conteudo = arquivo.read()
copia = "copia.txt"
with open(copia, "w") as arquivo_copia:
    arquivo_copia.write(conteudo)

