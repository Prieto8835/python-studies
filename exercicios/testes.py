S = "Alô Mundo"
print(S[0:5])

x = 'um tigre, dois tigres, três tigres'
pos = 0
while pos > -1:
    pos = x.find('tigre', pos)
    if pos >= 0:
        print(f'Posição {pos}')
        pos += 1
