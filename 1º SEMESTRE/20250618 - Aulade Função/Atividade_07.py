media_alunos = []

def classificar_medias(media_alunos):
    situacoes = {'aprovado': 0, 'reprovado': 0, 'recuperacao': 0}
    for media in media_alunos:
        if media >= 7:
            situacoes['aprovado'] += 1
        elif media >=5 and media <7:
            situacoes['recuperacao']+=1
        else:
            situacoes['reprovado']+=1
    return situacoes

while True:
    medias = float(input("Digite a média do aluno (-1 para sair): "))
    if medias == -1:
        break
    else:
        media_alunos.append(medias)


print(f"Situação dos alunos: {classificar_medias(media_alunos)}")

    
