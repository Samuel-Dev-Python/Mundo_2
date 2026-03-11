termos = int(input('Digite quantos termos quer mostrar: '))

primeiro_termo = 0
segundo_termo = 1
contador = 3
terceiro_termo = 0

print(primeiro_termo, segundo_termo, end=' ')

while contador <= termos:
    terceiro_termo = primeiro_termo + segundo_termo

    print(terceiro_termo, end=' ')
    
    primeiro_termo = segundo_termo
    segundo_termo = terceiro_termo
    contador += 1
    