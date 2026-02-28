# Um professor quer sortear um dos seus quatro alunos para apagar o quadro. Faça um programa que ajude ele, lendo o nome deles e escrevendo o nome do escolhido. "De forma aleatoria"
#(import random)

import random

A1 = input('Informe o Nome do primeiro Aluno:')
A2 = input('Informe o Nome do Segundo Aluno:')
A3 = input('Informe o Nome do Terceiro Aluno:')
A4 = input('Informe o Nome do Quarto Aluno:')

R1 = [A1,A2,A3,A4]

print('O aluno {} foi sorteado a apagar o quadro!'.format(random.choice(R1)))