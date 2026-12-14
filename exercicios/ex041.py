while True:
    n = int(input('Quer ver a tabuada de qual número? '))
    if n < 0:
        break
    print('-' *30)
    for i in range(1, 11):
        print('{} x {} = {}'.format(n, i, n*i))
    print('-' *30)
print('Programa tabuada encerrado, volte novamente mais tarde.')