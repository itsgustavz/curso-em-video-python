import random
import time
computador = random.randint(0, 5)
print('-=-' *20)
print('Pensei em um número de 0 a 5.')
jogador = int(input('Qual número eu pensei? '))
print('PROCESSANDO...')
time.sleep(2)
if computador == jogador:
    print('PARABÉNS, VOCÊ VENCEU!')
elif jogador >5:
    print ('Número inválido, escolha um número de 0 a 5!')    
else:
    print('HAHAHA, VOCÊ PERDEU! EU ESCOLHI O NÚMERO {}'.format(computador))