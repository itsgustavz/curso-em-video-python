total_maiores = 0
total_homens = 0
total_mulheres_menores20 = 0
while True:
    print('=' *30)
    print('    CADASTRE UMA PESSOA')
    print('=' *30)
    idade = int(input('Idade: '))
    sexo = input('Sexo [M/F]: ').strip().upper()
    print('=' *30)
    if idade > 18:
        total_maiores += 1
    if sexo == 'm':
        total_homens += 1
    if idade < 20 and sexo == 'F':
        total_mulheres_menores20 += 1
    stay = input('Deseja continuar? [S/N] ').strip().upper()
    if stay == 'N':
        break
print('Total de pessoas cadastradas com mais de 18 ANOS: {}'.format(total_maiores))
print('No total temos {} HOMENS cadastrados.'.format(total_homens))
print('Ao todo temos {} MULHERES menores de 20 ANOS cadastradas'.format(total_mulheres_menores20))