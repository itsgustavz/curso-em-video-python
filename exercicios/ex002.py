# Faça um programa que leia a parte inteira de um número não inteiro
import math
num = float(input('Digite um valor: '))
print(f"O valor digitado foi {num} e a sua porção inteira é {math.trunc(num)}")