#Escreva um programa qu pergunte a quantidade de km percorridos por um carro alugado e a quantidade de dias pelos quais ele foi alugado.
#Calcule o preço a pagar, sabendo que o carro custa R$60,00 por dia e R$0,15 por km rodado.

km = float(input('Quantos km você rodou? '))
dias = int(input('Quantos dias foi alugado? '))
valor = 0.15 * km + 60 * dias
print(f'Sendo que o carro foi alugado por {dias} dias e que foi rodado {km:.2f} km, será cobrado R${valor:.2f}')
