#Escreva um programa para aprovar o empréstimo bancário para compra de uma casa. Pergunte o valor da casa, o salário do comprador e em quantos anos ele vai pagar. A prestação mensal, não pode exceder 30% do salário ou então o empréstimo será negado. 

valor_casa = float(input('Digite o valor da casa: R$'))
salário = float(input('Digite seu salário: R$'))
anos = int(input('Digite em quantos anos deve pagar a casa: '))
mensal = valor_casa / (anos * 12)
condição = 30 * salário / 100
if mensal > condição:
    print(f'A mensalidade deu R${mensal:.2f} e execedeu 30% do teu salário de R${salário:.2f} equivalentes a {condição:.2f}. Sendo assim o empréstimo foi negado! ')
else:
    print(f'A prestação deu R${mensal:.2f} e está dentro do limite de 30% do teu salário de {salário:.2f} equivalentes a {condição:.2f}. Portanto, o empréstimo foi aprovado! ')
