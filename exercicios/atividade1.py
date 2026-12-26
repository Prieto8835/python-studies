cont = 1
total = 0
cliente = input('Digite o nome do cliente: ')
qntd = int(input('Quantidade de computadores que receberão manutenção: '))
while cont <= qntd:
    valor = float(input(f'Valor cobrado pela manutenção do computador registrado como: {cont}, será R$'))
    print(f'Computador n° {cont} com preço de manuntenção R${valor:.2f}')
    total += valor
    cont += 1

print(f'Valor total da manuntenção dos {qntd} computadores do cliente {cliente} é R${total:.2f}')
