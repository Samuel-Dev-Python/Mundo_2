soma_par = 0
for i in range(1, 7):
    num = int(input('Digite um número: '))
    i += 1
    if num % 2 == 0: 
        soma_par += num
print(soma_par)
