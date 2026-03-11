import random
jogadas = ['pedra', 'papel', 'tesoura']
print('Vamos Jogar Jokenpô')

pc = random.randint(0, 2)
jogador = int(input("""
[0] Pedra
[1] Papel
[2] Tesoura
"""))

print(f'Eu joguei {jogadas[pc]} e você {jogadas[jogador]}')

if pc == 0:
    if jogador == 0:
        print('Deu empate!')
    elif jogador == 1:
        print('Você venceu!')
    elif jogador ==  2:
        print('Você perdeu!')
    else:
        print('Escolha uma opção valida!')

elif pc == 1:
    if jogador == 0:
        print('Você perdeu!')
    elif jogador == 1:
        print('Deu empate!')
    elif jogador ==  2:
        print('Você venceu!')
    else:
        print('Escolha uma opção valida!')

elif pc == 2:
    if jogador == 0:
        print('Você venceu!')
    elif jogador == 1:
        print('Você perdeu!')
    elif jogador ==  2:
        print('Deu empate!')
    else:
        print('Escolha uma opção valida!')

