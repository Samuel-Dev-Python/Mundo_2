c = 0
soma = 0
for i in range(1, 501, 2):
    i += 1
    if i % 3 == 0:
        soma += i
        c += 1
        
print(c)
print(soma)