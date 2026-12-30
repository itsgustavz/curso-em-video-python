cont = 0
mais_velho = 0
mais_novo = 0
nome_velho = ''
nome_novo = ''

while True:
    nome = input('Nome: ')
    idade = int(input('Idade: '))
    continuar = input('Quer continuar? [S/N] ').upper().strip()
    cont += 1

    if cont == 1:
        mais_velho = idade
        mais_novo = idade
        nome_velho = nome
        nome_novo = nome
    else:
        if idade > mais_velho:
            mais_velho = idade
            nome_velho = nome
        if idade < mais_novo:
            mais_novo = idade
            nome_novo = nome

    if continuar == 'N':
        break

print('-=' * 30)
print('Ao todo você cadastrou {} pessoas.'.format(cont))
print('A idade do mais velho foi de {} anos. Idade de {}'.format(mais_velho, nome_velho))
print('A idade do mais novo foi de {} anos. Idade de {}'.format(mais_novo, nome_novo))   