valor = int(input('Qual o valor que você deseja sacar R$'))
cedulas = 50
total_ced = 0
total = valor
while True:
    if total >= cedulas:
        total -= cedulas
        total_ced += 1

    else:
        if total_ced > 0:
            print(f'Total de {total_ced} cédulas de R${cedulas}')

        if cedulas == 50:
            cedulas = 20

        elif cedulas == 20:
            cedulas = 10

        elif cedulas == 10:
            cedulas = 1
        total_ced = 0

    if total == 0:
        break
