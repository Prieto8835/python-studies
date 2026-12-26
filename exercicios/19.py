#Um professor quer sortear um dos seus quatro alunos para apagar o quadro. Faça um programa que ajude ele, lendo o nome delas e escrevendo
#o nome do escolhido

import random
primeiro = input('1° nome: ')
segundo = input('2° nome: ')
terceiro = input('3° nome: ')
quarto = input('4° nome: ')
lista= [primeiro, segundo, terceiro, quarto]
print(f'O nome sorteado foi {random.choice(lista)}')

x = 1
lista = []
while x <= 4:
    lista.append(input(f'{x}° nome: '))
    x += 1
print(f'O nome do escolhido foi {random.choice(lista)}')
