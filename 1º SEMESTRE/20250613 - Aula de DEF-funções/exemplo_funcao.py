#funcao recebendo e retornando parametro
def python(parametro):
    print("Esta função recebeu ", parametro, " como parâmetro. ")
    print("O tipo desse parâmetro é: ", type (parametro))
    return "\nCurso de Python é top!"

#codigo principal
valor = 'tipo função'
print(python(valor))