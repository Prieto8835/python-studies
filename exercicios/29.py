#Escreva um programa que leia a velocidade de um carro. Se ele ultrapassar 80km/h mostre uma mensagem dizendo que ele foi multado. A multa vai custar R$7,00 por cada km acima do limite. 

velocidade = int(input('Digite a velocidade registrada do veículo: '))
multa = (velocidade - 80) * 7
if velocidade > 80:
    print(f'Velocidade de {velocidade}km/h. Multa registrada! ')
    print(f'Valor da multa: R${multa:.2f} \n{velocidade - 80}km/h acima do limite de 80km/h')
else:
    print(f'Velocidade de {velocidade}km/h dentro do limite!')
