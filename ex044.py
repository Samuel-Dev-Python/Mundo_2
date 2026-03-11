preco = float(input('Digite o valor do produto: R$'))
pagamento = int(input("""
[1] à vista/cheque: 10% de desconto
[2] à vista no cartão: 5% de desconto
[3] em até 2x no cartão: preço formal 
[4] 3x ou mais no cartão: 20% de juros
"""))
if pagamento == 1:
    desconto = preco - (preco * 10) / 100
    print(f'O produto a vista ou no cheque vai custar: R${desconto:.2f}')
elif pagamento == 2:
    desconto = preco - (preco * 5) / 100
    print(f'O produto à vista no cartão vai custar: R${desconto:.2f}')
elif pagamento == 3:
    print(f'O produto parcelado 2x vai custar: R${preco / 2:.2f}')
elif pagamento == 4:
    juros = preco + (preco * 20) / 100
    parcelas = int(input('Quantas parcelas: '))
    print(f'O produto parcelado {parcelas}x no cartão vai custar: R${juros / parcelas:.2f}')
else:
    print('EScolha uma das opções validas!')
