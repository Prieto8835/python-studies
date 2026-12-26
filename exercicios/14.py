#Escreva um programa que converta uma temperatura digitada de °C para °F

celsius = float(input('Escreva a temperatura em graus celsius: '))
fahrenheit = (celsius *9/5) + 32
print(f'Convertida {celsius}°C para Fahrenheit fica {fahrenheit}°F')
