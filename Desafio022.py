# Crie um programa que leia o nome completo de uma pessoa e mostre:
# O nome com todos caracteres em letras maiúsculas
# O nome com todos caracteres em letras minúsculas
# Quantas letras tem ao todo(sem considerar os espaços)
# Quantas letras tem o primeiro nome.

nome = str(input('Digite o Seu Nome Completo: ')).strip()

print('Seu nome com todas as letras em maiúsculo fica: {}'.format(nome.upper()))
print('Seu nome com todas as letras em minúsculo fica: {}'.format(nome.lower()))
print('Seu nome tem {} letras ao todo.'.format(len(nome) - nome.count(' ')))
print('Seu primeiro nome tem {} letras'.format(nome.find(' ')))
#n1 = nome.split()
#print('Seu primeiro nome é {} e ele tem {} letas'.format(n1[0], len(n1[0])))
#print('Seu primeiro nome tem {} ao todo'.format(len(n1[0])))

#len(nome) Conta quantos caracteres tem ao todo

# strip() Remove os espaços