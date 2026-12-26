#Crie um programa que leia nome, sexo e idade de várias pessoas, guardando os dados de cada pessoa em um dicionário e todos os dicionários em uma lista. No final, mostre: quantas pessoas foram cadastradas; a média de idade do grupo; uma lista com todas as mulheres; uma lista com todas as pessoas com idade acima da média

dados = dict()
lista = list()

while True:
    dados['Nome'] = str(input('Nome: '))
    while True:
        dados['Sexo'] = str(input('Sexo: ')).upper().strip()
        if dados['Sexo'] in ('M', 'F'):
            break
        else:
            print('Apenas [M/F]! ')
    dados['Idade'] = int(input('Idade: '))
    lista.append(dados.copy())

    continuar = str()
    while continuar not in ('S', 'N'):
        continuar = str(input('Deseja continuar? [S/N]: ')).upper().strip()

    if continuar == 'N':
        break

print('Programa encerrado! ')
print('~'*40)

print(f'Dicionário: {dados}')
print(f'Lista: {lista}')
print('~'*40)

soma = 0
mulheres = list()
acima_media = list()
print(f'Foram cadastradas {len(lista)} pessoas! ')
for valor in lista:
    soma += valor['Idade']
    if valor['Sexo'] == 'F':
        mulheres.append(valor['Nome'])
    
media = soma / len(lista)
for valor in lista:
    if valor['Idade'] > (media):
        acima_media.append(valor)                     

print(f'A média de idade do grupo é {media:.1f}')
print(f'Listagem com todas as mulheres: {mulheres}')
print(f'Lista com pessoas acima da média: ')
for valor in acima_media:
    print(valor)
