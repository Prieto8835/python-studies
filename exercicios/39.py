#Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com sua idade, se ele ainda vai se alistar ao serviço militar, se é a hora de se alistar ou se já passou do tempo do alistamento. Seu programa também deverá mostrar o tempo que falta ou que passou do prazo.

ano = int(input('Digite seu ano de nascimento: '))
from datetime import datetime
atual = datetime.now().year
if atual - ano < 18:
    print(f'Como o jovem tem {atual - ano} anos de idade, ainda não é tempo de se alistar! Falta ainda {18 - (atual - ano)} anos pra se alistar! ')
elif atual - ano == 18:
    print(f'Como o jovem já tem {atual - ano} anos de idade, está na hora de se alistar! ')
elif atual - ano > 18:
    print(f'Como o jovem tem {atual - ano} anos de idade, já passou da hora do alistamento! Já se passaram {(atual - ano) - 18} anos do alistamento! ')
