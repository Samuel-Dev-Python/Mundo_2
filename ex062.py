print('GERADOR DE PA')
print('-=' * 12)
a = int(input('Digite o primeiro termo: '))
r = int(input('Digite a razão: '))
total = 0 
i = 1
mais = 10
while True:
    total += mais
    while i <= total:
        an = a + (i - 1) * r
        print(an, end=', ') 
        i += 1
    mais = int(input('\nQuantos termos quer mostrar a mais? '))
    if mais == 0:
        break
    