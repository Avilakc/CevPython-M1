
# Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo.
#(import math)
import math

ang =float(input('Informe o angulo que deseja:'))

sen = (math.sin(math.radians(ang)))
cos = (math.cos(math.radians(ang)))
tan = (math.tan(math.radians(ang)))
#print('O Angulo informado foi {} \n O Seno de {} é {} \n O Cosseno de {} é {} \n A Tangente de {} é {}'.format(ang, math.sin(ang), ang, math.cos(ang), ang, math.tan(ang)))

print('O Angulo informado foi {:.2f} \n O Seno é {:.2f} \n O Cosseno é {:.2f} \n A Tangente é {:.2f}'.format(ang, sen, cos, tan))
