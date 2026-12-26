#Crie um programa que leia nome e duas notas de vários alunos e guarde tudo em uma lista composta. No final, mostre um boletim contendo a média de cada um e permita que o usuário possa mostrar as notas de cada aluno individualmente. 

temp = []
lista = []

while True:
    continuar = str()
    nome = input('Digite seu nome: ')
    n1 = float(input('Digite a 1° nota: '))
    n2 = float(input('Digite a 2° nota: '))
    temp.append(nome)
    temp.append(n1)
    temp.append(n2)
    lista.append(temp[:])
    temp.clear()
    while continuar not in ('S', 'N'):
        continuar = input('Quer continuar? [S/N]: ').upper().strip()
    if continuar == 'N':
        print('Programa encerrado! ')
        print('~'*40)
        break

print(f'{'N°':<5}{'Nome':<10}{'Média':>10}')
for pos, valor in enumerate(lista):
    print(f'{pos:<5}{valor[0]:<10}{(valor[1] + valor[2]) / 2:>10}')
print('~'*40)

notas = 0
while True:    
    notas = int(input(('Mostrar notas de qual aluno? (999 interrompe): ')))   

    if notas == 999:
        break 

    if 0 <= notas < len(lista):
        for pos, valor in enumerate(lista):
            if notas == pos:
                print(f'Notas do aluno {valor[0]} foram {valor[1]:.1f} e {valor[2]:.1f}')
        print('~'*40)
    else:
        print('Valor inválido. Tente novamente! ')

print('Programa encerrado! ')
