# Crie um programa que leia um número de 0 a 9999 e mostre na tela cada um dos digitos separados.
# Exemplo: Digite um número : 1834
# unidade: 4
# dezena: 3
# centena: 8
# milhar: 1

n1 = int(input('Informe um número de 0 a 9999: '))
u = n1 // 1 % 10
d = n1 // 10 % 10
c = n1 // 100 % 10
m = n1// 1000 % 10

print('O número informado foi {}'.format(n1))

print('O número informado possui {} Unidades'.format(u))

print('O número informado possui {} dezenas'.format(d))

print('O número informado possui {} centenas'.format(c))

print('O número informado possui {} milhares'.format(m))