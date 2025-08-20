opcao = input("Selecione a opção (novo/abrir/editar):")
match opcao:
    case "novo":
        print("Criar novo arquivo")
    case "abrir":
        print("Abrir arquivo existente")
    case "editar":
        print("Editar aequivo")
    case _:
        print("Opção inválida")