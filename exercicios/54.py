#Crie um programaq eu leia o ano de nascimento de sete pessoas. No final, mostre quantas pessoas ainda não atingiram a maioridade e quantas já são maiores.

from datetime import datetime
ano_atual = datetime.now().year
menor = 0
maior = 0
for c in range(0,7):
    nascimento = int(input('Digite seu ano de nascimento: '))
    if ano_atual - nascimento < 18:
        menor += 1
    elif ano_atual - nascimento >= 18:
        maior += 1
print(f'Há {menor} pessoas menores de idade! ')
print(f'Há {maior} pessoas maiores de idade! ')
