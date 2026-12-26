#Faça um programa que leia o sexo de uma pessoa, mas só aceite os valores 'M' ou 'F. Caso esteja errado, peça a digitação novamente até ter um valor correto.

sexo = input('Digite seu sexo: \n[M] para masculino \n[F] para feminino \nSua opção: ').upper().strip()

while sexo != 'F' and sexo != 'M':
    sexo = input(str('Opção inválida! Por favor selecione uma correta: ')).upper().strip()
