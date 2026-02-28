# Escreva um programa que pergunte a quantidade de KM percorridos por um carro alugado e a quantidade de dias percorridos por quais ele foi alugado.
# Calcule o preço a pagar, sabendo que o carro custa 60 reais por dia e 0.15 centavos por KM rodado.

D = int(input('Quantos dias você ficou com o carro alugado? '))
KM = float(input('Quantos KM você rodou com o carro?'))

#S = D * 60 + KM * 0.15

print('O total a pagar é de R$ {:.2f}'.format(D * 60 + KM * 0.15))