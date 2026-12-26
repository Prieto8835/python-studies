#Faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário com 15% de aumento.

salario = float(input('Digite seu salário: R$'))
aumento = (15 * salario) / 100
print(f'O salário de R${salario:.2f} vai para R${salario + aumento:.2f} com 15% de aumento representando R${aumento:.2f} de aumento')
