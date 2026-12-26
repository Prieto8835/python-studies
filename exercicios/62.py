#Melhore o desafio 61, perguntando para o usuário se ele quer mostrar mais alguns termos. O programa encerra quando ele disser que quer mostrar 0 termos.



primeiro = int(input('Primeiro termo: '))
razão = int(input('Razão: '))
termo = primeiro
cont = 0
resp = 10

while resp != 0:
    cont = 0
    while cont < resp:
        print(termo)
        termo += razão
        cont += 1
    resp = int(input('Quer mostrar mais quantos termos? 0 para sair: '))
print('Programa encerrado! ')
