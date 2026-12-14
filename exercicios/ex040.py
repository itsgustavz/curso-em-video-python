n = s = cont = ninv = 0

while True:
    n = int(input('Digite um valor (999 p/ parar): '))
    s += n
    cont += 1
    if n == 999:
        break
print('A soma dos {} valores foi {}.'.format(cont, s))