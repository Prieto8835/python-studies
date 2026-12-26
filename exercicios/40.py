#Crie um programa que leia duas notas de um aluno e calcule sua média, mostrando uma mensagem no final, de acordo com a média atingida:
#Média abaixo de 5: reprovado
#Média entre 5 e 6.9: recuperação
#Média 7 ou superior: aprovado

a = float(input('Digite a 1° nota: '))
b = float(input('Digite a 2° nota: '))
media = (a + b) / 2
if media < 5:
    print(f'O aluno obteve média {media:.2f}, portanto está reprovado! ')
elif 5 <= media < 7:
    print(f'O aluno obteve média {media:.2f}, portanto está de recuperação! ')
elif media >= 7:
    print(f'O aluno obete média {media:.2f}, portanto está aprovado!')
