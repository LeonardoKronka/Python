numero = int(input("Digite um número de 1 a 3: "))
match numero:
    case 1:
        print("Um")
    case 2:
        print("Dois")
    case 3:
        print("Três")
    case _:
        print("Outro número")