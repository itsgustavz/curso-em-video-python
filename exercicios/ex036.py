
soma_idade = 0
maior_idade_homem = 0
nome_homem_mais_velho = ''
mulheres_menores = 0

for pessoa in range(1, 5):
    print('----- {}ª PESSOA -----'.format(pessoa))
    nome = input('Nome: ')
    idade = int(input('Idade: '))
    sexo = input('Sexo [M/F]: ').strip().upper()
    soma_idade += idade
    if sexo == 'M':
        if idade > maior_idade_homem:
            maior_idade_homem = idade
            nome_homem_mais_velho = nome
    elif sexo == 'F':
        if idade < 20:
            mulheres_menores += 1
media = soma_idade / 4
print('A média de idade do grupo é {:.1f} anos.'.format(media))
print('O homem mais velho é {}.'.format(nome_homem_mais_velho))
print('Existem {} mulheres com menos de 20 anos.'.format(mulheres_menores))
