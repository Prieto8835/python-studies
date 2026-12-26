#Faça um algoritmo que leia o preço de um produto e mostre seu novo preço com 5% de 

valor = float(input('Digite o preço do produto: R$'))
desconto = (valor * 5) / 100
print(f'Com desconto de 5% aplicado, representando R${desconto:.2f}, o valor de {valor:.2f} vai para {valor - desconto:.2f}')
