#Crie um programa que leia, nome, ano de nascimento e carteira de trabalho e cadastre-os (com idade) em um dicionário se por acaso a CTPS for diferente de zero, o dicionário receberá também o ano de contratação e o salário. Calcule e acrescente, além da idade, com quantos anos a pessoas vai se aposentar. (considere aposentadoria com 30 anos de contribuição)

from datetime import date
atual = date.today().year

dados = dict()
dados['Nome'] = str(input('Nome: '))
nascimento = int(input('Ano de Nascimento: '))
dados['Idade'] = atual - nascimento
dados['CTPS'] = int(input('CTPS (0 não tem): '))
if dados['CTPS'] != 0:
    dados['Ano de Contratação'] = int(input('Ano de Contratação: '))
    dados['Salário'] = float(input('Salário: R$'))
    dados['Aposentar'] = 30 - (atual - dados['Ano de Contratação']) + dados['Idade']

print('~'*40)
for keys, values in dados.items():
    print(f'{keys} tem o valor {values}')
