def soma(a, b):
    s = a + b
    print(s)
    
soma(7, 2)

def titulo(txt):
    print('-' *30)
    print(txt)
    print('-' *30)
    
titulo('CURSO EM VÍDEO')

def contador(* num):
    tam = len(num)
    print(f'Recebi os valores {num} e são ao todo {tam} números.')
    
contador(2, 1, 7)
contador(8, 0)
contador(4, 4, 7, 6, 2)

def dobra(lista):
    pos = 0
    while pos < len(lista):
        lista[pos] *= 2
        pos += 1
        
valores = [7, 2, 5, 0, 4]
dobra(valores)
print(valores)