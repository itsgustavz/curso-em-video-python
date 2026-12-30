pares = []
impares = []

for i in range (1, 8):
    valor = int(input('Digite o {}o valor: '.format(i)))
    if valor % 2 == 0:
        pares.append(valor)
    else:
        impares.append(valor)

pares.sort()
impares.sort()

print('Os valores pares digitados foram: {}'.format(pares))
print('Os valores ímpares digitados foram: {}'.format(impares))        