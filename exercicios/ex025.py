import time 

print('=' *40)
print('CALCULADORA DE IMC')
print('=' *40)

print('''TABELA PARA VERIFICAÇÃO: 
IMC abaixo de 18,5: Abaixo do Peso
Entre 18,5 e 25: Peso Ideal
25 até 30: Sobrepeso
30 até 40: Obesidade
Acima de 40: Obesidade Mórbida''')
print('=' *40)
peso = float(input('Digite o seu peso (kg): '))
altura = float(input('Digite sua altura (m): '))
imc = peso / (altura)**2
print('PROCESSANDO...')
time.sleep(1)
if imc < 18.5:
    print('Seu IMC está em {:.2f} e você está ABAIXO DO PESO.'.format(imc))
elif imc >= 18.5 and imc <25:
    print('Seu IMC está em {:.2f} e você está no PESO IDEAL.'.format(imc)) 
elif imc >= 25 and imc < 30:
    print('Seu IMC está em {:.2f} e você está SOBREPESO.'.format(imc))  
elif imc >= 30 and imc < 40:
    print('Seu IMC está em {:.2f} e você está em estado de OBESIDADE.'.format(imc))
else:
    print('Seu IMC está em {:.2f} e você está em estado de OBESIDADE MÓRBIDA.'.format(imc))
