cont_idade = cont_homens = cont_mulher = 0

while True:
    idade = int(input('Idade: '))
    sexo = str(input('Sexo [M] [F]')).upper().strip()[0]
    print('=' * 13)
    parar = str(input('Deseja continuar [S] [N]')).upper().strip()[0]
    
    if idade >= 18:
        cont_idade += 1
    elif sexo == 'M':
        cont_homens += 1
    elif sexo == 'F' and idade <= 20:
        cont_mulher += 1

    if parar == 'N':
        break

print(f'''{cont_idade} tem mais de 18 anos
{cont_homens} homens foram cadastrados
{cont_mulher} mulheres tem menos de 20 anos''')
