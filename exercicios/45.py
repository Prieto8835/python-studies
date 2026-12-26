#Crie um programa que faça o computador jogar jokenpô com você

escolha = int(input('[1] pedra \n[2] papel \n[3] tesoura \nSua escolha: '))
from random import randint
sorteio = randint(1, 3)
if 1 <= escolha <= 3:
    if escolha == 1:
        print('Você escolheu pedra!')
    elif escolha == 2:
        print('Você escolheu papel!')
    elif escolha == 3:
        print('Você escolheu tesoura!')

    if sorteio == 1:
        print('PC escolheu pedra! ')
    elif sorteio == 2:
        print('PC escolheu papel! ')
    elif sorteio == 3:
        print('PC escolheu tesoura! ')

    if escolha == sorteio:
        print('Empate! ')
    elif escolha == 1 and sorteio == 2:
        print('PC ganhou! ')
    elif escolha == 1 and sorteio == 3:
        print('Você ganhou! ')
    elif escolha == 2 and sorteio == 1:
        print('Você ganhou! ')
    elif escolha == 2 and sorteio == 3:
        print('PC ganhou! ')
    elif escolha == 3 and sorteio == 1:
        print('PC ganhou! ')
    elif escolha == 3 and sorteio == 2:
        print('Você ganhou! ')
else:
    print('Opção inválida! ')

