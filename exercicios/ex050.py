valores = list()
while True:
    valor = int(input('Digite um valor: '))
    if valores not in valores:
        valores.append(valor)
    print('Valor adicionado com sucesso...')
    continuar = input('Quer continuar? [S/N] ').upper().strip()
    if continuar == 'N':
        break
print('Você digitou os valores: {}'.format(valores))