#Crie um programa que leia dois valores e mostre um menu como o ao lado na tela: 
#Seu programa deverá realizar a operação solicitado em cada caso.
# [1] somar
# [2] multiplicar
# [3] maior
# [4] novos números
# [5] sair do programa

escolha = 0
n1 = int(input('Digite o 1° valor: '))
n2 = int(input('Digite o 2° valor: '))
while escolha != 5:
    escolha = int(input('Escolha o que fazer com esses valores: \n[1] somar \n[2] multiplicar \n[3] maior valor \n[4] novos números \n[5] sair do programa \nSua opção: '))

    while escolha not in range(1 ,6):
        escolha = int(input('Opção inválida! Escolha um valor correto: '))

    if escolha == 1:
        print(f'A soma de {n1} + {n2} = {n1 + n2}')
    elif escolha == 2:
        print(f'A multiplicação de {n1} * {n2} = {n1 * n2}')
    elif escolha == 3:
        if n1 > n2:
            print(f'O maior valor é {n1}')
        elif n1 < n2:
            print(f'O maior valor é {n2}')
        else:
            print('Os dois valores são iguais! ')
    elif escolha == 4:
        n1 = int(input('Digite um novo valor: '))
        n2 = int(input('Digite outro novo valor: '))
    elif escolha == 5:
        print('Fim do programa! ')
