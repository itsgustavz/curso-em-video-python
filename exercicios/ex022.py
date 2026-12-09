import datetime
anonascimento = int(input('Digite o ano do seu nascimento: '))
atual = datetime.datetime.now().year
idade = atual - anonascimento
if idade == 18:
    print('Você já tem {} anos e deve se alistar agora.'.format(idade))
elif idade < 18:
    saldo = 18 - idade
    ano = atual + saldo
    print('Você ainda tem {} anos, ainda faltam {} anos para o alistamento.'.format(idade, saldo))
    print('Você deverá se alistar somente em {}.'.format(ano))
elif idade > 18:
    saldo = idade - 18
    ano = atual - saldo
    print('Você já tem {} anos, você deveria se alistar há {} anos.'.format(idade, saldo))  
    print('Você deveria ter se alistado em {}.'.format(ano))