#Faça um programa que leia um número inteiro e diga se ele é ou não um número primo.

num = int(input('Digite um número: '))
if num > 2 and num % 2 == 0:
    print('Não é primo! ')
elif num > 5 and (num % 10 == 0 or num % 10 == 5):
    print('Não é primo! ')
