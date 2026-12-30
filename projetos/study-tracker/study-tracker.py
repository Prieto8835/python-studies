import os
import json

#verifica se existe o arquivo atividades_restantes.json
if os.path.exists('atividades_restantes.json'):
    
    #se existir ele carrega esse arquivo
    with open('atividades_restantes.json', 'r') as arquivo:
        atividades_restantes = json.load(arquivo)

#caso não exista ele cria um dicionário com os valores já definidos
else:
    atividades_restantes = dict()

    # PYTHON
    atividades_restantes['mundo_3'] = {'Aulas': 4, 'Exercícios': 19}
    atividades_restantes['livro'] = {'Exercícios': 66}
    atividades_restantes['youtube'] = {'Aulas': 27, 'Lives': 7}

    # C
    atividades_restantes['c_m02'] = {'Aulas': 12, 'Exercícios': 8}
    atividades_restantes['c_m03'] = {'Aulas': 9, 'Exercícios': 8}
    atividades_restantes['c_yt'] = {'Aulas': 36}

    # LINUX
    atividades_restantes['linux_m03'] = {'Aulas': 15}
    atividades_restantes['linux_m04'] = {'Aulas': 10}
    atividades_restantes['linux_m05'] = {'Aulas': 15}

    # GIT
    atividades_restantes['git_estudonauta'] = {'Aulas': 9}
    atividades_restantes['git_yt'] = {'Aulas': 17}

    # I.A
    atividades_restantes['ia_vibecoding'] = {'Aulas': 29, 'Lives': 2, 'Aula na Íntegra': 1}
    atividades_restantes['ia_engenharia_contexto'] = {'Aulas': 19}
    atividades_restantes['ia_tarefas_complexas'] = {'Aulas': 16}

#verifica se existe o arquivo atividades_concluidas.json
if os.path.exists('atividades_concluidas.json'):

    #se existir ele carrega esse arquivo
    with open('atividades_concluidas.json', 'r') as arquivo:
        atividades_concluidas = json.load(arquivo)

#caso não exista ele cria um dicionário com os valores já definidos
else:
    atividades_concluidas = dict()

    # PYTHON
    atividades_concluidas['mundo_3'] = {'Aulas': 0, 'Exercícios': 0}
    atividades_concluidas['livro'] = {'Exercícios': 0}
    atividades_concluidas['youtube'] = {'Aulas': 0, 'Lives': 0}

    # C
    atividades_concluidas['c_m02'] = {'Aulas': 0, 'Exercícios': 0}
    atividades_concluidas['c_m03'] = {'Aulas': 0, 'Exercícios': 0}
    atividades_concluidas['c_yt'] = {'Aulas': 0}

    # LINUX
    atividades_concluidas['linux_m03'] = {'Aulas': 0}
    atividades_concluidas['linux_m04'] = {'Aulas': 0}
    atividades_concluidas['linux_m05'] = {'Aulas': 0}

    # GIT
    atividades_concluidas['git_estudonauta'] = {'Aulas': 0}
    atividades_concluidas['git_yt'] = {'Aulas': 0}

    # I.A
    atividades_concluidas['ia_vibecoding'] = {'Aulas': 0, 'Lives': 0, 'Aula na Íntegra': 0}
    atividades_concluidas['ia_engenharia_contexto'] = {'Aulas': 0}
    atividades_concluidas['ia_tarefas_complexas'] = {'Aulas': 0}

