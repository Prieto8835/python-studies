#Refaça o desafio 35 dos triângulos, acrescentando o recurso de mostrar que tipo de triângulo será formado:
#Equilátero: todos os lados iguais
#Isósceles: dois lados iguais
#Escaleno: todos os lados diferentes

a = int((input('Digite o 1° valor: ')))
b = int((input('Digite o 2° valor: ')))
c = int((input('Digite o 3° valor: ')))

if a < b + c and b < a + c and c < a + b:
    print('Pode-se formar um triângulo! ')
    if a == b == c:
        print(f'Triângulo equilátero por ter todos os lados iguais! ')
    elif a == b or a == c or b == c:
        print(f'Triângulo isósceles por ter dois lados iguais! ')
    else:
        print(f'Triângulo escaleno por ter todos os lados diferentes! ')
else:
    print('Não pode-se formar um triângulo! ')
