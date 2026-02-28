# Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo retângulo, calcule e mostre o comprimento da hipotenusa.
#(import math)

#Teorema de Pitagoras: Cateto Oposto ao quadrado + Cateto Adjacente ao quadrado (CO² + CA²) = Raiz de COA = Hipotenusa. Exemplo: (3² + 5²) = (9 + 25) = 34 **(1/2) = 5.83 (Hipotenusa).

import math

CO = float(input('Informe o Comprimento do Cateto Oposto:' ))

CA = float(input('Informe o Comprimento do Cateto Adjacente: '))

#HI = (CO ** 2 + CA ** 2) **(1/2)

#print('A Hipotenusa vai medir {:.2f}'.format(HI)) 
print('A hipotenusa vai medir {:.2f}'.format(math.hypot(CO,CA)))