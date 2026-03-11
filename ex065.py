media = maior = menor = soma = contador = 0

while True:
    num = int(input('Digite um número: '))
    flag = input('Deseja continuar: [S] [N] ').strip().upper()  

    contador += 1
    soma += num
    
    if contador == 1:
        maior = menor = num

    else:

        if num > maior:
            maior = num

        elif num < menor:
            menor = num

    if flag[0] == 'N':
        break

media = soma / contador
print(f'A média dos valores digitados foi {media:.2f}')
print(f'O maior número digitado foi {maior}')
print(f'O menor valor digitado foi {menor}')
