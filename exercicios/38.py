#Escreva um programa que leia dois números inteiros e compare-os, mostrando na tela uma mensagem:
#O primeiro valor é maior
#O segundo valor é maior
#Não existe valor maior, os dois são iguais

a = int(input('Digite o 1° valor: '))
b = int(input('Digite o 2° valor: '))

if a > b:
    print(f'O {a} é maior que {b}')
elif b > a:
    print(f'O {b} é maior que {a}')
elif a == b:
    print('Os dois valores são iguais! ')
