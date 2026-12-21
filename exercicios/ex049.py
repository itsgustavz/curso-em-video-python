listanum = []
maior = 0
menor = 0
for c in range(0, 5):
    listanum.append(int(input('Digite um valor para a posição {}: '.format(c))))
    if c == 0:
        maior = menor = listanum[c]
    else:
        if listanum[c] > maior:
            maior = listanum[c]
        if listanum[c] < menor:
            menor = listanum[c]
print('Você digitou os valores {}'.format(listanum))
print('O menor valor digitado foi {}. '.format(menor))    
print('O maior valor digitado foi {}. '.format(maior))