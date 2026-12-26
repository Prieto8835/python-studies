#Crie um programa que leia o nome de uma pessoa e diga se ela tem Silva no nome
nome = input('Digite seu nome: ').strip().upper()
if 'SILVA' in nome:
    print('Possui Silva no nome ')
else:
    print('Não foi encontrado Silva no nome ')
