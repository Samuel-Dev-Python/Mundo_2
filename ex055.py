peso_lista = []
for i in range(1, 6):
    peso = float(input(f'Digite o peso da pessoa {i}°: '))
    peso_lista.append((peso))
    peso_lista.sort(reverse=True)
print(f'O maior peso foi {peso_lista[0]}Kg e o menor {peso_lista[-1]}Kg')
