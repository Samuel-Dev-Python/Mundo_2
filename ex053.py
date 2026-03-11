frase = input('Digite uma frase: ').upper().strip().split()
frase_editada = ''.join(frase)
frase_revertida = ''.join(reversed(frase_editada))


if frase_editada == frase_revertida:
    print(f'A frase que você digitou "{frase_editada}" é um Palindromo: {frase_revertida}')
else: 
    print(f'A frase que você digitou "{frase_editada}" não é um Palindromo: {frase_revertida}')

print(frase_editada)

