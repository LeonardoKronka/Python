print("VAMOS CALCULAR SEU IMC!!!")
peso = float(input("Digite seu peso em kg: "))
altura = float(input("Digite sua altura em metros: "))
imc = peso/ (altura*altura)
if imc < 18.5:
    classificacao = "abaixo do peso"
elif imc >= 18.5 and imc < 25:
    classificacao = "no peso normal"
elif imc >= 25 and imc < 30:
    classificacao = "com sobrepeso"
elif imc >= 30 and imc < 35: 
    classificacao = "com obesidade grau 1"
elif imc >= 35 and imc < 40: 
    classificacao = "com obesidade grau 2"
else:
    classificacao = "com obesidade grau 3"

resultado = f"Seu IMC é: {imc:.2f} e você está {classificacao}"
print(resultado)
