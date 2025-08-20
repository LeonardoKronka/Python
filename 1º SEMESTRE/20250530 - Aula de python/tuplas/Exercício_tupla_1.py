nome_alunos = []
nota_1_lista = []
nota_2_lista = []
media_lista = []
media_alunos = []
situacao = []
soma_1 = 0
media_prova1 = 0
media_prova2 = 0
for i in range (10):
    nome = input("Digite seu nome: ")
    nome_alunos.append(nome)
    nota_1 = float(input("Digite a nota da primeira prova: "))
    nota_1_lista.append(nota_1)
    
    nota_2 = float(input("Digite a nota da segunda prova: "))
    nota_2_lista.append(nota_2)


for i in range (10):
    media_cada = (nota_1_lista[i] + nota_2_lista[i])/2
    media_alunos.append(media_cada)

    if media_cada >= 7:
        situacao.append("Aprovado")
    else:
        situacao.append("Reprovado")

    print(f"\nAluno: {nome_alunos[i]}\nNota 1: {nota_1_lista[i]}\nNota 2: {nota_2_lista[i]}\nMédia: {media_alunos[i]}\nSituação: {situacao[i]}")

for i in range (10):
    media_prova1 += nota_1_lista[i]
    media_prova2 += nota_2_lista[i]
media_prova1 = media_prova1/10
media_prova2 = media_prova2/10

print(f"\nMédia da turma na prova 1: {media_prova1}\nMédia da turma na prova 2: {media_prova2}")