while True:
    materia = str()
    while materia not in ('P', 'C', 'L', 'G', 'I'):
        materia = str(input('Escolha a matéria que você estudou! \n[P] Python \n[C] C \n[L] Linux \n[G] Git e GitHub \n[I] Inteligência Artificial \nSua opção: ')).upper().strip()

        if materia == 'P':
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

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4)
                    
                    if atividades_restantes['mundo_3']['Exercícios'] == 0:
                        print('Todos os exercícios já foram concluídos! ')
                    else:
                        print(f'Quantidade de exercícios disponíveis no mundo 3: {atividades_restantes['mundo_3']['Exercícios']}')
                        mundo_3_exercicios = int(input('Digite quantos exercícios você concluiu hoje: '))
                        while mundo_3_exercicios > atividades_restantes['mundo_3']['Exercícios'] or mundo_3_exercicios < 0:
                            mundo_3_exercicios = int(input(f'Valor inválido! Você registrou um número maior de exercícios dos que tem disponível! Exercícios disponíveis: {atividades_restantes['mundo_3']['Exercícios']}. Digite novamente: '))
                        if mundo_3_exercicios <= atividades_restantes['mundo_3']['Exercícios']:
                            atividades_concluidas['mundo_3']['Exercícios'] += mundo_3_exercicios
                            atividades_restantes['mundo_3']['Exercícios'] -= mundo_3_exercicios

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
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

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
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

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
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

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4)

        elif materia == 'C':
            assunto = str()
            while assunto not in ('D', 'T', 'Y'):
                assunto = str(input('Qual assunto você estudou hoje? \n[D] Módulo 2 \n[T] Módulo 3 \n[Y] YouTube \nSua opção: ')).upper().strip()
            
                if assunto == 'D':
                    if atividades_restantes['c_m02']['Aulas'] == 0:
                        print('Todas as aulas já foram concluídas! ')
                    else:
                        print(f'Quantidade de aulas disponíveis no Módulo 2: {atividades_restantes['c_m02']['Aulas']}')
                        c_mundo02_aulas = int(input('Digite quantas aulas você concluiu hoje: '))
                        while c_mundo02_aulas > atividades_restantes['c_m02']['Aulas'] or c_mundo02_aulas < 0:
                            c_mundo02_aulas = int(input(f'Valor inválido! Você registrou um número maior de aulas das que tem disponível! Aulas disponíveis: {atividades_restantes['c_m02']['Aulas']}. Digite novamente:  '))
                        if c_mundo02_aulas <= atividades_restantes['c_m02']['Aulas']:
                            atividades_concluidas['c_m02']['Aulas'] += c_mundo02_aulas
                            atividades_restantes['c_m02']['Aulas'] -= c_mundo02_aulas

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4)
                    
                    if atividades_restantes['c_m02']['Exercícios'] == 0:
                        print('Todos os exercícios já foram concluídos! ')
                    else:
                        print(f'Quantidade de exercícios disponíveis no módulo 2: {atividades_restantes['c_m02']['Exercícios']}')
                        c_mundo02_exercicios = int(input('Digite quantos exercícios você concluiu hoje: '))
                        while c_mundo02_exercicios > atividades_restantes['c_m02']['Exercícios'] or c_mundo02_exercicios < 0:
                            c_mundo02_exercicios = int(input(f'Valor inválido! Você registrou um número maior de exercícios dos que tem disponível! Exercícios disponíveis: {atividades_restantes['c_m02']['Exercícios']}. Digite novamente: '))
                        if c_mundo02_exercicios <= atividades_restantes['c_m02']['Exercícios']:
                            atividades_concluidas['c_m02']['Exercícios'] += c_mundo02_exercicios
                            atividades_restantes['c_m02']['Exercícios'] -= c_mundo02_exercicios

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4) 

                elif assunto == 'T':

                    if atividades_restantes['c_m03']['Aulas'] == 0:
                        print('Todas as aulas já foram concluídas! ')
                    else:
                        print(f'Quantidade de aulas disponíveis no módulo 3: {atividades_restantes['c_m03']['Aulas']}')
                        c_mundo03_aulas = int(input('Digite quantas aulas você concluiu hoje: '))
                        while c_mundo03_aulas > atividades_restantes['c_m03']['Aulas'] or c_mundo03_aulas < 0:
                            c_mundo03_aulas = int(input(f'Valor inválido! Você registrou um número maior de aulas das que tem disponível! Aulas disponíveis: {atividades_restantes['c_m03']['Aulas']}. Digite novamente:  '))
                        if c_mundo03_aulas <= atividades_restantes['c_m03']['Aulas']:
                            atividades_concluidas['c_m03']['Aulas'] += c_mundo03_aulas
                            atividades_restantes['c_m03']['Aulas'] -= c_mundo03_aulas

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4)
                    
                    if atividades_restantes['c_m03']['Exercícios'] == 0:
                        print('Todos os exercícios já foram concluídos! ')
                    else:
                        print(f'Quantidade de exercícios disponíveis no módulo 3: {atividades_restantes['c_m03']['Exercícios']}')
                        c_mundo03_exercicios = int(input('Digite quantos exercícios você concluiu hoje: '))
                        while c_mundo03_exercicios > atividades_restantes['c_m03']['Exercícios'] or c_mundo03_exercicios < 0:
                            c_mundo03_exercicios = int(input(f'Valor inválido! Você registrou um número maior de exercícios dos que tem disponível! Exercícios disponíveis: {atividades_restantes['c_m03']['Exercícios']}. Digite novamente: '))
                        if c_mundo03_exercicios <= atividades_restantes['c_m03']['Exercícios']:
                            atividades_concluidas['c_m03']['Exercícios'] += c_mundo03_exercicios
                            atividades_restantes['c_m03']['Exercícios'] -= c_mundo03_exercicios

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4)                                      
    
                elif assunto == 'Y':   

                    if atividades_restantes['c_yt']['Aulas'] == 0:
                        print('Todas as aulas já foram concluídas! ')
                    else:
                        print(f'Quantidade de aulas disponíveis no YouTube: {atividades_restantes['c_yt']['Aulas']}')
                        c_yt_aulas = int(input('Digite quantas aulas você concluiu hoje: '))
                        while c_yt_aulas > atividades_restantes['c_yt']['Aulas'] or c_yt_aulas < 0:
                            c_yt_aulas = int(input(f'Valor inválido! Você registrou um número maior de aulas das que tem disponível! Aulas disponíveis: {atividades_restantes['c_yt']['Aulas']}. Digite novamente:  '))
                        if c_yt_aulas <= atividades_restantes['c_yt']['Aulas']:
                            atividades_concluidas['c_yt']['Aulas'] += c_yt_aulas
                            atividades_restantes['c_yt']['Aulas'] -= c_yt_aulas

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4)

        elif materia == 'L':
            assunto = str()
            while assunto not in ('T', 'Q', 'C'):
                assunto = str(input('Qual assunto você estudou hoje? \n[T] Módulo 3 \n[Q] Módulo 4 \n[C] Módulo 5 \nSua opção: ')).upper().strip()

                if assunto == 'T':
                    
                    if atividades_restantes['linux_m03']['Aulas'] == 0:
                        print('Todas as aulas já foram concluídas! ')
                    else:
                        print(f'Quantidade de aulas disponíveis no módulo 3: {atividades_restantes['linux_m03']['Aulas']}')
                        linux_m03_aulas = int(input('Digite quantas aulas você concluiu hoje: '))
                        while linux_m03_aulas > atividades_restantes['linux_m03']['Aulas'] or linux_m03_aulas < 0:
                            linux_m03_aulas = int(input(f'Valor inválido! Você registrou um número maior de aulas das que tem disponível! Aulas disponíveis: {atividades_restantes['linux_m03']['Aulas']}. Digite novamente:  '))
                        if linux_m03_aulas <= atividades_restantes['linux_m03']['Aulas']:
                            atividades_concluidas['linux_m03']['Aulas'] += linux_m03_aulas
                            atividades_restantes['linux_m03']['Aulas'] -= linux_m03_aulas

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4)

                elif assunto == 'Q':
                    if atividades_restantes['linux_m04']['Aulas'] == 0:
                        print('Todas as aulas já foram concluídas! ')
                    else:
                        print(f'Quantidade de aulas disponíveis no módulo 4: {atividades_restantes['linux_m04']['Aulas']}')
                        linux_m04_aulas = int(input('Digite quantas aulas você concluiu hoje: '))
                        while linux_m04_aulas > atividades_restantes['linux_m04']['Aulas'] or linux_m04_aulas < 0:
                            linux_m04_aulas = int(input(f'Valor inválido! Você registrou um número maior de aulas das que tem disponível! Aulas disponíveis: {atividades_restantes['linux_m04']['Aulas']}. Digite novamente:  '))
                        if linux_m04_aulas <= atividades_restantes['linux_m04']['Aulas']:
                            atividades_concluidas['linux_m04']['Aulas'] += linux_m04_aulas
                            atividades_restantes['linux_m04']['Aulas'] -= linux_m04_aulas

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4)

                elif assunto == 'C':
                    if atividades_restantes['linux_m05']['Aulas'] == 0:
                        print('Todas as aulas já foram concluídas! ')
                    else:
                        print(f'Quantidade de aulas disponíveis no módulo 5: {atividades_restantes['linux_m05']['Aulas']}')
                        linux_m05_aulas = int(input('Digite quantas aulas você concluiu hoje: '))
                        while linux_m05_aulas > atividades_restantes['linux_m05']['Aulas'] or linux_m05_aulas < 0:
                            linux_m05_aulas = int(input(f'Valor inválido! Você registrou um número maior de aulas das que tem disponível! Aulas disponíveis: {atividades_restantes['linux_m05']['Aulas']}. Digite novamente:  '))
                        if linux_m05_aulas <= atividades_restantes['linux_m05']['Aulas']:
                            atividades_concluidas['linux_m05']['Aulas'] += linux_m05_aulas
                            atividades_restantes['linux_m05']['Aulas'] -= linux_m05_aulas

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4)

        elif materia == 'G':
            assunto = str()
            while assunto not in ('E', 'Y'):
                assunto = str(input('Qual assunto você estudou hoje? \n[E] Estudonauta \n[Y] YouTube \nSua opção: ')).upper().strip()

                if assunto == 'E':

                    if atividades_restantes['git_estudonauta']['Aulas'] == 0:
                        print('Todas as aulas já foram concluídas! ')
                    else:
                        print(f'Quantidade de aulas disponíveis no estudonauta: {atividades_restantes['git_estudonauta']['Aulas']}')
                        git_estudonauta_aulas = int(input('Digite quantas aulas você concluiu hoje: '))
                        while git_estudonauta_aulas > atividades_restantes['git_estudonauta']['Aulas'] or git_estudonauta_aulas < 0:
                            git_estudonauta_aulas = int(input(f'Valor inválido! Você registrou um número maior de aulas das que tem disponível! Aulas disponíveis: {atividades_restantes['git_estudonauta']['Aulas']}. Digite novamente:  '))
                        if git_estudonauta_aulas <= atividades_restantes['git_estudonauta']['Aulas']:
                            atividades_concluidas['git_estudonauta']['Aulas'] += git_estudonauta_aulas
                            atividades_restantes['git_estudonauta']['Aulas'] -= git_estudonauta_aulas

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4)

                elif assunto == 'Y':
                    if atividades_restantes['git_yt']['Aulas'] == 0:
                        print('Todas as aulas já foram concluídas! ')
                    else:
                        print(f'Quantidade de aulas disponíveis no YouTube: {atividades_restantes['git_yt']['Aulas']}')
                        git_yt_aulas = int(input('Digite quantas aulas você concluiu hoje: '))
                        while git_yt_aulas > atividades_restantes['git_yt']['Aulas'] or git_yt_aulas < 0:
                            git_yt_aulas = int(input(f'Valor inválido! Você registrou um número maior de aulas das que tem disponível! Aulas disponíveis: {atividades_restantes['git_yt']['Aulas']}. Digite novamente:  '))
                        if git_yt_aulas <= atividades_restantes['git_yt']['Aulas']:
                            atividades_concluidas['git_yt']['Aulas'] += git_yt_aulas
                            atividades_restantes['git_yt']['Aulas'] -= git_yt_aulas

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4)

        elif materia == 'I':
            assunto = str()
            while assunto not in ('V', 'E', 'T'):
                assunto = str(input('Qual assunto você estudou hoje? \n[V] Vibe Coding \n[E] Engenharia de Contexto \n[T] Tarefas Complexas \nSua opção: ')).upper().strip()

                if assunto == 'V':

                    if atividades_restantes['ia_vibecoding']['Aulas'] == 0:
                        print('Todas as aulas já foram concluídas! ')
                    else:
                        print(f'Quantidade de aulas disponíveis no vibe coding: {atividades_restantes['ia_vibecoding']['Aulas']}')
                        ia_vibecoding_aulas = int(input('Digite quantas aulas você concluiu hoje: '))
                        while ia_vibecoding_aulas > atividades_restantes['ia_vibecoding']['Aulas'] or ia_vibecoding_aulas < 0:
                            ia_vibecoding_aulas = int(input(f'Valor inválido! Você registrou um número maior de aulas das que tem disponível! Aulas disponíveis: {atividades_restantes['ia_vibecoding']['Aulas']}. Digite novamente:  '))
                        if ia_vibecoding_aulas <= atividades_restantes['ia_vibecoding']['Aulas']:
                            atividades_concluidas['ia_vibecoding']['Aulas'] += ia_vibecoding_aulas
                            atividades_restantes['ia_vibecoding']['Aulas'] -= ia_vibecoding_aulas

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4)
                
                    if atividades_restantes['ia_vibecoding']['Lives'] == 0:
                        print('Todas as lives já foram concluídas! ')
                    else:
                        print(f'Quantidade de lives disponíveis no vibe coding: {atividades_restantes['ia_vibecoding']['Lives']}')
                        ia_vibecoding_lives = int(input('Digite quantas lives você concluiu hoje: '))
                        while ia_vibecoding_lives > atividades_restantes['ia_vibecoding']['Lives'] or ia_vibecoding_lives < 0:
                            ia_vibecoding_lives = int(input(f'Valor inválido! Você registrou um número maior de lives das que tem disponível! Aulas disponíveis: {atividades_restantes['ia_vibecoding']['Lives']}. Digite novamente:  '))
                        if ia_vibecoding_lives <= atividades_restantes['ia_vibecoding']['Lives']:
                            atividades_concluidas['ia_vibecoding']['Lives'] += ia_vibecoding_lives
                            atividades_restantes['ia_vibecoding']['Lives'] -= ia_vibecoding_lives

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4)

                    if atividades_restantes['ia_vibecoding']['Aula na Íntegra'] == 0:
                        print('Todas as aulas na íntegra já foram concluídas! ')
                    else:
                        print(f'Quantidade de aulas na íntegra disponíveis no vibe coding: {atividades_restantes['ia_vibecoding']['Aula na Íntegra']}')
                        ia_vibecoding_integra = int(input('Digite quantas aulas na íntegra você concluiu hoje: '))
                        while ia_vibecoding_integra > atividades_restantes['ia_vibecoding']['Aula na Íntegra'] or ia_vibecoding_integra < 0:
                            ia_vibecoding_integra = int(input(f'Valor inválido! Você registrou um número maior de aulas na íntegra das que tem disponível! Aulas disponíveis: {atividades_restantes['ia_vibecoding']['Aula na Íntegra']}. Digite novamente:  '))
                        if ia_vibecoding_integra <= atividades_restantes['ia_vibecoding']['Aula na Íntegra']:
                            atividades_concluidas['ia_vibecoding']['Aula na Íntegra'] += ia_vibecoding_integra
                            atividades_restantes['ia_vibecoding']['Aula na Íntegra'] -= ia_vibecoding_integra

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4)

                elif assunto == 'E':

                    if atividades_restantes['ia_engenharia_contexto']['Aulas'] == 0:
                        print('Todas as aulas já foram concluídas! ')
                    else:
                        print(f'Quantidade de aulas disponíveis na engenharia de contexto: {atividades_restantes['ia_engenharia_contexto']['Aulas']}')
                        ia_engenharia_contexto = int(input('Digite quantas aulas você concluiu hoje: '))
                        while ia_engenharia_contexto > atividades_restantes['ia_engenharia_contexto']['Aulas'] or ia_engenharia_contexto < 0:
                            ia_engenharia_contexto = int(input(f'Valor inválido! Você registrou um número maior de aulas das que tem disponível! Aulas disponíveis: {atividades_restantes['ia_engenharia_contexto']['Aulas']}. Digite novamente:  '))
                        if ia_engenharia_contexto <= atividades_restantes['ia_engenharia_contexto']['Aulas']:
                            atividades_concluidas['ia_engenharia_contexto']['Aulas'] += ia_engenharia_contexto
                            atividades_restantes['ia_engenharia_contexto']['Aulas'] -= ia_engenharia_contexto

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4) 

                elif assunto == 'T':

                    if atividades_restantes['ia_tarefas_complexas']['Aulas'] == 0:
                        print('Todas as aulas já foram concluídas! ')
                    else:
                        print(f'Quantidade de aulas disponíveis de tarefas complexas: {atividades_restantes['ia_tarefas_complexas']['Aulas']}')
                        ia_tarefas_complexas = int(input('Digite quantas aulas você concluiu hoje: '))
                        while ia_tarefas_complexas > atividades_restantes['ia_tarefas_complexas']['Aulas'] or ia_tarefas_complexas < 0:
                            ia_tarefas_complexas = int(input(f'Valor inválido! Você registrou um número maior de aulas das que tem disponível! Aulas disponíveis: {atividades_restantes['ia_tarefas_complexas']['Aulas']}. Digite novamente:  '))
                        if ia_tarefas_complexas <= atividades_restantes['ia_tarefas_complexas']['Aulas']:
                            atividades_concluidas['ia_tarefas_complexas']['Aulas'] += ia_tarefas_complexas
                            atividades_restantes['ia_tarefas_complexas']['Aulas'] -= ia_tarefas_complexas

                            #ele faz uma atualização nos dados do arquivo atividades_concluidas.json
                            with open('atividades_concluidas.json', 'w') as arquivo:
                                json.dump(atividades_concluidas, arquivo, indent=4)
                            #ele faz uma atualização nos dados do arquivo atividades_restantes.json
                            with open('atividades_restantes.json', 'w') as arquivo:
                                json.dump(atividades_restantes, arquivo, indent=4) 

    continuar = str()
    while continuar not in ('S', 'N'):
        continuar = str(input('Quer continuar? [S/N]: ')).upper().strip()
    if continuar == 'N':
        break

