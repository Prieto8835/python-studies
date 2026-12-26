#Faça um programa que jogue par ou ímpar com o computador. O jogo só será interrompido quando o jogador PERDER, mostrando o total de vitórias consecutivas que ele conquistou no final do jogo. 
from random import randint
cont = 0

while True:
    sorteio = randint(0, 10)
    sorteio_par_impar = randint(0, 1)

    num = int(input('Digite um valor entre 0 e 10: '))
    escolha = str(input('Digite par ou ímpar [P/I]: ')).upper().strip()
    resultado = sorteio + num

    print('-=' * 30)
    print(f'Usuário escolheu o número {num} ')

    if escolha == 'P':
        print('Usuário escolheu PAR! ')
    else:
        print('Usuário escolheu ÍMPAR! ')

    print(f'Máquina escolheu o número {sorteio}')

    if sorteio_par_impar == 0:
        print('Máquina escolheu PAR! ')
    else:
        print('Máquina escolheu ÍMPAR!')

    if resultado % 2 == 0:
        print('Resultado da soma do usuário + máquina é PAR! ')
        if escolha == 'P' and sorteio_par_impar == 0:
            print('Empate! ')
        elif escolha == 'P':
            print('Usuário ganhou! ')
            cont += 1
        elif sorteio_par_impar == 0:
            print('Máquina ganhou! ')
            break
        else:
            print('Ninguém ganhou! ')
    else:
        print('Resultado da soma do usuário + máquina é Ímpar')
        if escolha == 'I' and sorteio_par_impar == 1:
            print('Empate! ')
        elif escolha == 'I':
            print('Usuário ganhou! ')
            cont += 1
        elif sorteio_par_impar == 1:
            print('Máquina ganhou! ')
            break
        else:
            print('Ninguém ganhou! ')
        
print(f'Usuário ganhou um total de {cont} vezes! ')
