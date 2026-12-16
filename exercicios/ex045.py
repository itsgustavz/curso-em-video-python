valor = int(input('Qual valor deseja sacar? R$'))
cedula = 50
while True:
    quantidade = valor // cedula
    valor = valor % cedula

    if quantidade > 0:
        print('{} cédulas de R${}'.format(quantidade, cedula))
    if cedula == 50:
        cedula = 20
    elif cedula == 20:
        cedula = 10
    elif cedula == 10:
        cedula = 1
    if valor == 0:
        break
