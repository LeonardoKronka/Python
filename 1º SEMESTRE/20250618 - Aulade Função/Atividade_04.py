def quant_vogais(palavra):
    vogais = 'aeiou'
    contador = 0
    for letra in palavra:
        if letra in vogais:
            contador += 1
    return contador


palavra = input("Digite uma frase para contar quantas palavras ela possui: ").lower()
print(f"A frase digitada possui {quant_vogais(palavra)} vogal(is)")

