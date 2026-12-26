#Crie um prorgama onde o usuário possa digitar vários valores numéricos e cadastre-os em uma lista. Caso o número já exista lá dentro, ele não será adicionado. No final, serão exibidos todos os valores únicos digitados, em ordem crescente. 

lista = []

while True:
    num = int(input('Digite um valor: '))
    if num not in lista:
        lista.append(num)
    else:
        print('Valor já presente na lista. Não vou adicionar novamente! ')

    continuar = str()
    while continuar not in ('S', 'N'):
        continuar = str(input('Quer continuar? [S/N]: ')).upper().strip()
    if continuar == 'N':
        print('Programa encerrado...')
        break

lista.sort()
print(f'Valores finais na lista são: {lista} ')
