import random
import time

print('-=-' *20)
print('Irei pensar em um número de 0 a 5, tente adivinhar!')
print('-=-' *20)
numcomputador = random.randint(0, 5)
numjogador = int(input('Em que número eu pensei? '))
if numjogador == numcomputador:
    print('PARABÉNS, você ganhou!')
else:
    print('Eu sinto muito, você perdeu, eu escolhi o  número {}!'.format(numcomputador))