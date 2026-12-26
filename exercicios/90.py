#Faça um programa que leia nome e média de um aluno, guardando também a situação em um dicionário. No final, mostre o conteúdo da estrutura na tela. 

dados = {}
dados['Nome'] = str(input('Digite seu nome: '))
dados['Média'] = float(input('Digite a média: '))
if dados['Média'] >= 7:
    dados['Situação'] = 'Aprovado'
elif 5 <= dados['Média'] < 7:
    dados['Situação'] = 'Recuperação'
elif dados['Média'] < 5:
    dados['Situação'] = 'Reprovado'

for keys, values in dados.items():
    print(f'{keys} é igual a {values}')
