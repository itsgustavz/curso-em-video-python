total_compra = 0
maior_que_mil = 0
mais_barato = float('inf')
produto_barato = ''
print('=' * 30)
print('SUPERMERCADO DO GUSTAVO')
print('=' * 30)
while True:
    produto = input('Nome do produto: ').strip()
    preco = float(input('Preço: R$ '))
    
    total_compra += preco
    
    if preco > 1000:
        maior_que_mil += 1
    
    if preco < mais_barato:
        mais_barato = preco
        produto_barato = produto
    
    continuar = input('Deseja continuar? [S/N] ').upper().strip()
    print('')
    
    if continuar == 'N':
        break

print('O total da sua compra foi R$ {:.2f}.'.format(total_compra))
print('Temos {} produtos acima de R$ 1000.'.format(maior_que_mil))
print('O produto mais barato é {} que custa R$ {:.2f}.'.format(produto_barato, mais_barato))