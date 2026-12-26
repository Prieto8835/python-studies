#Desenvolva um programa que leia quatro valores pelo teclado e guarde-os em uma tupla. No final, mostre: quantas vezes apareceu o valor 9; em que posição foi digitado o primeiro valor 3; quais foram os números pares.

tupla = (int(input('Digite o 1° valor: ')), int(input('Digite o 2° valor: ')), int(input('Digite o 3° valor: ')), int(input('Digite o 4° valor: ')))

if tupla.count(9) > 0:
    print(f'O número 9 apareceu {tupla.count(9)} vezes ')
else:
    print('O número 9 não foi digitado ')


if 3 in tupla:
    print(f'O número 3 foi digitado pela primeira vez na posição {tupla.index(3) + 1} ')
else:
    print('O número 3 não foi digitado ')

print('Os números pares digitados foram: ',end='')
for valor in tupla:
    if valor % 2 == 0:
        print(f'{valor} -> ', end='')
print('FIM')
