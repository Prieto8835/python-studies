#Listas dentro de listas

dados = []
dados.append('Pedro')
dados.append(25)
pessoas = []
pessoas.append(dados[:])
dados[0] = 'Maria'
dados[1]= 19
pessoas.append(dados[:])
dados[0] = 'João'
dados[1] = 32
pessoas.append(dados[:])

galera = [['João', 19], ['Ana', 33], ['Joaquim', 13], ['Maria', 45]]

for valor in galera:
    print(f'{valor[0]} tem {valor[1]} anos de idade ')

print('~'*40)
lista = []
temp = []
for c in range(0, 3):
    temp.append(str(input('Digite seu nome: ')))
    temp.append(int(input('Digite sua idade: ')))
    lista.append(temp[:])
    temp.clear()

print(lista)
