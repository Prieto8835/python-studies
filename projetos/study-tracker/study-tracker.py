import os
import json

if os.path.exists('atividades_restantes.json'):
    
    with open('atividades_restantes.json', 'r') as arquivo:
        atividades_restantes = json.load(arquivo)
            
else:
    atividades_restantes = dict()
    atividades_restantes['mundo_3'] = {'Aulas': 4, 'Exercícios': 19}
    atividades_restantes['livro'] = {'Exercícios': 66}
    atividades_restantes['youtube'] = {'Aulas': 27, 'Lives': 7}

if os.path.exists('atividades_concluidas.json'):

    with open('atividades_concluidas.json', 'r') as arquivo:
        atividades_concluidas = json.load(arquivo)

else:
    atividades_concluidas = dict()
    atividades_concluidas['mundo_3'] = {'Aulas': 0, 'Exercícios': 0}
    atividades_concluidas['livro'] = {'Exercícios': 0}
    atividades_concluidas['youtube'] = {'Aulas': 0, 'Lives': 0}

while True:
    assunto = str()
    while assunto not in ('M', 'L', 'Y'):
        assunto = str(input('Qual assunto você estudou hoje? \n[M] Mundo 3 \n[L] Livro \n[Y] YouTube \nSua opção: ')).upper().strip()

        if assunto == 'M':
            if atividades_restantes['mundo_3']['Aulas'] == 0:
                print('Todas as aulas já foram concluídas! ')
            else:
                print(f'Quantidade de aulas disponíveis no mundo 3: {atividades_restantes['mundo_3']['Aulas']}')
                mundo_3_aulas = int(input('Digite quantas aulas você concluiu hoje: '))
                while mundo_3_aulas > atividades_restantes['mundo_3']['Aulas'] or mundo_3_aulas < 0:
                    mundo_3_aulas = int(input(f'Valor inválido! Você registrou um número maior de aulas das que tem disponível! Aulas disponíveis: {atividades_restantes['mundo_3']['Aulas']}. Digite novamente:  '))
                if mundo_3_aulas <= atividades_restantes['mundo_3']['Aulas']:
                    atividades_concluidas['mundo_3']['Aulas'] += mundo_3_aulas
                    atividades_restantes['mundo_3']['Aulas'] -= mundo_3_aulas
                    with open('atividades_concluidas.json', 'w') as arquivo:
                        json.dump(atividades_concluidas, arquivo, indent=4)
                    with open('atividades_restantes.json', 'w') as arquivo:
                        json.dump(atividades_restantes, arquivo, indent=4)
            
            if atividades_restantes['mundo_3']['Exercícios'] == 0:
                print('Todos os exercícios já foram concluídos! ')
            else:
                print(f'Quantidade de exercícios disponíveis no mundo 3: {atividades_restantes['mundo_3']['Exercícios']}')
                mundo_3_exercicios = int(input('Digite quntos exercícios você concluiu hoje: '))
                while mundo_3_exercicios > atividades_restantes['mundo_3']['Exercícios'] or mundo_3_exercicios < 0:
                    mundo_3_exercicios = int(input(f'Valor inválido! Você registrou um número maior de exercícios dos que tem disponível! Exercícios disponíveis: {atividades_restantes['mundo_3']['Exercícios']}. Digite novamente: '))
                if mundo_3_exercicios <= atividades_restantes['mundo_3']['Exercícios']:
                    atividades_concluidas['mundo_3']['Exercícios'] += mundo_3_exercicios
                    atividades_restantes['mundo_3']['Exercícios'] -= mundo_3_exercicios
                    with open('atividades_concluidas.json', 'w') as arquivo:
                        json.dump(atividades_concluidas, arquivo, indent=4)
                    with open('atividades_restantes.json', 'w') as arquivo:
                        json.dump(atividades_restantes, arquivo, indent=4)
            
        elif assunto == 'L':  
            if atividades_restantes['livro']['Exercícios'] == 0:
                print('Todos os exercícios já foram concluídos! ')
            else:
                print(f'Quantidade de exercícios disponíveis do livro: {atividades_restantes['livro']['Exercícios']}')
                livro_exercicios = int(input('Digite quantos exercícios você concluiu hoje: '))   
                while livro_exercicios > atividades_restantes['livro']['Exercícios'] or livro_exercicios < 0:
                    livro_exercicios = int(input(f'Valor inválido! Você registrou um número maior de exercícios dos que tem disponível! Exercícios disponíveis: {atividades_restantes['livro']['Exercícios']}. Digite novamente: '))
                if livro_exercicios <= atividades_restantes['livro']['Exercícios']:
                    atividades_concluidas['livro']['Exercícios'] += livro_exercicios
                    atividades_restantes['livro']['Exercícios'] -= livro_exercicios
                    with open('atividades_concluidas.json', 'w') as arquivo:
                        json.dump(atividades_concluidas, arquivo, indent=4)
                    with open('atividades_restantes.json', 'w') as arquivo:
                        json.dump(atividades_restantes, arquivo, indent=4)

        elif assunto == 'Y':    
            if atividades_restantes['youtube'] ['Aulas'] == 0:
                print('Todas as aulas já foram concluídas! ')
            else:
                print(f'Quantidade de aulas disponíveis no YouTube: {atividades_restantes['youtube']['Aulas']}')
                youtube_aulas = int(input('Digite quantas aulas você concluiu hoje: '))
                while youtube_aulas > atividades_restantes['youtube']['Aulas'] or youtube_aulas < 0:
                    youtube_aulas = int(input(f'Valor inválido! Você registrou um número maior de aulas das que tem disponível! Aulas disponíveis: {atividades_restantes['youtube']['Aulas']}. Digite novamente: '))
                if youtube_aulas <= atividades_restantes['youtube']['Aulas']:
                    atividades_concluidas['youtube']['Aulas'] += youtube_aulas
                    atividades_restantes['youtube']['Aulas'] -= youtube_aulas
                    with open('atividades_concluidas.json', 'w') as arquivo:
                        json.dump(atividades_concluidas, arquivo, indent=4)
                    with open('atividades_restantes.json', 'w') as arquivo:
                        json.dump(atividades_restantes, arquivo, indent=4)
                
            if atividades_restantes['youtube']['Lives'] == 0:
                print('Todas as lives já foram concluídas! ')
            else:
                print(f'Quantidade de lives disponíveis no YouTube: {atividades_restantes['youtube']['Lives']}')
                youtube_lives = int(input('Digite quantas lives você concluiu hoje: '))
                while youtube_lives > atividades_restantes['youtube']['Lives'] or youtube_lives < 0:
                    youtube_lives = int(input(f'Valor inválido! Você registrou um número maior de lives das que tem disponível! Lives disponíveis: {atividades_restantes['youtube']['Lives']}. Digite novamente: '))
                if youtube_lives <= atividades_restantes['youtube']['Lives']:
                    atividades_concluidas['youtube']['Lives'] += youtube_lives
                    atividades_restantes['youtube']['Lives'] -= youtube_lives
                    with open('atividades_concluidas.json', 'w') as arquivo:
                        json.dump(atividades_concluidas, arquivo, indent=4)
                    with open('atividades_restantes.json', 'w') as arquivo:
                        json.dump(atividades_restantes, arquivo, indent=4)
            
    continuar = str()
    while continuar not in ('S', 'N'):
        continuar = str(input('Quer continuar? [S/N]: ')).upper().strip()
    if continuar == 'N':
        break

