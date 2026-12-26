#Escreva um programa que leia um número n inteiro qualquer e mostre na tela os n primeiros elementos de uma sequência de fibonacci.
#Ex: 0 > 1 > 1 > 2 > 3 > 5 > 8

n = int(input('Quantos elementos quer mostrar: '))
t1 = 0
t2 = 1
cont = 3
print(f'{t1} > {t2}', end=' > ')
while n >= cont:
    t3 = t1 + t2
    cont += 1
    print(t3, end=' > ')
    t1 = t2
    t2 = t3
print('Programa finalizado! ')

