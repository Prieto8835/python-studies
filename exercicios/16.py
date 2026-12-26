#Crie um programa que leia um número real qualquer pelo teclado e mostre na tela a sua porção inteira
#Exemplo: digite um número 6.127 o número 6.127 tem a parte inteira 6

from math import trunc
x = float(input('Digite um número: '))
print(f'Número digitado foi {x} e sua porção inteira é {trunc(x)}')

print(f'Número digitado foi {x} e sua porção inteira é {int(x)}')
