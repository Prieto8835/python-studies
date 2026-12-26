#Crie um programa que gerencia o aproveitamento de um jogador de futebol. O programa vai ler o nome do jogador e quantas partidas ele jogou. Depois vai ler a quantiade de gols feitos em cada partida. No final, tudo isso será guardado em um dicionário, incluindo o total de gols feitos durante o campeonato. 

dados = dict()
lista = list()

dados['Nome'] = str(input('Nome do jogador: '))
qntd_partidas = int(input(f'Quantidade de partidas que o {dados['Nome']} jogou: '))

for c in range(0, qntd_partidas):
    lista.append(int(input(f'Quantos gols na partida {c + 1}: ')))

dados['Gols'] = lista
dados['Total'] = sum(lista)
print('~'*40)

print(dados)
print('~'*40)

for keys, values in dados.items():
    print(f'O campo {keys} tem o valor {values}')
print('~'*40)

print(f'O jogador {dados['Nome']} jogou {qntd_partidas} partidas. ')

for partida, gols in enumerate(dados['Gols']):
    print(f'Na partida {partida + 1} fez {gols} gols! ')

print(f'Fez um total de {dados['Total']} gols! ')
