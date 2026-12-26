#Faça um programa que leia 5 valores numéricos e guarde-os em uma lista. No final mostre qual foi o maior e o menor valor digitado e as suas respectivas posições na lista.

lista = []
pos_maior = []
pos_menor = []

for c in range(0, 5):
    lista.append(int(input(f'Digite um valor para a posição {c}: ')))

for pos, valor in enumerate(lista):
    if valor == max(lista): 
        pos_maior.append(pos)

    if valor == min(lista):
        pos_menor.append(pos)

print(f'O maior valor digitado foi {max(lista)} e está nas posições {pos_maior}')
print(f'O menor valor digitado foi {min(lista)} e está nas posições {pos_menor}')
