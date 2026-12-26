#Crie um programa que vai ler vários números e colocar em uma lista. Depois disso, mostre: quantos números foram digitados; a lista de valores, ordenada de forma decrescente; se o valor 5 foi digitado e está ou não na lista.

lista = []

while True:
    lista.append(int(input('Digite um valor: ')))

    continuar = str()
    while continuar not in ('S', 'N'):
        continuar = input('Continuar? [S/N]: ').strip().upper()
    if continuar == 'N':
        print('Programa encerrado! ')
        break

print(f'Lista completa: {lista}')
print(f'Foram digitados {len(lista)} valores nessa lista! ')
lista.sort(reverse=True)
print(f'Lista ordenada de forma decrescente: {lista}')
if 5 in lista:
    print('O valor 5 foi digitado! ')
else:
    print('Valor 5 não encontrado! ')
