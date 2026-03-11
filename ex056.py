'''Desenvolva um programa que leia o nome, idade e sexo de 4 pessoas. No final do programa, mostre:
 a média de idade do grupo, qual é o nome do homem mais velho e quantas mulheres têm menos de 20 anos.'''
homem_velho = 0
contador = 0
idade_maior = 0
for i in range(1, 5):
    nome = input('Nome:').strip()
    idade = int(input('Idade: '))
    sexo = input('Sexo [M] [F]: ').upper().strip()

    media += idade / 4 

    if sexo == 'F' and idade < 20:
        contador += 1

    if sexo in 'M':
        homem_velho = nome
        idade_maior = idade

        if idade > idade_maior:
            homem_velho = nome
            idade_maior = idade

print(f'A média das idades do grupo é, {media}')
print(f'O homem mais velho é {homem_velho} com {idade_maior}')
print(f'{contador} mulheres tem menos de 20 anos')
