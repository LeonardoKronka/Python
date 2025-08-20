alunos = {}

while True:

    nome = input("Digite seu nome ('fim' para sair): ").lower()
    if nome == 'fim':
        break
    else:
        media = int(input("Digite sua média: "))

        if media >= 7:
            situacao = "Aprovado"

        elif media >=5:
            situacao = "Recuperação"

        else:
            situacao = "Reprovado"

        alunos[nome] = media, situacao


for nome, (media, situacao) in alunos.items():
    print(f"Nome: {nome} | Média: {media} | Situação: {situacao}")





    