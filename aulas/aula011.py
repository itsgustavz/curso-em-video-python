nome = str(input('Digite o seu nome: '))
if nome == 'Gustavo':
    print('Que nome bonito!')
elif nome in ('Ana Paula Paulo João'):
    print('O seu nome é bem popular no Brasil.')
elif nome == 'Pedro' or nome == 'Maria':
    print('Seu nome é bem comum.')
else:
    print('É um nome ok.')
print('Tenha um bom dia, {}!'.format(nome))