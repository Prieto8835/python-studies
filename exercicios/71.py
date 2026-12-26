#Crie um programa que simule o funcionamento de um caixa eletrônico. No início, pergunte ao usuário qual será o valor a ser sacado (número inteiro) e o programa vai informar quantas cédulas de cada valor serão entregues. Considere que o caixa possui cédulas de 50, 20, 10 e 1.

cinquenta = vinte = dez = um = 0
valor = int(input('Valor a ser sacado: R$'))
while valor >= 50:
    valor -= 50
    cinquenta += 1
while valor >= 20:
    valor -= 20
    vinte += 1
while valor >= 10:
    valor -= 10
    dez += 1
while valor >= 1:
    valor -= 1
    um += 1

print(f'{cinquenta} cédulas de R$50,00 \n{vinte} cédulas de R$20,00 \n{dez} cédulas de R$10,00 \n{um} cédulas de R$1,00')
