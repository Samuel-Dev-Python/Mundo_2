casa = float(input('Digite o valor da casa: R$'))
salario = float(input('Digite o seu salário: R$'))
anos = int(input('Em quantos anos serão pagos a casa: '))
prestacao = casa / (anos * 12)

if prestacao <= salario * (30 / 100):
    print('O empréstimo foi aceito!')
else:
    print('O empréstimo foi negado!')
