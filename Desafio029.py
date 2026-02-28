 # Escreva um programa que leia a velocidade de um carro. 
#Se ele ultrapassar 80km/h, mostre uma mensagem dizendo que ele foi multado.
#A multa vai custar 7 Reais por cada km acima do limite.

km = int(input('qual é a velocidade do seu carro? '))

if km >= 81:
    print('Você foi multado por excesso de velocidade! A multa vai custar R${:.2f}.'.format((km - 80) * 7))
else:
    print('Certo! Você está dentro do limite da via.')