#Porcentagens
percentual_mundo_3_exercicios = atividades_concluidas['mundo_3']['Exercícios'] / (atividades_concluidas['mundo_3']['Exercícios'] + atividades_restantes['mundo_3']['Exercícios']) * 100
percentual_mundo_3_aulas = atividades_concluidas['mundo_3']['Aulas'] / (atividades_concluidas['mundo_3']['Aulas'] + atividades_restantes['mundo_3']['Aulas']) * 100
percentual_livro = atividades_concluidas['livro']['Exercícios'] / (atividades_concluidas['livro']['Exercícios'] + atividades_restantes['livro']['Exercícios']) * 100
percentual_youtube_aulas = atividades_concluidas['youtube']['Aulas'] / (atividades_concluidas['youtube']['Aulas'] + atividades_restantes['youtube']['Aulas']) * 100
percentual_youtube_lives = atividades_concluidas['youtube']['Lives'] / (atividades_concluidas['youtube']['Lives'] + atividades_restantes['youtube']['Lives']) * 100

print('~'*40)
print('Percentuais de conclusão: ')
print('~'*40)
print('Mundo 3 - PYTHON\n')
print(f'Aulas: \nPlanejadas: {atividades_concluidas['mundo_3']['Aulas'] + atividades_restantes['mundo_3']['Aulas']} \nConcluídas: {atividades_concluidas['mundo_3']['Aulas']} \nRestantes: {atividades_restantes['mundo_3']['Aulas']} \nProgresso: {percentual_mundo_3_aulas:.2f}% \n')
print(f'Exercícios: \nPlanejados: {atividades_concluidas['mundo_3']['Exercícios'] + atividades_restantes['mundo_3']['Exercícios']} \nConcluídos: {atividades_concluidas['mundo_3']['Exercícios']} \nRestantes: {atividades_restantes['mundo_3']['Exercícios']} \nProgresso: {percentual_mundo_3_exercicios:.2f}% \n')

print('Livro \n')
print(f'Exercícios: \nPlanejados: {atividades_concluidas['livro']['Exercícios'] + atividades_restantes['livro']['Exercícios']} \nConcluídos: {atividades_concluidas['livro']['Exercícios']} \nRestantes: {atividades_restantes['livro']['Exercícios']} \nProgresso: {percentual_livro:.2f}% \n')

print('YouTube \n')
print(f'Aulas: \nPlanejadas: {atividades_concluidas['youtube']['Aulas'] + atividades_restantes['youtube']['Aulas']} \nConcluídas: {atividades_concluidas['youtube']['Aulas']} \nRestantes: {atividades_restantes['youtube']['Aulas']} \nProgresso: {percentual_youtube_aulas:.2f}% \n')
print(f'Lives: \nPlanejadas: {atividades_concluidas['youtube']['Lives'] + atividades_restantes['youtube']['Lives']} \nConcluídas: {atividades_concluidas['youtube']['Lives']} \nRestantes: {atividades_restantes['youtube']['Lives']} \nProgresso: {percentual_youtube_lives:.2f}% \n')
