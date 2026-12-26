#Crie um programa que leia a idade e o sexo de várias pessoas. A cada pessoa cadastrada, o programa deverá perguntar se o usário quer ou não continuar. No final mostre: quantas pessoas tem mais de 18 anos; quantos homens foram cadastrados; quantas mulheres tem menos de 20 anos;

maior_idade = homens = menos_20 = 0
while True:
    idade = int(input('Digite sua idade: '))
    sexo = str()
    while sexo not in ('M', 'F'):
        sexo = str(input('Digite seu sexo [M/F]: ')).upper().strip()
    if idade > 18:
        maior_idade += 1
    if sexo == 'M':
        homens += 1
    if sexo == 'F' and idade < 20:
        menos_20 += 1
    resposta = str()
    while resposta not in ('S', 'N'):
        resposta = str(input('Quer continuar? [S/N]: ')).upper().strip()
    if resposta == 'N':
        break

print(f'Teve {maior_idade} pessoas maiores de idade \n{homens} homens cadastrados \n{menos_20} mulheres com menos de 20 anos cadastradas! ')

