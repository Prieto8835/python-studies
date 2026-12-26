#Crie um programa que leia vários números inteiros pelo teclado. No final da execução, mostre a média entre todos os valores e qual foi o maior e menor valores lidos. O programa deve perguntar ao usuário se ele quer ou não continuar a digitar valores.

soma = cont = maior = menor = 0 
continuar = 'S'
while continuar != 'N':
    x = int(input('Digite um valor inteiro: '))
    soma += x
    cont += 1
    if cont == 1:
        maior = menor = x
    else:
        if x > maior:
            maior = x
        if x < menor:
            menor = x            

    continuar = str(input('Quer continuar? [S/N]: ')).upper().strip()
    while continuar not in ('S', 'N'):
        continuar = str(input('Opção inválida! Selecione uma correta: ')).upper().strip()


print(f'A média foi {soma / cont:.2f}')
print(f'Maior valor foi {maior}')
print(f'Menor valor foi {menor}')
