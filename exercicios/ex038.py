import random
computador = random.randint(0, 10)
tentativa = 0
palpite = 0
while palpite != computador:
    tentativa += 1
    palpite = int(input('Qual é seu palpite? '))
    if palpite != computador:
        print('Errou! Tente novamente.')
print('Parabéns, eu pensei no número {} e você acertou em {} tentativas.'.format(computador, tentativa))    