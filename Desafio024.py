# Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome "SANTO".
# strip() Remove os espaços


c1 = str(input('Informe o nome de sua cidade: ')).strip()

print('A cidade informada foi {}'.format(c1.title()))

print('A Cidade tem o resultado {} para a aparição de Santo no nome'.format(c1[:5].upper() == "SANTO"))
#print('A Cidade tem o resultado {} para a aparição de Santo no nome'.format('SANTO' in c1.upper()))