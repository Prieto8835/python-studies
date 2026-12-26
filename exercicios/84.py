#Faça um programa que leia o nome e peso de várias pessoas, guardando tudo em uma lista. No final mostre: quantas pessoas foram cadastradas; uma listagem com as pessoas mais pesadas; uma listagem com as pessoas mais leves. 70kg leves e 100kg pesadas

dados = []
temp = []
menores = []
maiores = []

while True:
    temp.append(str(input('Nome: ')))
    temp.append(float(input('Peso: ')))
    dados.append(temp[:])
    temp.clear()
    continuar = ''
    while continuar not in ('S', 'N'):
        continuar = str(input('Quer continuar? [S/N]: ')).upper().strip()
    if continuar == 'N':
        print('Fim do programa! ')
        break

for valor in dados:
    if valor[1] <= 70:
        menores.append(valor[0])
    if valor[1] >= 100:
        maiores.append(valor[0])

print(f'Listagem completa: {dados} ')
print(f'Ao total foram cadastradas {len(dados)} pessoas. ')
print(f'Pessoas com 100kg ou mais foram: {maiores} ')
print(f'Pessoas com 70kg ou menos foram: {menores}')
