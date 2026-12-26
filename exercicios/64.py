#Crie um programa que leia vários números inteiros pelo teclado. O programa só vai parar quando o usuário digitar o valor 999, que é a condição de parada. No final, mostre quantos números foram digitados e qual foi a soma entre eles. (desconsiderando o flag)

num = 0
qntd = 0
soma = 0
while num != 999:
    num = int(input('Digite um valor inteiro \n999 para sair \nValor: '))
    print('=-'*30)

    if num != 999:
        soma += num
        qntd += 1

print(f'Foram digitados {qntd} números e a soma entre eles foi {soma}')