if True:
# CÁLCULO DAS PORCENTAGENS
    if True:
    # PYTHON
        # MUNDO 3
        percentual_mundo_3_exercicios = atividades_concluidas['mundo_3']['Exercícios'] / (atividades_concluidas['mundo_3']['Exercícios'] + atividades_restantes['mundo_3']['Exercícios']) * 100
        percentual_mundo_3_aulas = atividades_concluidas['mundo_3']['Aulas'] / (atividades_concluidas['mundo_3']['Aulas'] + atividades_restantes['mundo_3']['Aulas']) * 100

        # LIVRO
        percentual_livro = atividades_concluidas['livro']['Exercícios'] / (atividades_concluidas['livro']['Exercícios'] + atividades_restantes['livro']['Exercícios']) * 100

        # YOUTUBE
        percentual_youtube_aulas = atividades_concluidas['youtube']['Aulas'] / (atividades_concluidas['youtube']['Aulas'] + atividades_restantes['youtube']['Aulas']) * 100
        percentual_youtube_lives = atividades_concluidas['youtube']['Lives'] / (atividades_concluidas['youtube']['Lives'] + atividades_restantes['youtube']['Lives']) * 100

    if True:
    # C   
        # M02    
        percentual_c_m02_aulas = atividades_concluidas['c_m02']['Aulas'] / (atividades_concluidas['c_m02']['Aulas'] + atividades_restantes['c_m02']['Aulas']) * 100
        percentual_c_m02_exercicios = atividades_concluidas['c_m02']['Exercícios'] / (atividades_concluidas['c_m02']['Exercícios'] + atividades_restantes['c_m02']['Exercícios']) * 100

        # M03
        percentual_c_m03_aulas = atividades_concluidas['c_m03']['Aulas'] / (atividades_concluidas['c_m03']['Aulas'] + atividades_restantes['c_m03']['Aulas']) * 100
        percentual_c_m03_exercicios = atividades_concluidas['c_m03']['Exercícios'] / (atividades_concluidas['c_m03']['Exercícios'] + atividades_restantes['c_m03']['Exercícios']) * 100

        # YOUTUBE
        percentual_c_yt_aulas = atividades_concluidas['c_yt']['Aulas'] / (atividades_concluidas['c_yt']['Aulas'] + atividades_restantes['c_yt']['Aulas']) * 100

    if True:
    # LINUX
        # M03
        percentual_linux_m03_aulas = atividades_concluidas['linux_m03']['Aulas'] / (atividades_concluidas['linux_m03']['Aulas'] + atividades_restantes['linux_m03']['Aulas']) * 100

        # M04
        percentual_linux_m04_aulas = atividades_concluidas['linux_m04']['Aulas'] / (atividades_concluidas['linux_m04']['Aulas'] + atividades_restantes['linux_m04']['Aulas']) * 100

        # M05
        percentual_linux_m05_aulas = atividades_concluidas['linux_m05']['Aulas'] / (atividades_concluidas['linux_m05']['Aulas'] + atividades_restantes['linux_m05']['Aulas']) * 100

    if True:
    # GIT E GITHUB
        # ESTUDONAUTA
        percentual_git_estudonauta_aulas = atividades_concluidas['git_estudonauta']['Aulas'] / (atividades_concluidas['git_estudonauta']['Aulas'] + atividades_restantes['git_estudonauta']['Aulas']) * 100

        # YOUTUBE
        percentual_git_yt_aulas = atividades_concluidas['git_yt']['Aulas'] / (atividades_concluidas['git_yt']['Aulas'] + atividades_restantes['git_yt']['Aulas']) * 100

    if True:
    # I.A
        # VIBE CODING
        percentual_ia_vibecoding_aulas = atividades_concluidas['ia_vibecoding']['Aulas'] / (atividades_concluidas['ia_vibecoding']['Aulas'] + atividades_restantes['ia_vibecoding']['Aulas']) * 100
        percentual_ia_vibecoding_lives = atividades_concluidas['ia_vibecoding']['Lives'] / (atividades_concluidas['ia_vibecoding']['Lives'] + atividades_restantes['ia_vibecoding']['Lives']) * 100
        percentual_ia_vibecoding_integra = atividades_concluidas['ia_vibecoding']['Aula na Íntegra'] / (atividades_concluidas['ia_vibecoding']['Aula na Íntegra'] + atividades_restantes['ia_vibecoding']['Aula na Íntegra']) * 100

        # ENGENHARIA DE CONTEXTO
        percentual_ia_engenharia_contexto = atividades_concluidas['ia_engenharia_contexto']['Aulas'] / (atividades_concluidas['ia_engenharia_contexto']['Aulas'] + atividades_restantes['ia_engenharia_contexto']['Aulas']) * 100

        # TAREFAS COMPLEXAS
        percentual_ia_tarefas_complexas = atividades_concluidas['ia_tarefas_complexas']['Aulas'] / (atividades_concluidas['ia_tarefas_complexas']['Aulas'] + atividades_restantes['ia_tarefas_complexas']['Aulas']) * 100

