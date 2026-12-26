#Crie um programa que leia o nome e o preço de vários produtos. O programa deverá perguntar se o usuário vai continuar. No final, mostre:
#Qual é o total gasto na compra; quantos produtos custam mais de 1.000 reais; qual é o nome do produto mais barato

total = mais_mil = menor = cont = 0
mais_barato = str()
while True:
    nome = str(input('Nome do produto: '))
    preco = float(input('Preço do produto: R$'))

    cont += 1
    total += preco
    if preco > 1000:
        mais_mil += 1

    if cont == 1 or preco < menor:
        menor = preco
        mais_barato = nome

    resposta = str()
    while resposta not in ('S', 'N'):
        resposta = str(input('Quer continuar? [S/N]: ')).upper().strip()
    if resposta == 'N':
        break
        
print('-='*30)
print(f'Total gasto foi R${total:.2f} \nTeve {mais_mil} produtos custando mais de R$1.000,00 \nMenor preço cadastrado foi R${menor:.2f} com nome de {mais_barato}')
