valores = list()
for cont in range(0, 4):
    valores.append(int(input('Digite um valor: ')))

for p, v in enumerate(valores):
    print('Na posição {} encontrei o valor {}'.format(p, v))
print('Fim da lista!')