n1 = float(input('Digite uma nota: '))
n2 = float(input('Digite outra nota: '))
m = (n1 + n2)/ 2
if m >= 7 :
    print('PARABÉNS, sua média foi {} e ela está boa.'.format(m))
else:
    print('Sua média foi {} e ela não está tão boa.'.format(m))