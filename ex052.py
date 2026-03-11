num = int(input('Digite um número: '))
tot = 0
for i in range(1, num + 1):

    if num % i == 0:
        tot += 1  
    else:
        print(i, end=' ')    
print(f'\nO número foi divisivel {tot} vezes')       
if tot == 2:
    print('Número é primo')
else:
    print('Ele náo é primo')