print('~'*40)
print('Percentuais de conclusão: ')
print('~'*40)

while True:
    escolha = str()
    while escolha not in ('P', 'C', 'L', 'G', 'I'):
        escolha = str(input('Escolha a matéria para exibir o progresso! \n[P] Python \n[C] C \n[L] Linux \n[G] Git e GitHub \n[I] Inteligência Artificial \nSua opção: ')).upper().strip()

        if escolha == 'P':
            # MUNDO 3
            print('\nPython')
            print('\nMundo 3')
            print(f'Aulas: \n     Planejadas: {atividades_concluidas['mundo_3']['Aulas'] + atividades_restantes['mundo_3']['Aulas']} \n     Concluídas: {atividades_concluidas['mundo_3']['Aulas']} \n     Restantes: {atividades_restantes['mundo_3']['Aulas']} \n     Progresso: {percentual_mundo_3_aulas:.2f}% \n')
            print(f'Exercícios: \n     Planejados: {atividades_concluidas['mundo_3']['Exercícios'] + atividades_restantes['mundo_3']['Exercícios']} \n     Concluídos: {atividades_concluidas['mundo_3']['Exercícios']} \n     Restantes: {atividades_restantes['mundo_3']['Exercícios']} \n     Progresso: {percentual_mundo_3_exercicios:.2f}% \n')

            # LIVRO
            print('Livro ')
            print(f'Exercícios: \n     Planejados: {atividades_concluidas['livro']['Exercícios'] + atividades_restantes['livro']['Exercícios']} \n     Concluídos: {atividades_concluidas['livro']['Exercícios']} \n     Restantes: {atividades_restantes['livro']['Exercícios']} \n     Progresso: {percentual_livro:.2f}% \n')

            # YOUTUBE
            print('YouTube ')
            print(f'Aulas: \n     Planejadas: {atividades_concluidas['youtube']['Aulas'] + atividades_restantes['youtube']['Aulas']} \n     Concluídas: {atividades_concluidas['youtube']['Aulas']} \n     Restantes: {atividades_restantes['youtube']['Aulas']} \n     Progresso: {percentual_youtube_aulas:.2f}% \n')
            print(f'Lives: \n     Planejadas: {atividades_concluidas['youtube']['Lives'] + atividades_restantes['youtube']['Lives']} \n     Concluídas: {atividades_concluidas['youtube']['Lives']} \n     Restantes: {atividades_restantes['youtube']['Lives']} \n     Progresso: {percentual_youtube_lives:.2f}% \n')

        elif escolha == 'C':
            # MÓDULO 2
            print('\nC \nMódulo 2')
            print(f'Aulas: \n     Planejadas: {atividades_concluidas['c_m02']['Aulas'] + atividades_restantes['c_m02']['Aulas']} \n     Concluídas: {atividades_concluidas['c_m02']['Aulas']} \n     Restantes: {atividades_restantes['c_m02']['Aulas']} \n     Progresso: {percentual_c_m02_aulas:.2f}% \n')
            print(f'Exercícios: \n     Planejados: {atividades_concluidas['c_m02']['Exercícios'] + atividades_restantes['c_m02']['Exercícios']} \n     Concluídos: {atividades_concluidas['c_m02']['Exercícios']} \n     Restantes: {atividades_restantes['c_m02']['Exercícios']} \n     Progresso: {percentual_c_m02_exercicios:.2f}% \n')

            # MÓDULO 3
            print('Módulo 3')
            print(f'Aulas: \n     Planejadas: {atividades_concluidas['c_m03']['Aulas'] + atividades_restantes['c_m03']['Aulas']} \n     Concluídas: {atividades_concluidas['c_m03']['Aulas']} \n     Restantes: {atividades_restantes['c_m03']['Aulas']} \n     Progresso: {percentual_c_m03_aulas:.2f}% \n')
            print(f'Exercícios: \n     Planejados: {atividades_concluidas['c_m03']['Exercícios'] + atividades_restantes['c_m03']['Exercícios']} \n     Concluídos: {atividades_concluidas['c_m03']['Exercícios']} \n     Restantes: {atividades_restantes['c_m03']['Exercícios']} \n     Progresso: {percentual_c_m03_exercicios:.2f}% \n')

            # YOUTUBE
            print('YouTube')
            print(f'Aulas: \n     Planejadas: {atividades_concluidas['c_yt']['Aulas'] + atividades_restantes['c_yt']['Aulas']} \n     Concluídas: {atividades_concluidas['c_yt']['Aulas']} \n     Restantes: {atividades_restantes['c_yt']['Aulas']} \n     Progresso: {percentual_c_yt_aulas:.2f}% \n')

        elif escolha == 'L':
            # MÓDULO 3
            print('\nLinux\nMódulo 3')
            print(f'Aulas: \n     Planejadas: {atividades_concluidas['linux_m03']['Aulas'] + atividades_restantes['linux_m03']['Aulas']} \n     Concluídas: {atividades_concluidas['linux_m03']['Aulas']} \n     Restantes: {atividades_restantes['linux_m03']['Aulas']} \n     Progresso: {percentual_linux_m03_aulas:.2f}% \n')

            # MÓDULO 4
            print('Módulo 4')
            print(f'Aulas: \n     Planejadas: {atividades_concluidas['linux_m04']['Aulas'] + atividades_restantes['linux_m04']['Aulas']} \n     Concluídas: {atividades_concluidas['linux_m04']['Aulas']} \n     Restantes: {atividades_restantes['linux_m04']['Aulas']} \n     Progresso: {percentual_linux_m04_aulas:.2f}% \n')

            # MÓDULO 5
            print('Módulo 5')
            print(f'Aulas: \n     Planejadas: {atividades_concluidas['linux_m05']['Aulas'] + atividades_restantes['linux_m05']['Aulas']} \n     Concluídas: {atividades_concluidas['linux_m05']['Aulas']} \n     Restantes: {atividades_restantes['linux_m05']['Aulas']} \n     Progresso: {percentual_linux_m05_aulas:.2f}% \n')

        elif escolha == 'G':
            # ESTUDONAUTA
            print('\nGit e GitHub \nEstudonauta')
            print(f'Aulas: \n     Planejadas: {atividades_concluidas['git_estudonauta']['Aulas'] + atividades_restantes['git_estudonauta']['Aulas']} \n     Concluídas: {atividades_concluidas['git_estudonauta']['Aulas']} \n     Restantes: {atividades_restantes['git_estudonauta']['Aulas']} \n     Progresso: {percentual_git_estudonauta_aulas:.2f}% \n')

            # YOUTUBE
            print('YouTube')
            print(f'Aulas: \n     Planejadas: {atividades_concluidas['git_yt']['Aulas'] + atividades_restantes['git_yt']['Aulas']} \n     Concluídas: {atividades_concluidas['git_yt']['Aulas']} \n     Restantes: {atividades_restantes['git_yt']['Aulas']} \n     Progresso: {percentual_git_yt_aulas:.2f}% \n')

        elif escolha == 'I':
            # VIBE CODING
            print(' \nInteligência Artificial \nVibe Coding')
            print(f'Aulas: \n     Planejadas: {atividades_concluidas['ia_vibecoding']['Aulas'] + atividades_restantes['ia_vibecoding']['Aulas']} \n     Concluídas: {atividades_concluidas['ia_vibecoding']['Aulas']} \n     Restantes: {atividades_restantes['ia_vibecoding']['Aulas']} \n     Progresso: {percentual_ia_vibecoding_aulas:.2f}% \n')
            print(f'Lives: \n     Planejadas: {atividades_concluidas['ia_vibecoding']['Lives'] + atividades_restantes['ia_vibecoding']['Lives']} \n     Concluídas: {atividades_concluidas['ia_vibecoding']['Lives']} \n     Restantes: {atividades_restantes['ia_vibecoding']['Lives']} \n     Progresso: {percentual_ia_vibecoding_lives:.2f}% \n')
            print(f'Aula na Íntegra: \n     Planejadas: {atividades_concluidas['ia_vibecoding']['Aula na Íntegra'] + atividades_restantes['ia_vibecoding']['Aula na Íntegra']} \n     Concluídas: {atividades_concluidas['ia_vibecoding']['Aula na Íntegra']} \n     Restantes: {atividades_restantes['ia_vibecoding']['Aula na Íntegra']} \n     Progresso: {percentual_ia_vibecoding_integra:.2f}% \n')

            print('Engenharia de Contexto')
            # ENGENHARIA DE CONTEXTO
            print(f'Aulas: \n     Planejadas: {atividades_concluidas['ia_engenharia_contexto']['Aulas'] + atividades_restantes['ia_engenharia_contexto']['Aulas']} \n     Concluídas: {atividades_concluidas['ia_engenharia_contexto']['Aulas']} \n     Restantes: {atividades_restantes['ia_engenharia_contexto']['Aulas']} \n     Progresso: {percentual_ia_engenharia_contexto:.2f}% \n')

            print('Tarefas Complexas')
            #TAREFAS COMPLEXAS
            print(f'Aulas: \n     Planejadas: {atividades_concluidas['ia_tarefas_complexas']['Aulas'] + atividades_restantes['ia_tarefas_complexas']['Aulas']} \n     Concluídas: {atividades_concluidas['ia_tarefas_complexas']['Aulas']} \n     Restantes: {atividades_restantes['ia_tarefas_complexas']['Aulas']} \n     Progresso: {percentual_ia_tarefas_complexas:.2f}% \n')

    continuar = str()
    while continuar not in ('S', 'N'):
        continuar = str(input('Quer continuar? [S/N]: ')).upper().strip()
    if continuar == 'N':
        break
