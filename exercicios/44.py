#Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu preço normal e condição de pagamento:
#À vista dinheiro/cheque: 10% de desconto
#À vista no cartão: 5% de desconto
#Em até 2x no cartão: preço normal
#3x ou mais no cartão: 20% de juros

valor_produto = float(input('Digite o valor do produto: R$'))
forma_pagamento = int(input('Escolha a forma de pagamento: \n[1] para à vista no dinheiro ou cheque com 10% de desconto \n[2] para à vista no cartão com 5% de desconto \n[3] para até 2x no cartão com preço nromal \n[4] para 3x ou mais no cartão com 20% de juros\nSua escolha: '))

if forma_pagamento == 1:
    print(f'O valor de R${valor_produto:.2f} com desconto de 10% fica R${valor_produto - (valor_produto * 10) / 100:.2f} ')
elif forma_pagamento == 2:
    print(f'O valor de R${valor_produto:.2f} com desconto de 5% fica R${valor_produto - (valor_produto * 5) / 100:.2f}')
elif forma_pagamento == 3:
    print(f'O valor de R${valor_produto:.2f} fica com seu preço normal! ')
elif forma_pagamento == 4:
    print(f'O valor de R${valor_produto:.2f} com juros de 20% fica R${valor_produto + (valor_produto * 20) / 100:.2f}')
else:
    print('Opção de pagamento inválida! ')
