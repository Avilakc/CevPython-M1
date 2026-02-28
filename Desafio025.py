
#Crie um programa que leia o nome de uma pessoa e diga se ela tem "Silva" no nome.

n = str(input('Informe o seu nome completo:')).strip()

print('O nome informado foi {}'.format(n.title()))

print('Seu nome tem Silva? {}'.format('SILVA' in n.upper()))