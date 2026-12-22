valores = []
pares = []
impares = []

while True:
    num = int(input('Digite um valor: '))
    valores.append(num)
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)
        
    continuar = input('Quer continuar? [S/N] ')
    if continuar in 'Nn':
        break
print('=' * 30)
print('A lista completa é {}'.format(valores))
print('A lista de pares é {}'.format(pares))
print('A lista de ímpares é {}'.format(impares))