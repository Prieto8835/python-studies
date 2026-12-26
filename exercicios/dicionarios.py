dados = {}
dados = {'nome': 'Pedro', 'idade': 25}
print(dados)
print(dados['nome'])
print(dados['idade'])
dados['sexo']  = 'M'
print(dados)
del dados['idade']
print(dados)
print('~'*40)

filme = {'título': 'Star Wars', 'ano': 1977, 'diretor': 'George Lucas'}
print(filme)
print(f'Valores: {filme.values()}')
print(f'Chaves: {filme.keys()}')
print(f'Itens: {filme.items()}')
print('~'*40)

for keys, values in filme.items():
    print(f'O {keys} é {values} ')
print('~'*40)

pessoas = {'nome': 'Alejandro', 'idade': 24, 'sexo': 'M'}
print(pessoas)
print(f'O {pessoas['nome']} tem {pessoas['idade']} anos de idade ')
print('~'*40)

brasil = []
estado1 = {'uf': 'Rio de Janeiro', 'sigla': 'RJ'}
estado2 = {'uf': 'São Paulo', 'sigla': 'SP'}
brasil.append(estado1)
brasil.append(estado2)

print(brasil)
print(brasil[0])
print(brasil[1])
print('~'*40)

for pos, valor in enumerate(brasil):
    #print(f'Na posição {pos} encontrei o valor {valor}')
    for valor in valor.items():
        print(valor)
print('~'*40)

print(brasil[1]['sigla'])
print(brasil[0]['uf'])
print('~'*40)

estados = dict()
brasil = list()
for c in range(0, 3):
    estados['uf'] = str(input('Unidade federativa: '))
    estados['sigla'] = str(input('Sigla do estado: '))
    brasil.append(estados.copy())
print(brasil)
