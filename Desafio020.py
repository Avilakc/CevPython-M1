# Um professor quer sortear a ordem de apresentação de trabalhos dos seus 4 alunos. Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada.
#(import random)
import random
A1 = str(input('Informe o nome do Primeiro Aluno: '))
A2 = str(input('Informe o nome do Segundo Aluno: '))
A3 = str(input('Informe o nome do Terceiro Aluno: '))
A4 = str(input('Informe o nome do Quarto Aluno: '))

L1 = [A1,A2,A3,A4]
random.shuffle(L1)

print('Os alunos foram sorteados na segunte ordem:')
print(L1)


#print('Os Alunos foram sorteados na seguinte ordem a apresentar o trabalho: \n {}'.format(random.sample((A1, A2, A3, A4), 4)))


#import random

#A = str(input('Informe o nome do Primeiro Aluno: '))
#X = str(input('Informe o nome do Segundo Aluno: '))
#Y = str(input('Informe o nome do Terceiro Aluno: '))
#Z= str(input('Informe o nome do Quarto Aluno: '))

#print('Os Alunos foram sorteador na seguinte ordem a apresentar o trabalho: {}'.format(random.sample((A, X, Y, Z), 4)))