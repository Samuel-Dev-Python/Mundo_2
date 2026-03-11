import datetime
ano = int(input('Digite seu ano de nascimento: '))
idade = datetime.datetime.now().year - ano
if idade > 18:
    saldo = idade - 18
    print('Você ja passou da hora de fazer o alistamento!')
    print(f'Seu alistamento deveria ter sido feito a {saldo} ano')
elif idade < 18:
    saldo = 18 - idade
    print(f'Ainda faltam {saldo} anos para se alistar')
elif idade == 18:
    print('Já está na hora de você fazer o alistamento!')
    
