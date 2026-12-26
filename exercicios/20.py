#O mesmo professor do desafio anterior quer sortear a ordem de apresentação de trabalhos dos alunos. Faça um programa que leia o nome dos
#quatro alunos e mostre a ordem sorteada

import random
lista = []
x = 1
while x <= 4:
    lista.append(input(f'{x}° nome: '))
    x += 1
random.shuffle(lista)
print(f'A ordem de apresentação ficou: {lista}')
