a = float(input('Digite o primeiro termo: '))
r = int(input('Digite a razão: '))
i = 1


# an​=a1​+(n−1)⋅r

while i != 11:
    an = a + (i - 1) * r
    i += 1
print(an)

