import time
print('Digite três valores diferentes para fazer a verificação.')
time.sleep(2)
a = int(input('Primeiro valor: '))
b = int(input('Segundo valor: '))
c = int(input('Terceiro valor: '))

if a<b and a<c:
    menor = a
if b<a and b<c:
    menor = b
if c<a and c<b:
    menor = c
    
if a>b and a>c:
    maior = a
if b>a and b>c:
    maior = b
if c>a and c>b:
    maior = c

print('O menor valor digitado foi o número {}'.format(menor))
print('O maior valor digitado foi o número {}'.format(maior))