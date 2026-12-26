#Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome Santo
nome = input('Digite o nome da cidade: ').strip().upper().split()
if nome[0] == 'SANTO':
    print(f'Nome da cidade começa com Santo')
else:
    print(f'Nome da cidade não começa com Santo')


nome = input('Digite o nome da cidade: ').strip().upper()
print(nome[:5] == 'SANTO')
print('~'*15)
print(nome.startswith('SANTO'))
