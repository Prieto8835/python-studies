#Crie um programa onde 4 jogadores joguem um dado e tenham resultados aleatórios. Guarde esses resultados em um dicionário. No final, coloque esse dicionário em ordem, sabendo que o vencedor tirou o maior número no dado.

dados = dict()
from random import randint
from time import sleep
from operator import itemgetter

dados['jogador1'] = randint(1, 6)
dados['jogador2'] = randint(1, 6)
dados['jogador3'] = randint(1, 6)
dados['jogador4'] = randint(1, 6)

for keys, values in dados.items():
    print(f'Na posição {keys} achei o valor {values}')
    sleep(1)
print('~'*40)

ranking = dict()
ranking = sorted(dados.items(), key=itemgetter(1), reverse=True)
print(ranking)

for pos, valor in enumerate(ranking):
    print(f'{pos + 1}° lugar: {valor[0]} tirou {valor[1]} no dado.')
