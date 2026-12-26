lanche = ('Hambúrguer', 'Suco', 'Pizza', 'Pudim', 'Batata Frita')

for cont in range(0, len(lanche)):
    print(f'Eu vou comer {lanche[cont]} na posição {cont} ')

print('~'*30)
for pos, comida in enumerate(lanche):
    print(f'Eu vou comer {comida} na posição {pos} ')

print('~'*30)
for comida in lanche:
    print(f'Eu vou comer {comida} ')

print('~'*30)
#mostra em ordem alfabética
print('Em ordem alfabética fica: ')
print(sorted(lanche))

print('~'*30)
a = (2, 5, 4)
b = (5, 8, 1, 2)
c = b + a
print(c)
print('O número 5 aparece: ')
print(c.count(5))
print('Posição do número 8 é: ')
print(c.index(8))
