n1 = float(input('Digite sua nota na p1: '))
n2 = float(input('Digite sua nota na p2: '))
media = (n1 + n2) / 2
if media < 5:
    print('A sua média foi {:.2f} e você foi REPROVADO!'.format(media))
elif media >= 5 and media < 7:
    print('A sua média foi {:.2f} e você está de RECUPERAÇÃO!'.format(media))
else:
    print('A sua média foi {:.2f} e você foi APROVADO!'.format(media))  