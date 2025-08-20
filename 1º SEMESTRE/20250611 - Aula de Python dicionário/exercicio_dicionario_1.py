traducao = {
    "nome":"name",
    "mesa":"desk ou table",
    "relógio":"clock ou watch",
    "livro":"book",
    "cachorro":"dog"
}

while True:
    palavra = input("Digite qual palavra deseja que seja traduzida na lista: ")
    if palavra in traducao:
        print(f"{palavra} = {traducao[palavra]}")
    else:
        print("Essa palavra não está na lista.")