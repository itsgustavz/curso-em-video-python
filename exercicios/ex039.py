
num1 = int(input('Primeiro valor: '))
num2 = int(input('Segundo valor: '))

opcao = 0

while opcao != 5:
    print(''' 
    [ 1 ] Somar
    [ 2 ] Multiplicar
    [ 3 ] Maior
    [ 4 ] Novos números
    [ 5 ] Sair do programa
    ''')

    opcao = int(input('Qual é sua opção? '))

    if opcao == 1:
        soma = num1 + num2
        print('A soma entre {} e {} é {}.'.format(num1, num2, soma))

    elif opcao == 2:
        multiplicacao = num1 * num2
        print('A multiplicação entre {} e {} é {}.'.format(num1, num2, multiplicacao))

    elif opcao == 3:
        if num1 > num2:
            maior = num1
        elif num2 > num1:
            maior = num2
        else:
            maior = 'Os dois números são iguais.'

        print('O maior número é {}.'.format(maior))

    elif opcao == 4:
        print('Informe os novos números:')
        num1 = int(input('Primeiro valor: '))
        num2 = int(input('Segundo valor: '))

    elif opcao == 5:
        print('Finalizando o programa...')

    else:
        print('Opção inválida! Tente novamente.')

print('Fim do programa!')