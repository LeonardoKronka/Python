def converter_celcius_para_fahrenheir(celcius):
    fahrenheir = (celcius*1.8) +32
    return fahrenheir



celcius = float(input("Digite a temperatura em Celcius: "))
print(f"A temperatura convertida em Farenheir é {converter_celcius_para_fahrenheir(celcius)}")