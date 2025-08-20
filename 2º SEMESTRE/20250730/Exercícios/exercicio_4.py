novo_arquivo = "notas.txt" 

n = 1 

with open(novo_arquivo, "w") as arquivo:

    while True:
        nome_aluno = input("Digite o nome do aluno: ")
        nota_aluno = int(input("Digite a nota do aluno: "))
        arquivo.write(f"{n}. {nome_aluno} = {nota_aluno}\n")
        sair = input("Deseja sair?: ")
        
        if sair == "sim":
            break
        else:
            n = n + 1 
            continue
        
        