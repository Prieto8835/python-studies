#Faça um programa que mostre a tabuada de vários números, um de cada vez, para cada valor digitado pelo usuário. O programa será interrompido quando o número solicitado for negativo.

while True:
    tabuada = int(input('Digite um valor para fazer a tabuada: '))
    if tabuada < 0:
        break
    for multiplicador in range (11):
        print(f'{tabuada} x {multiplicador} = {tabuada * multiplicador}')

print('Fim do programa! ')
