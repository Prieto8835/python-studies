#Faça um programa que calcule a soma entre todos os números ímpares que são múltiplos de três e que se encontram no intervalo de 1 até 500.

soma = 0
for c in range (1, 501):
    if c % 2 == 1:
        if c % 3 == 0:
            soma += c
            print(c)
print(f'Soma entre todos os valores ímpares e múltiplos de 3 é {soma}')
