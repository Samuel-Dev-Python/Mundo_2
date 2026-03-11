soma = 0
num_anterior = 0
while True:
    num = int(input('Digite um número: [999 para o sistema] '))

    if num == 999:
        break
    soma += num
print(soma)