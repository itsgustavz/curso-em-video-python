import math
co = float(input('Comprimento do cateto oposto: '))
ca = float(input('Comprimento do cateto adjacente: '))
hip = math.hypot(co, ca)
print(f'A hipotenusa vai medir {math.hypot(hip)}')