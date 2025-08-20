alunos = {}
soma = 0 
for i in range (3):
    nome = input("Digite seu nome: ")
    nota = float(input("Qual sua nota: "))
    soma += nota
    alunos[nome] = nota
print("\n--- NOTAS ---")
for alunos, nota in alunos.items():
    print(f"{alunos}.- {nota}")

media = soma/3
print(f"Média da sala: {media}")