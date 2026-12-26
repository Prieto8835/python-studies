#Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu IMC e mostre seu status, de acordo com a tabela abaixo: 
#Abaixo de 18.5: abaixo do peso
#Entre 18.5 e 25: peso ideal
#Entre 25 e 30: sobrepeso
#Entre 30 e 40: obesidade
#Acima de 40: obesidade mórbida

altura = float(input('Digite sua altura: '))
peso = float(input('Digite seu peso: '))
imc =  peso / (altura * altura)
if imc < 18.5:
    print(f'Seu imc deu {imc:.2f} e portanto está abaixo do peso! ')
elif imc <= 25:
    print(f'Seu imc deu {imc:.2f} e portanto está no peso ideal! ')
elif imc <= 30:
    print(f'Seu imc deu {imc:.2f} e portanto está com sobrepeso! ')
elif imc <= 40:
    print(f'Seu imc deu {imc:.2f} e portanto está com obesidade! ')
elif imc > 40:
    print(f'Seu imc deu {imc:.2f} e portanto esta com obesidade mórbida! ')
