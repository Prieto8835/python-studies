#Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar.
#Considere US$1 = R$3.27
real = float(input('Quantos R$ você tem: '))
print(f'Convertido para dólares ficaria US${real / 3.27:.2f}')

dolar = 5.19
real = float(input('Quantos R$ você tem: '))
print(f'Convertido para dólares ficaria US${real / dolar:.2f}')
