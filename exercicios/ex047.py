import random

numeros = random.randint(0, 9), random.randint(0, 9), random.randint(0, 9), random.randint(0, 9)
print('Eu sorteei os valores {}'.format(numeros))
print('O maior valor sorteado foi o {}'.format(max(numeros)))
print('O menor valor sorteado foi o {}'.format(min(numeros)))