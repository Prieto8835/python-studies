num = [2, 5, 9, 1]
num[2] = 3
num.append(7)
#colocar em ordem crescente
num.sort()
#colocar em ordem descrecente
num.sort(reverse=True)
#insere na posição 2 o valor 0
num.insert(2, 0)
#remove o último valor
num.pop()
#remove o valor 2
num.pop(2)
#função remove exclui apenas o primeiro valor encontrado. Exemplo: se tiver dois valores 4 na lista ele remove apenas o primeiro.
if 4 in num:
    num.remove(4)
else:
    print('Não encontrei esse valor 4 na lista! ')
print(num)
print(f'Essa lista tem {len(num)} elementos')
print('~'*40)


valores = []
valores.append(5)
valores.append(9)
valores.append(4)

for valor in valores:
    print(valor)

for pos, valor in enumerate(valores):
    print(f'Na posição {pos} encontrei o valor {valor}')
print('Cheguei ao final da lista! ')

for cont in range(0, 5):
    valores.append(int(input('Digite um valor: ')))

print(f'Lista atualizada: {valores}')

a = [2, 3, 4, 7]
#faz uma cópia da lista a, mas ao modificar a lista b ele não tem mais relação com a lista a. Ou seja, ao modificar a lista b ele não altera os valores da lista a
b = a[:]
b.insert(2, 0)

print(f'Lista A: {a}')
print(f'Lista B: {b}')
