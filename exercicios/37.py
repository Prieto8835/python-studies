#Escreva um programa que leia um número inteiro qualquer e peça para o usuário escolher qual será a base da conversão:
#1 para binário
#2 para octal
#3 para hexadecimal

num = int(input('Digite um número inteiro para conversão: '))
conversão = int(input('Para qual base você quer a conversão? \nDigite 1 para binário \nDigite 2 para octal \nDigite 3 para hexadecimal \nSua escolha: '))
binário = bin(num)
octal = oct(num)
hexadecimal = hex(num)
if conversão == 1:
    print(f'O número {num} convertido para binário fica: {(binário[2:])}')
elif conversão == 2:
    print(f'O número {num} convertido para octal fica: {(octal[2:])}')
elif conversão == 3:
    print(f'O número {num} convertido para hexadecimal fica: {hexadecimal[2:]}')
else:
    print('Opção inválida! ')
