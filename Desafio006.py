# Crie um algoritimo que leia um número e mostre o seu dobro, triplo e raiz quadrada.

N = int(input('Me informe um número:'))

print('Certo! O número informado foi {}. \n O Dobro deste número é {}. \n O triplo deste número é {}. \n A raiz quadrada deste número é {:.2f}'.format(N, N * 2, N * 3, N **(1/2)))