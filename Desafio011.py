# Faça um programa que leia a largura e altura de uma parede em metros, e calcule a sua área e a quantidade de tinta necessária para pintá-la, 
# sabendo que cada litro de tinta, pinta uma área de 2 metreos quadrados.

# Metro quadrado é a Largura X Altura de uma área. Exemplo: Uma parede tem 3 metros de altura e 5 metros de Largura, A parede tem 15 metros quadrados 15m²

largura = float(input('Informe a largura da parede que deseja pintar:'))
altura = float(input('Informe a altura da parede que deseja pintar:'))

#area = largura * altura
#tinta = area / 2

#print('A sua parede tem {} M² (Metros qudrados) e será necessário {} Litros de tinta!'.format(area, tinta))

print('A sua parede tem {} M² (Metros qudrados) e será necessário {} Litros de tinta!'.format(largura * altura, largura * altura / 2))