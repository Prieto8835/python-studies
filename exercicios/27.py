#Faça um programa que leia o nome completo de uma pessoa, mostrando em seguida o primeiro e o último nome separadamente. Ex: Ana Maria de Souza
#primeiro = Ana e último = Souza
nome = input('Digite seu nome: ')
nome = nome.split()
print(nome)
print(f'Primeiro nome: {nome[0]}')
print(f'Último nome: {nome[len(nome) -1]}')
