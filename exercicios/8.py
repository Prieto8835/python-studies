#Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros.

metros = float(input('Escreva seu valor em metros: '))
print(f'{metros} metros convertidos para cm fica: {metros * 100:.2f} cm')
print(f'{metros} metros convertidos para mm fica: {metros * 1000:.2f} mm')
