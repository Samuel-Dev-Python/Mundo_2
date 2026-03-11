soma = i = 0

while True:
    num = int(input('Digite um número: [999 para]'))


    if num == 999:
        break
    soma += num
    i += 1
print(f'Foram digitados {i} números e a somas deles é {soma}')
