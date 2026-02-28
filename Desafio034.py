# Escreva um programa que pergunte o salário de funcionário e calcule o valor do seu aumento.
# Para salários superiores a R$ 1250.00 calcule um aumento de 10%.
# Para salários inferiores calcule um aumento de 15%.

s = float(input('Vamos calcular o aumento do seu salário! Informe, quanto você ganha no mês? '))

if s >= 1250.00:
    print('Você recebeu um aumento de 10%! O Seu salário de R$ {} foi para R$ {}.'.format(s, s + s * 0.10))
else:
    print('Você recebeu um aumento de 15%! O Seu salário de R$ {} foi para R$ {}.'.format(s, s + s * 0.15))