import random
vitorias = 0

print('=-' *30)
print('VAMOS JOGAR PAR OU ÍMPAR')
print('=-' *30)

while True:
    computador = random.randint(0, 11)
    jogador = int(input('Digite um valor de 0 a 10: '))
    escolha = str(input('Par ou Ímpar? [P/I]: ')).strip().upper()
    total = jogador + computador
    par = total % 2 == 0
    if escolha == 'P' and par:
        print('O total foi {}. Deu PAR, você VENCEU!'.format(total))
        vitorias += 1
    elif escolha == 'P' and not par:
        print('O total foi {}. Deu ÍMPAR, você PERDEU!'.format(total))
        break
    elif escolha == 'I' and not par:
        print('O total foi {}. Deu ÍMPAR, você VENCEU!'.format(total))
    elif escolha == 'I' and par:
        print('O total foi {}. Deu PAR, você PERDEU!'.format(total))
print('')
print('Fim de jogo. Sua sequência de vitórias foi {} vitórias.'.format(vitorias))