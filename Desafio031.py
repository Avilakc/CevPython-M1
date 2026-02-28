#Desenvolva um programa que pergunte a distancia de uma viagem em KM.
#Calcule o preço da passagem, cobrando 0,50 por km para viagens de até 200km e 0.45 para viagens mais longas.

v = float(input('Quantos KM de distancia a sua viagem vai ter?'))

if  v<= 200:
    print('SUa viagem de {}Km, custará R$ {}'.format(v,v * 0.50))
else:
    print('SUa viagem de {}Km, custará R$ {}'.format(v, v * 0.45))