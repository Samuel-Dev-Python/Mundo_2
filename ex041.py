import datetime
nasc = int(input('Digite seu ano de nascimento: '))
idade = datetime.datetime.now().year - nasc

if idade <= 9:
    print('Mirim')
elif idade <= 14:
    print('Infantil')
elif idade <= 19:
    print('Júnior')
elif idade <= 25:
    print('Sênior')
elif idade >= 26:
    print('Master')