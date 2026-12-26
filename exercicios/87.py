#Aprimore o desafio anterior, mostrando no final: a soma de todos os valores pares digitados; a soma dos valores da terceira coluna; o maior valor da segunda linha.

matriz = [[0, 1, 2],[3, 4, 5],[6, 7, 8]]
pares = []
terceira_coluna = []
segunda_linha = []

for linha in range(0, 3):
    for coluna in range(0, 3):
        matriz[linha][coluna] = int(input(f'Digite um valor para a posição [{linha}, {coluna}]: '))
        if matriz[linha][coluna] % 2 == 0:
            pares.append(matriz[linha][coluna])
        if coluna == 2:
            terceira_coluna.append(matriz[linha][coluna])
        if linha == 1:
            segunda_linha.append(matriz[linha][coluna])

for linha in range(0, 3):
    for coluna in range(0, 3):
        print(f'[{matriz[linha][coluna]:^5}]', end='')
    print()

print(f'A soma dos valores pares foi {sum(pares)}')
print(f'A soma dos valores da terceira coluna é {sum(terceira_coluna)}')
print(f'O maior valor da segunda linha é {max(segunda_linha)}')
