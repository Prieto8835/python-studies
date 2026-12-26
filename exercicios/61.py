#Refaça o desafio 51, lendo o primeiro termo e razão de uma PA, mostrando os 10 primeiros termos da progressão usando estrutura while.

primeiro = int(input('Primeiro termo: '))
razão = int(input('Razão: '))
termo = primeiro
cont = 0
while cont < 10:
    print(termo)
    termo += razão
    cont += 1
