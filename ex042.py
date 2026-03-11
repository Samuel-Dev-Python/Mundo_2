a = float(input('Digite o valor do lado: '))
b = float(input('Digite o valor do lado: '))
c = float(input('Digite o valor do lado: '))

if a < b + c and b < a + c and c < a + b:
    print('Os lados formam um triângulo')
    if a == b == c:
        print('O triângulo é Equilátero')
    elif a != b and b != c and c != a:
        print('O triângulo é Escaleno')
    else:
       print('O triângulo é Isósceles')
else:
    print('Os lados não formam um triângulo')
