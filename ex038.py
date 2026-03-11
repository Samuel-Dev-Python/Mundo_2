num1 = float(input('Digite o primeiro número: '))
num2 = float(input('Digite o segundo número: '))


if num1 > num2:
    maior = num1
    print('O primeiro valor é maior')
elif num2 > num1:
    maior = num2
    print('O segundo valor é maior')
else:
    print('Os dois são iguais!')
