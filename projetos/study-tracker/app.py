import streamlit as st
import json
import os

st.set_page_config(
    page_title="Planejamento de Estudos",
    page_icon="📚",
    layout="wide"
)

st.sidebar.title("📚 Study Tracker")

pagina = st.sidebar.radio(
    "Navegação",
    ["Home", "Dashboard", "Disciplinas", "Registrar atividades", "Relatórios", "Configurações"]
)

if os.path.exists("atividades_concluidas.json"):
    with open("atividades_concluidas.json", "r") as arquivo:
        atividades_concluidas = json.load(arquivo)

if os.path.exists("atividades_restantes.json"):
    with open("atividades_restantes.json", "r") as arquivo:
        atividades_restantes = json.load(arquivo)

#PYTHON

    # MUNDO 3
    concluidas_mundo_3 = atividades_concluidas['mundo_3']['Aulas'] + atividades_concluidas['mundo_3']['Exercícios']
    restantes_mundo_3 = atividades_restantes['mundo_3']['Aulas'] + atividades_restantes['mundo_3']['Exercícios']
    planejadas_mundo_3 = concluidas_mundo_3 + restantes_mundo_3
    progresso_mundo_3 = (concluidas_mundo_3 / planejadas_mundo_3) * 100

    # LIVRO
    concluidas_livro = atividades_concluidas['livro']['Exercícios']
    restantes_livro = atividades_restantes['livro']['Exercícios']
    planejadas_livro = concluidas_livro + restantes_livro
    progresso_livro = (concluidas_livro / planejadas_livro) * 100

    # YOUTUBE
    concluidas_youtube = atividades_concluidas['youtube']['Aulas'] + atividades_concluidas['youtube']['Lives']
    restantes_youtube = atividades_restantes['youtube']['Aulas'] + atividades_restantes['youtube']['Lives']
    planejadas_youtube = concluidas_youtube + restantes_youtube
    progresso_youtube = (concluidas_youtube / planejadas_youtube) * 100

    # TOTAL
    total_planejadas_python = planejadas_livro + planejadas_mundo_3 + planejadas_youtube
    total_concluidas_python = concluidas_livro + concluidas_mundo_3 + concluidas_youtube
    total_restantes_python = restantes_livro + restantes_mundo_3 + restantes_youtube
    total_progresso_python = (total_concluidas_python / total_planejadas_python) * 100

if pagina == "Home":
    st.title("📚 Planejamento de Estudos!")
    st.write("Bem-vindo ao seu painel de estudos!")
    st.subheader("Meu planejamento de estudos")
    st.info("Sua jornada de aprendizagem começa aqui!")

elif pagina == "Dashboard":
    st.title("📊 Dashboard")
    st.write("Visão geral do seu planejamento de estudos.")
    disciplina = st.selectbox(
        "Selecione a disciplina",
        ["Python", "C", "Linux", "Git e GitHub", "IA"]
    )

    if disciplina == "Python":

        fonte = st.selectbox(
            "Fonte de estudo",
            ["Mundo 3", "Livro", "YouTube"]
        )

        if fonte == "Mundo 3":
            atividades = ["Aulas", "Exercícios"]

        elif fonte == "Livro":
            atividades = ["Exercícios"]

        elif fonte == "YouTube":
            atividades = ["Aulas", "Lives"]

        atividade = st.selectbox(
            "Tipo de atividade",
            atividades
        )

        # CONSULTAR OS DADOS DA ATIVIDADE SELECIONADA
        chave_fonte = fonte.lower().replace(" ", "_")

        concluidas_atividade = atividades_concluidas[chave_fonte][atividade]
        restantes_atividade = atividades_restantes[chave_fonte][atividade]

        # CALCULAR O PROGRESSO DA ATIVIDADE
        planejadas_atividade = concluidas_atividade + restantes_atividade
        progresso_atividade = (concluidas_atividade / planejadas_atividade) * 100

        # EXIBIR RESULTADOS
        st.divider()
        st.header("Python")
        st.subheader(f"{fonte} — {atividade}")

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Planejadas", planejadas_atividade)
        col2.metric("Concluídas", concluidas_atividade)
        col3.metric("Restantes", restantes_atividade)
        col4.metric("Progresso", f"{progresso_atividade:.2f}%")
        st.progress(progresso_atividade / 100)

elif pagina == "Disciplinas":
    st.title("📚 Disciplinas")
    st.write("Acompanhe suas disciplinas.")

    # TOTAL PYTHON
    st.divider()
    st.subheader("Progresso geral — Python")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Planejadas", total_planejadas_python)
    col2.metric("Concluídas", total_concluidas_python)
    col3.metric("Restantes", total_restantes_python)
    col4.metric("Progresso", f'{total_progresso_python:.2f}%')
    st.progress(total_progresso_python / 100)

elif pagina == "Registrar atividades":
    st.title("📝 Registrar atividades")
    st.write("Registre seu progresso de estudos.")
    st.divider()
    disciplina = st.selectbox(
        "Selecione a disciplina",
        ["Python", "C", "Linux", "Git e GitHub", "IA"]
    )

    if disciplina == "Python":

        fonte = st.selectbox(
            "Fonte de estudo",
            ["Mundo 3", "Livro", "YouTube"]
        )

        if fonte == "Mundo 3":
            atividades = ["Aulas", "Exercícios"]

        elif fonte == "Livro":
            atividades = ["Exercícios"]

        elif fonte == "YouTube":
            atividades = ["Aulas", "Lives"]

        atividade = st.selectbox(
            "Tipo de atividade",
            atividades
        )

        # CONSULTAR ATIVIDADES RESTANTES
        chave_fonte = fonte.lower().replace(" ", "_")
        restantes = atividades_restantes[chave_fonte][atividade]

        if restantes > 0:

            # EXIBIR QUANTIDADE RESTANTE
            st.info(f"Você ainda possui {restantes} atividades restantes.")

            #CAMPO PARA INFORMAR A QUANTIDADE
            quantidade = st.number_input(
                "Quantidade concluída",
                min_value=1,
                max_value=restantes,
                value=1,
                step=1
            )

            if st.button("Registrar atividade"):

                # ATUALIZAR ATIVIDADES CONCLUÍDAS:
                atividades_concluidas[chave_fonte][atividade] += quantidade

                #ATUALIZAR ATIVIDADES RESTANTES: 
                atividades_restantes[chave_fonte][atividade] -= quantidade

                #SALVAR ATIVIDADES CONCLUÍDAS
                with open("atividades_concluidas.json", "w") as arquivo:
                    json.dump(atividades_concluidas, arquivo, indent=4)

                #SALVAR ATIVIDADES RESTANTES: 
                with open("atividades_restantes.json", "w") as arquivo:
                    json.dump(atividades_restantes, arquivo, indent=4)

                st.success(f"{quantidade} atividade(s) registrada(s) com sucesso!")
            
        else:
            st.success("Todas as atividades dessa categoria foram concluídas!")

elif pagina == "Relatórios":
    st.title("📈 Relatórios")
    st.write("Visualize seu desempenho.")

elif pagina == "Configurações":
    st.title("⚙️ Configurações")
    st.write("Configure seu Study Tracker.")
