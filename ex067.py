i = 0
while True:
    valor = int(input('Quer ver a tabuada de qual valor? '))
    if valor < 0:
        break   
    print('Programa encerrado')

    for i in range(11):
        print(f'{valor} X {i} = {valor * i}') 
