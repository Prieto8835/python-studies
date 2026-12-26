#Faça um programa que leia o peso de cinco pessoas. No final, mostre qual foi o maior e menor peso lidos.

maior = 0
menor = 0
for c in range(0,5):
    peso = float(input('Digite seu peso: '))
    if peso > maior:
        maior = peso
        print(maior)
    if menor < peso:
        menor = peso
print('*'*30)
print(maior)
print(menor)
