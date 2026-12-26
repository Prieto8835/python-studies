#Faça um programa que leia um número qualquer e mostre seu fatorial


num = int(input('Digite um valor pra calcular seu fatorial: '))
fatorial = num

if num == 0:
    print(f'Fatorial é 1! ')
else:
    while num > 1:
        #print(f'num: {num}')
        print(f'{num} x ',end='')
        num -= 1
        fatorial *= num

    print(f'1 = {fatorial}')