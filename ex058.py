import random
pc = random.randint(0, 10)
palpites = 0

print('Vamos jogar!')
print('Escolha o número que eu estou pensando de 1 a 10')

while True:
    jogador = int(input('Escolha um número: '))
    palpites += 1
    
    if jogador == pc:
        break

print(f'Foram precisos {palpites} para acertar')
