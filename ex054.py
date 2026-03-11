import datetime
maior = 0
menor = 0
for i in range(1, 7):
    nascemento = int(input(f'Em que ano a {i}° nasceu: '))
    idade = datetime.datetime.now().year - nascemento
    if idade >= 18:
        maior += 1
    else:
        menor += 1

print(f'Teve {maior} pessoas maiores de 18 anos')
print(f'Teve {menor} de 18 anos')
