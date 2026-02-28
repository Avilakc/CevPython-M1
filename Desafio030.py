# Crie um programa que leia um número inteiro e Mostre na tela se ele é par ou ímpar.

i = int(input('Informe um número inteiro: '))

if i % 2 == 0:
    print('O número informado foi {}. Verifiquei que este número é PAR'.format(i))
else:
    print('O número informado foi {}. Verifiquei que este número é ÍMPAR.'.format(i))