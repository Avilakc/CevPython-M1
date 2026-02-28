# Escreva um programa que faça o computador 'pensar' em um número inteiro de 0 a 5 e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador.
# O programa deverá escrever na tela se o usuário venceu ou perdeu.

from random import randint
print('-=-' * 30)
print('Vou pensar em um número de 0 a 5! Você acha que consegue advinhar qual número eu pensei?')
print('-=-'* 30)
a = int(input('Então vamos lá! Tente advinhar, em qual número eu pensei? '))

n = randint(0,5)

if a == n:
    print('Muito bem! O número que eu pensei realmente foi {}. Parábens!'.format(n))
else:
    print('O número que você informou foi {}, mas o número que eu pensei foi {}. Você Errou!'.format(a,n))