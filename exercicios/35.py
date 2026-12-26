#Desenvolva um programa que leia o comprimento de três retas e diga ao usuário se elas podem ou não formar um triângulo.

a = int((input('Digite o 1° valor: ')))
b = int((input('Digite o 2° valor: ')))
c = int((input('Digite o 3° valor: ')))

if a < b + c and b < a + c and c < a + b:
    print('Pode-se formar um triângulo! ')
else:
    print('Não pode-se formar um triângulo! ')
