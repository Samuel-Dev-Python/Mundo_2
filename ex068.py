import random

pc = random.randint(1, 10)
soma = i = 0

print('JOGO DE PAR OU ÍMPAR')

while True:
    jogador = int(input('Par[1] ou Ímpar[2]: '))

    if jogador == 1:
        num = int(input('Escolha um número de 1 a 10: '))
        soma = pc + num 

        if soma % 2 == 0:
            vecendor = jogador        
            i += 1
        else:
            vecendor = pc

    elif jogador == 2:
        num = int(input('Escolha um número de 1 a 10: '))
        soma = pc + num

        if soma % 2 != 0:
            vecendor = jogador
            i += 1
        else:
            vecendor = pc
    else:
        print('Escolha somente uma das opções validas!')

    if vecendor == pc:
        break

print(f'O você teve {i} vitorias')
