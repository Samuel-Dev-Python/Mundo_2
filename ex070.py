i = contador = total = mais_barato =  0
produto_barato = ''
while True:
    nome = input('Nome do produto: ').strip()
    valor = float(input('Valor R$'))

    resp = ' '
    while resp not in 'SN':
        resp = input('Deseja adicionar mais produtos [S] [N]').upper().strip()[0]

    total += valor
    i += 1
    
    if i == 1:
        mais_barato = valor
        produto_barato = nome
    else:
        if valor < mais_barato:
            mais_barato = valor
            produto_barato = nome
    if valor >= 1000:
        contador += 1

    if resp == 'N':
        break

print(f'O valor da compra é R${total:.2f}')
print(f'{contador} produtos custam mais de R$1000.00')
print(f'O nome do produto mais barato é {produto_barato}')
