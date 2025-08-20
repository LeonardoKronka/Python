lista = [4, 5, 3, 5]
print(f"Lista inicial: {lista}")
lista.append(2) # Adiciona um número na lista
print(f"Adicionando número 2 na lista: {lista}")
lista.insert(2, -3) # Insere um número em uma determinada posição
print(f"Adiciona o número -3 na posição 2 da lista: {lista}")
lista.remove(4)
print(f"Remove o número 4 da lista: {lista}")
lista.sort()
print(f"Deixa a lista em ordem crescente: {lista}")
lista.reverse()
print(f"Inverte a lista: {lista}")
qnt = lista.count(5)
print(f"Conta quantos números 5 tem na lista: {qnt}")
exc = lista.pop()
print(f"Remove o último número da lista: {lista}")
print(f"Número removido: {exc}")
del lista[2]
print(f"Remove o número que ta na posição 2 da lista: {lista}")
del lista[2:5]
print(f"Remove os números entre 2 a 5: {lista}")
lista.clear()
print (f"Apaga a lista: {lista}")
