#Desenvolva um programa que leia o nome, idade e sexo de 4 pessoas. No final do programa, mostre:
#A média de idade do grupo
#Qual é o nome do homem mais velho
#Quantas mulheres tem menos de 20 anos

media = 0
maior = 0
menos = 0
velho = None
for c in range(0,4):
    nome = str(input('Digite seu nome: '))
    idade = int(input('Digite sua idade: '))
    media += idade
    sexo = str(input('Digite seu sexo. \n[M] para masculino \n[F] para feminino \nSua escolha: ')).strip().upper()
    if sexo == 'F':
        if idade < 20:
            menos += 1
    if sexo == 'M':
        if maior < idade:
            maior = idade
            velho = nome

print(f'A média de idade do grupo é {media / 4} anos')
print(f'Tem {menos} mulher(es) com menos de 20 anos! ')
if velho is not None:
    print(f'O homem mais velho tem {maior} anos de idade e se chama {velho}! ')
else:
    print('Nenhum homem cadastrado! ')
