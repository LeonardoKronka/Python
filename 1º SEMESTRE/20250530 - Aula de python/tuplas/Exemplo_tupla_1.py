paises = "Brasil", "Paraguai", "Uruguai", "México"
pais = paises [0]
print(pais) #Brasil

fatia = paises[1:3]
print(fatia) # ('Paraguai', 'Uruguai')

paises[1] = "Colômbia" #Vai dar erro porque a tupla é imutável