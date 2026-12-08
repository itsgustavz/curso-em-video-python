ano = int(input('Escolha um ano para saber se ele é bissexto ou não: '))
if ano % 4 == 0 and ano % 100 or ano % 400 == 0:
    print('O ano {} é BISSEXTO!'.format(ano))
else:
    print('O ano {} NÃO É BISSEXTO'.format(ano))