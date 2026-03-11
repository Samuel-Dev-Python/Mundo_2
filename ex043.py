peso = float(input('Digite seu peso em KG: '))
altura = float(input('Digite sua altura em metros: '))
imc = peso / (altura * altura)
print(f'{imc:.2f}')
if imc <= 18.5:
    print('Abaixo do pesso!')
elif 18.5 < imc <= 25:
    print('Peso ideal!')
elif 25 < imc <= 30:
    print('Sobrepeso!')
elif 30 < imc <= 40:
    print('Obesidade!')
else:
    print('Obesidade Mórbida!')
