# Tuplas são imutáveis 
lanche = ('Hambúrguer', 'Suco', 'Pizza', 'Pudim', 'Batata Frita')

#for comida in lanche:
    #print('Eu vou comer {}'.format(comida))
#print('Comi bastante!')
#print(len(lanche))

for pos, comida in enumerate(lanche):
    print('Eu comi {} na posição {}.'.format(comida, pos))