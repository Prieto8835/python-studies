#Melhore o jogo do desafio 28 onde o computador vai "pensar" em um número entre 0 e 10. Só que agora o jogador vai tentar adivinhar até acertar, mostrando no final quantos palpites foram necessários para vencer.

from random import randint
contador = 1
sort = randint(0 ,10)
num = int(input('Digite um número entre 0 e 10: '))
while num != sort:
    print('Você errou! Escolha outro número! ')
    num = int(input('Sua nova escolha: '))
    contador += 1

print('Parabéns, você acertou o número! ')
print(f'Número sorteado foi {sort}')
print(f'Foram necessárias {contador} tentativas até acertar! ')

