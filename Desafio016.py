# Crie um programa que leia um número Real qualquer, pelo teclado e mostre na tela a sua porção inteira.
# Exemplo: Digite um número: 6.127
# O número 6.127 tem a parte inteira igual a 6.
# Utilize a biblioteca math. (Import Math) (https://docs.python.org/pt-br/3.13/library/math.html)
# (from math import trunc), (from math import floor)
'''import math

num = float(input('Informe um Valor: '))

print('O número informado foi {} \n A porção inteira deste número é {}'.format(num, math.floor(num)))'''

#Respostas: (math.trunc), (math.floor)

 #Programa Feito com funcionalidades do python
num = float(input('Informe um Valor: '))

print('O valor informado foi {} \n A sua porção inteira é: {}'.format(num, int(num)))