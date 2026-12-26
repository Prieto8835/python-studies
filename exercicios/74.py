#Crie um programa que vai gerar cinco números aleatórios e colocar em uma tupla. Depois disso, mostre a listagem de números gerados e também indique o menor e o maior valor que estão na tupla. 

maior = menor = 0
from random import randint
tupla = (randint(0,10), randint(0,10), randint(0,10), randint(0,10), randint(0,10))
for pos, valor in enumerate(tupla):
    if pos == 0:
        maior = menor = valor
    else:
        if valor > maior:
            maior = valor
        if valor < menor:
            menor = valor

print(f'Números gerados: {tupla}')
print(f'Menor valor {menor} \nMaior valor {maior}')

print(f'O maior valor sorteado foi {max(tupla)} ')
print(f'O menor valor sorteado foi {min(tupla)} ')
