cont_idade = 0
cont_grupo = 0
cont_homem = 0
cont_mulher = 0
soma_mulher = 0
soma_homem = 0
for contador in range (10):
    sexo = str(input("Você é mulher ou homem?(M ou H): ")).lower()
    if sexo == 'm':
        idade_mulher = int(input("Digite sua idade: "))
        cont_idade = cont_idade+1
        soma_mulher = soma_mulher + idade_mulher
        cont_mulher = cont_mulher+1
        cont_grupo = cont_grupo+1

    if sexo == 'h':
        idade_homem = int(input("Digite sua idade: {contador}"))
        cont_idade = cont_idade+1
        soma_homem = soma_homem + idade_homem
        cont_homem = cont_homem+1
        cont_grupo = cont_grupo+1

media_mulheres = soma_mulher/cont_mulher
media_homens = soma_homem/cont_homem
media_total = (soma_homem + soma_mulher)/(cont_mulher + cont_homem) 

print(f"A média da idade das mulheres é: {media_mulheres:.2f}")
print(f"A média da idade dos homens é: {media_homens:.2f}")
print(f"Idade média de todos do grupo: {media_total:.2f}")
    


    