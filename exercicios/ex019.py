valor_casa = float(input('Digite o valor da casa: R$'))
salario = float(input('Digite o seu salário em reais: R$'))
anos = int(input('Em quantos anos você pagará o empréstimo: '))
prestacao = valor_casa / (anos * 12)
minimo = salario * (30 / 100)
print('Para pagar uma casa de R${:.2f} em {} anos, a prestação será de {:.2f}.'.format(valor_casa, anos, prestacao))
if prestacao <= minimo:
    print('Empréstimo pode ser CONDEDIDO!')
else:
    print('Empréstimo NÃO pode ser C0NCEDIDO')
    