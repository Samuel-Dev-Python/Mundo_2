a = float(input('Digite o primeiro termo: '))
r = int(input('Digite a razão: '))

for i in range(1, 11):
    # an​=a1​+(n−1)⋅r
    an = a + (i - 1) * r
    i += 1
print(an)
