preco = float(input('Digite o preço total dos produtos comprados: '))
print('''FORMAS DE PAGAMENTO
[ 1 ] À VISTA DINHEIRO / CHEQUE
[ 2 ] À VISTA CARTÃO
[ 3 ] 2x NO CARTÃO
[ 4 ] 3x OU MAIS NO CARTÃO''')
opcao = int(input('Escolha uma das opções acima: '))
if opcao == 1:
    total = preco - (preco * 10 / 100)
    print('Sua compra de R${:.2f} irá custar R${:.2f} no final.'.format(preco, total))
elif opcao == 2:
    total = preco - (preco * 5 / 100)
    print('Sua compra de R${:.2f} irá custar R${:.2f} no final.'.format(preco, total))
elif opcao == 3:
    total = preco
    numparc = 2
    print('Sua compra custará apenas R${:.2f} parcelado em 2x SEM JUROS com cada parcela custando R${}.'.format(preco, numparc))
elif opcao == 4:
    total = preco + (preco * 20 / 100)  
    numparc = int(input('Quantas parcelas: '))
    totalparc = total / numparc
    print('Sua compra de R${:.2f} irá custar R${:.2f} parcelado em {}x de R${}.'.format(preco, total, numparc, totalparc))
else:
    print('Opção inválida, tente novamente.')
    