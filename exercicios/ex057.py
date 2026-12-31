import time

def contador(inicio, fim, passo):
    print(f'Contagem de {inicio} até {fim} de {passo} em {passo}')
    time.sleep(3)
    
    if inicio < fim:
        cont = inicio
        while cont <= fim:
            print(f'{cont}')
            time.sleep(0.5)
            cont += passo
        print('FIM')
    else:
        cont = inicio
        while cont >= fim:
            print(f'{cont} ')
            time.sleep(0.5)
            cont -= passo
        print('FIM')
        
contador(1, 10, 1)
contador(10, 0, 2)
print('Agora é sua vez de personalizar a contagem!')
i = int(input('Início: '))
f = int(input('Fim: '))
p = int(input('Passo: '))
contador(i, f, p)