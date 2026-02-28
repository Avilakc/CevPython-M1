# Desenvolva um programa que leia o comprimento de três retas e  diga ao usuário se elas podem ou não formar um triângulo.
# l1 + l2 > l3, l1 + l3 > l2, l2 + l3 > l1

l1  = float(input('Informe o comprimento da primeira reta: ')) 
l2 = float(input('Informe o comprimento da segunda reta: '))
l3 = float(input('Informe o comprimento da terceira reta: '))

if l1 + l2 > l3 and l1 + l3 > l2 and l2 + l3 > l1:
    print('Verifiquei que as 3 retas informadas podem formar um triângulo!')
else: 
    print('Verifiquei que as 3 retas informadas, não podem formar um triângulo!')