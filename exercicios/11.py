#Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinta necessária para pintá-la. Sabendo que cada litro de tinta pinta uma área de 2m².
altura = float(input('Digite a altura da parede: '))
largura = float(input('Digite a largura dessa parede: '))
area = altura * largura
print(f'A área dessa parede é {area}m². Sabendo que cada litro pinta 2m², será necessário {area / 2} litros para pintar {area}m²')
