#Crie um programa que leia o nome completo de uma pessoa e mostre:
#O nome com todas as letras maiúsculas e minúsculas
#Quantas letras ao todo (sem considerar os espaços)
#Quantas letras tem o primeiro nome

nome = input('Digite seu nome completo: ').strip()
print(f'Nome completo em maíscula: {nome.upper()} \nNome completo em minúscula: {nome.lower()}')
print(f'Possui {len(nome.replace(" ",""))} letras ao todo o nome {nome}')
separa = nome.split()
print(f'O primeiro nome {separa[0]} possui {len(separa[0])} letras')
