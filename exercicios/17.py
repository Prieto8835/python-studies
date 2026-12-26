#Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo retângulo, calcule e mostre o comprimento
#da hipotenusa. Fórmula: raiz quadrada de: co² + ca²

co = float(input('Comprimento do cateto oposto: '))
ca = float(input('Comprimento do cateto adjacente: '))
hipotenusa = (co * co) + (ca * ca)
hipotenusa = hipotenusa **(1/2)
print(f'Comprimento da hipotenusa: {hipotenusa}')

from math import sqrt, pow
co = float(input('Comprimetno do cateto oposto: '))
ca = float(input('Comrpimento do cateto adjacente: '))
hipotenusa = sqrt(pow(co, 2) + pow(ca, 2))
print(f'Comprimento da hipotenusa: {hipotenusa}')
