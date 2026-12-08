velcarro = float(input('Digite a velocidade atual de um carro na rodovia: '))
multa = (velcarro - 80) * 7
if velcarro >80:
    print('Você está acima do limite de velocidade, você será multado em {:.2f} reais'.format(multa))
else:
    print('Você não será multado, muito bem!')