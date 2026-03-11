nota1 = float(input('Digite a nota: '))
nota2 = float(input('Digite a nota: '))
media = (nota1 + nota2) / 2

if media <= 5.0:
    print('Reprovado')
elif 7 > media >= 5:
    print('Recuperação')
else:
    print('Aprovado')
