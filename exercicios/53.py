#Crie um programa que leia um x qualquer e diga se ela é um políndromo, desconsiderando os espaços. 

x = str(input('Digite uma frase: '))
frase = x.replace(' ','').upper()
print(f'Escrita normal: {frase}')
print(f'Escrita ao contrário: {frase[::-1]}')
if frase[::-1] == frase:
    print('É um políndromo! ')
else:
    print('Não é um políndromo! ')
