#Refaça o desafio 9, mostrando a tabuade de um número que o usuário escolher, só que agora utilizando um laço for

num = int(input('Digite um número inteiro para a tabuada: '))
for c in range(0, 11):  
    print(f'{num} x {c} = {num * c}')
    