nome = input("Digite seu nome: ")
nota = float(input("Digite a nota: "))
if nota >= 9:
    print(f"Sua nota é excelente, {nome}!")
elif nota >=7:
    print(f"Sua nota é boa, {nome}")
elif nota >=5:
    print(f"Sua nota é satisfatória, {nome}!")
elif nota >= 3:
    print(f"Sua nota é ruim, {nome}")
else:
    print(f"Sua nota é péssima, {nome}")