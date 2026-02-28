# Faça um algoritimo que leia o preço de um produto e mostre o seu novo preço com 5% de desconto.
P1 = float(input('Informe o Preço do produto: R$ '))

# print('O preço do produto com 5% de desconto é R$ {:.2f}'.format(P1 * (19/20)))

# print('O preço do produto com 5% de desconto é R$ {:.2f}'.format(P1 * (95/100)))

print('O preço do produto com 5% de desconto é R$ {:.2f}'.format(P1 - (P1 * 5 /100)))