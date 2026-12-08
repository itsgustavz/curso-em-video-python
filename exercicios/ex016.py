distancia = float(input('Qual é a distância da sua viagem: '))
trechopeq = distancia * 0.5
trecholong = distancia * 0.45
if distancia <= 200:
    print('Sua viagem irá custar {:.2f} reais.'.format(trechopeq))
else:
    print('Sua viagem irá custar {:.2f} reais.'.format(trecholong))
    