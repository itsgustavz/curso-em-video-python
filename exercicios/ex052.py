valores = []
while True:
    valores.append(int(input('Digite um valor: ')))
    continuar = input('Deseja continuar? [S/N] ')
    if continuar in 'Nn':
        break
print('=' *30)
print('Você digitou {} valores.'.format(len(valores)))
valores.sort(reverse=True)
print('Os valores em ordem descrescente são {} '.format(valores))
if 5 in valores:
    print('O valor 5 está na lista!')
else:
    print('O valor 5 não está na lista!')