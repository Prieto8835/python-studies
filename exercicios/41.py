#A confederação nacional de natação precisa de um programa que leia o ano de nascimento de um atleta e mostre sua categoria, de acordo com a idade: 
#Até 9 anos: mirim
#Até 14 anos: infatil
#Até 19 anos: junior
#Até 25 anos: sênior
#Acima: master

from datetime import datetime
ano_atual = datetime.now().year
ano_nascimento = int(input('Digite seu ano de nascimento: '))
idade = ano_atual - ano_nascimento
if idade <= 9:
    print(f'Atleta considera-se mirim por ter {idade} anos de idade! ') 
elif 10 <= idade <= 14:
    print(f'Atleta considera-se infantil por ter {idade} anos de idade! ') 
elif 15 <= idade <= 19:
    print(f'Atleta considera-se junior por ter {idade} anos de idade! ')
elif 20 <= idade <= 25:
    print(f'Atleta considera-se sênior por ter {idade} anos de idade! ')
elif idade > 25:
    print(f'Atleta considera-se master por ter {idade} anos de idade! ')
