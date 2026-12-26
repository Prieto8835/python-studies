#Crie um programa que tenha uma tupla com várias palavras (não usar acentos). Depois disso, você deverá mostrar, para cada palavra, quais são suas vogais.

tupla = ('APRENDER', 'PROGRAMAR', 'LINGUAGEM', 'PYTHON', 'CURSO', 'GRATIS', 'ESTUDAR', 'PRATICAR', 'TRABALHAR', 'MERCADO', 'PROGRAMADOR', 'FUTURO')

for palavra in tupla:
    print(f'\nNa palavra {palavra} temos as vogais: ',end='')
    for letra in palavra:
        if letra in 'AEIOU':
            print(letra, end=' ')
