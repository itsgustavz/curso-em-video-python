num1 = int(input('Digite um número inteiro: '))
num2 = int(input('Digite outro número inteiro: '))
if num1 > num2:
    print('O primeiro valor ({}) é maior'.format(num1))
elif num2 > num1:
    print('O segundo valor ({}) é maior'.format(num2))
else:
    print('Nenhum valor é maior, os dois são iguais.')    