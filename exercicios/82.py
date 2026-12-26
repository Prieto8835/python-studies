#Crie um programa que vai ler vários números e colocar em uma lista. Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares digitados, respectivamente. Ao final, mostre o conteúdo das três listas geradas. 

lista = []

while True:
    lista.append(int(input('Digite um valor: ')))

    continuar = str()
    while continuar not in ('S', 'N'):
        continuar = input('Quer continuar? [S/N]: ').strip().upper()
    if continuar == 'N':
        print('Programa encerrado! ')
        break

pares = []
impares = []
for valor in lista:
    if valor % 2 == 0:
        pares.append(valor)
    else:
        impares.append(valor)

print(lista)
print(pares)
print(impares)
