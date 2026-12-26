#Arpimore o desafio 93 para que ele funcione com vários jogadores, incluindo um sistema de visualização de detalhes do aproveitamento de cada jogador. 

#Informações do desafio 93: Crie um programa que gerencia o aproveitamento de um jogador de futebol. O programa vai ler o nome do jogador e quantas partidas ele jogou. Depois vai ler a quantiade de gols feitos em cada partida. No final, tudo isso será guardado em um dicionário, incluindo o total de gols feitos durante o campeonato. 

dados = dict()
lista = list()
info = list()

while True:
    dados['Nome'] = str(input('Nome do jogador: '))
    qntd_partidas = int(input(f'Quantidade de partidas que o {dados['Nome']} jogou: '))

    for c in range(0, qntd_partidas):
        lista.append(int(input(f'Quantos gols na partida {c + 1}: ')))

    dados['Gols'] = lista[:]
    dados['Total'] = sum(lista)
    lista.clear()
    print('~'*40)
    info.append(dados.copy())

    continuar = str()
    while continuar not in ('S', 'N'):
        continuar = str(input('Quer continuar? [S/N]: ')).upper().strip()
    if continuar == 'N':
        print('Programa encerrado! ')
        print('~'*40)
        break

print(f'{'Código':<7}{'Nome':<15}{'Gols':<20}{'Total':>10}')
for pos, valor in enumerate(info):
    #!s:<10 (o !s para transformar em uma string e não dar erro na formatação)
    print(f'{pos:<7}{valor['Nome']:<15}{valor['Gols']!s:<20}{valor['Total']!s:>10}')
print('~'*40)

while True:
    informações = int(input('Mostrar informações de qual jogador (999 para parar): '))
    if informações == 999:
        break
    if informações >= len(info) or informações < 0:
        print('Valor inválido! ')

    for pos, valor in enumerate(info):
        if pos == informações:
            print(f'Informações do jogador {valor['Nome']}: ')
            for pos, valor in enumerate(valor['Gols']):
                print(f'No jogo {pos + 1} fez {valor} gols. ')
    print('~'*40)

print('Programa encerrado! ')
