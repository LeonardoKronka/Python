#NOME DO ARQUIVO
nome_do_arquivo = "exemplo.txt"

with open(nome_do_arquivo, "w") as arquivo:
#ESCREVENDO NO ARQUIVO
    arquivo.write("Hello, SESI!\n")
    arquivo.write("Segunda linha de texto.\n")

#ADICIONANDO A UM ARQUIVO
with open(nome_do_arquivo, "a") as arquivo:
    arquivo.write("Linha adicionada ao final do arquivo.\n")


#ABRINDO O ARQUIVO COMO SOMENTE LEITURA
with open(nome_do_arquivo, "r") as arquivo:
    #lendo o conteúdo do arquivo
    conteudo = arquivo.read()

#IMPRIMINDO O ARQUIVO
print(conteudo)