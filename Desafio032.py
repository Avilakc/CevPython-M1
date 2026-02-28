# Faça um programa que leia um ano qualquer e mostre se ele é bissexto.
from datetime import date 
ano = int(input('QUal ano que deseja analisar? Caso deseje analisar o ano atual, Digite 0: '))

if ano == 0:
    ano = date.today().year

if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print('Verifiquei que o ano {}, é Bissexto!'.format(ano))

else: 
    print('Verifiquei que o ano {}, não é Bissexto. É um ano normal.'.format(ano))