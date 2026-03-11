num1 = int(input('Digite um número: '))
num2 = int(input('Digite um número: '))

while True:
    menu = int(input('''
[1] somar
[2] multiplicar
[3] maior 
[4] novos números
[5] sair
                 '''))
    
    if menu == 1:
        soma = num1 + num2 
        print(f'{num1} + {num2} = {soma}')

    elif menu == 2:
        multi = num1 * num2
        print(f'{num1} X {num2} = {multi}')

    elif menu == 3:
        if num1 > num2:
            print(f'O número {num1} é maior')

        elif num1 < num2:
            print(f'O número {num2} é maior')

        else:
            print('Os dois são iguais')
    elif menu == 4:
        num1 = int(input('Digite um número: '))
        num2 = int(input('Digite um número: ')) 

    elif menu == 5:
        break
    