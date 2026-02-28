# Faça um programa que leia 3 números  e informe qual é o número maior e qual é o número menor.

a = float(input('Informe o primeiro número: '))
b = float(input('Informe o segundo número: '))
c = float(input('Informe o terceiro número: '))

n = (a,b,c)

print('Verifiquei que o Maior número é {} e o menor número é {}.'.format(max(n),min(n)))

'''a = float(input('Informe o primeiro número: '))
b = float(input('Informe o segundo número: '))
c = float(input('Informe o terceiro número: '))

menor = a
if b<a and b<c:
    menor = b
if c<a and c<b:
    menor = c

maior = a
if b>a and b>c:
    maior = b
if c>a and c>b:
    maior = c

print('O  menor número é {} e o maior número é {}.'.format(menor,maior)) '''