#Faça um programa que ajude um jogador da mega sena a criar palpites. O programa vai perguntar quantos jogos serão gerados e vai sortear 6 números entre 1 e 60 para cada jogo, cadastrando tudo em uma lista composta.

from random import randint
lista = []
valores = []
cont = 1

qntd = int(input('Quantos jogos serão gerados: '))
while cont <= qntd:
    while len(lista) < 6:
        num = randint(1, 60)
        if num not in lista:
            lista.append(num)
    lista.sort()
    valores.append(lista[:])
    lista.clear()
    cont += 1

for pos, valor in enumerate(valores):
    print(f'Jogo n°{pos + 1}: {valor}')
