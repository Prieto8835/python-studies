#Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente dese ângulo

import math
angulo = float(input('Escreva o ângulo: '))
radianos = math.radians(angulo)
print(f'Seu seno é {math.sin(radianos):.2f}')
print(f'Seu cosseno é {math.cos(radianos):.2f}')
print(f'Sua tangente é {math.tan(radianos):.2f}')
