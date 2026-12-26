#Crie uma tupla preenchida com os 20 primeiros colocados da tabela do brasileirão na ordem de colocação. Depois mostre: os 5 primeiros; os 4 últimos colocados; times em ordem alfabética; em que posição está o time da Chapecoense.

tupla = ('Flamengo', 'Palmeiras', 'Cruzeiro', 'Fluminense', 'Bahia', 'Atlético-PR', 'Santos', 'Bragantino', 'Vasco', 'Atlético-MG', 'SP', 'Corinthians', 'Coritiba', 'Vitória', 'Mirassol', 'Grêmio', 'Botafogo', 'Internacional', 'Remo', 'Chapecoense')

print(f'Os 5 primeiros colocados são {tupla[:5]}')
print(f'Os 4 últimos colocados são: {tupla[-4:]}')
print(f'LIsta em ordem alfabética: {sorted(tupla)}')

for pos, time in enumerate(tupla):
    if time == 'Chapecoense':
        print(f'O time da Chapecoense está na posição {pos + 1}° ')

print(f'O time da Chapecoense está na posição {tupla.index('Chapecoense')+1}° ')
