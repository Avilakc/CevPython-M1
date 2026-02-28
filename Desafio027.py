# Faça um programa que leia o nome completo de uma pessoa e mostre em seguida o primeiro e o último nome separadamente.
# Exemplo: Ana Maria de Souza
# Primeiro nome: Ana
# Último nome: Souza

n = str(input('Digite o seu nome completo: ')).strip()
n1 = n.split()
print('Seu nome completo é {}'.format(n.title()))
print('Seu primeiro nome é {}'.format(n1[0]))
print('Seu último nome é {}'.format(n1[len(n1)-1]))