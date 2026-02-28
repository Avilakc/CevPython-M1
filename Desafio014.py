# Crie um programa que converta a temperatura de Graus Celsius para Greaus Fahrenheit.
# Fórmula: ('x' C * 9/5) + 32 = 'x' F. 'x' É a localização do número

C = float(input('Quantos Graus Celsius deseja converter para Fahrenheit?'))

F = (C * 9/5) + 32

print('{:.2f} Graus Celsius correspondem a {:.2f} Graus Fahrenheit'.format(C,F))

