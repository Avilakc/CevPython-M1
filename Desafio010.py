# Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar. 
# Considere Dolar = 6.0

Cash = float(input('Informe quantos Reais você deseja converter para dolar: R$'))

print('{} Reais convertidos para Dolar são U$ {:.2f} !'.format(Cash, Cash / 3.27))