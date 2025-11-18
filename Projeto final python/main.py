lista_tarefas = []

def adicionarTarefa():
        categoria = ""
        nome =  input("Digite o nome da tarefa: ")
        while True:
            subMenu = input("""
                1 - FINANCEIRA
                2 - TRABALHO/ESTUDO
                3 = SAÚDE
                4 - DOMÉSTICA 
                5 - SOCIAL
                6 - DESENVOLVIMENTO PESSOAL
                
                Insira a categoria da tarefa: """)
            if subMenu == "1":
                categoria = "Financeira"
                break
            elif subMenu == "2":
                categoria = "Trabalho/Estudo"
                break
            elif subMenu == "3":
                categoria = "Saúde"
                break
            elif subMenu == "4":
                categoria = "Doméstica"
                break
            elif subMenu == "5":
                categoria = "Social"
                break
            elif subMenu == "6":
                categoria = "Desenvolvimento pessoal"
                break
            else:
                print ("Categoria inválida.")
        while True:
            prioridade = ""
            subMenu2 = input("""
                    1 - ALTA
                    2 - MÉDIA
                    3 = BAIXA
                    
                    Insira a prioridade da tarefa: """)
            
            if subMenu2 == "1":
                prioridade = "Alta"
                break
            elif subMenu2 == "2":
                prioridade = "Média"
                break
            elif subMenu2 == "3":
                prioridade = "Alta"
                break
            else:
                print("Prioridade inválida.")
        while True:
            status = ""
            subMenu3 = input("""
                1 - CONCLUÍDA
                2 - PENDENTE
                
                Insira o status da tarefa: """)
            if subMenu3 == "1":
                status = "Concluída"
                break
            elif subMenu3 == "2":
                status = "Pendente"
                break
            else:
                print ("Status inválido.")

        tarefa = {
            "nome": nome,
            "categoria": categoria,
            "prioridade": prioridade,
            "status": status
}
        lista_tarefas.append(tarefa)

        return("Cadastrado com sucesso.")

def listarTarefas():
    for element in lista_tarefas:
            print(f"""
            TAREFAS CADASTRADAS:
            Nome: {element['nome']}
            Status: {element['status']}
""")

def marcarConcluido():
        nome_tarefa_concluida = input("Digite qual o nome da tarefa que você deseja marcar como concluída: ")
        tarefa_encontrada = 0
        for element in lista_tarefas:
            if element["nome"] == nome_tarefa_concluida:
                if element["status"] == "concluída":
                    tarefa_encontrada += 1
                    return("Essa tarefa já está concluída.")
                lista_tarefas ["status"] = "Concluída"
                return("A tarefa foi marcada como concluída.")
        if tarefa_encontrada == 0:
           return("Tarefa não foi encontrada.")
        
def filtrarCategoria():
        subMenu = input("""
             1 - FINANCEIRA
             2 - TRABALHO/ESTUDO
             3 = SAÚDE
             4 - DOMÉSTICA 
             5 - SOCIAL
             6 - DESENVOLVIMENTO PESSOAL
             
             Insira a categoria da tarefa que você quer encontrar: """)
        
        if subMenu == "1":
            for element in lista_tarefas:
             if element ["categoria"] == "FINANCEIRO":
              return(f"""
            Financeira: 
            Nome: {element['nome']} 
            Status: {element['status']}
""")
        elif subMenu == "2":
            for element in lista_tarefas:
             if element ["categoria"] == "TRABALHO/ESTUDO":
              return(f"""
            Trabalho/Estudo: 
            Nome: {element['nome']} 
            Status: {element['status']}
""")
        elif subMenu == "3":
            for element in lista_tarefas:
             if element ["categoria"] == "SAÚDE":
              return(f"""
            Saúde: 
            Nome: {element['nome']} 
            Status: {element['status']}
""")
        elif subMenu == "4":
            for element in lista_tarefas:
             if element ["categoria"] == "DOMÉSTICA":
              return(f"""
            Doméstica: 
            Nome: {element['nome']} 
            Status: {element['status']}
""")
        elif subMenu == "5":
            for element in lista_tarefas:
             if element ["categoria"] == "SOCIAL":
              return(f"""
            Social: 
            Nome: {element['nome']} 
            Status: {element['status']}
""")
        elif subMenu == "6":
            for element in lista_tarefas:
             if element ["categoria"] == "DESENVOLVIMENTO PESSOAL":
              return(f"""
            Desenvolvimento pessoal: 
            Nome: {element['nome']} 
            Status: {element['status']}
""")
        else:
            print("Categoria inválida.")

def filtrarPrioridade():
            subMenu = input("""
                1 - ALTA
                2 - MÉDIA
                3 = BAIXA
                
                Insira a prioridade da tarefa que você quer encontrar: """)
                
            if subMenu == "1":
                for element in lista_tarefas:
                    if element ["prioridade"] == "ALTA":
                        print(f"""
                        Alta: 
                        Nome: {element['nome']} 
                        Status: {element['status']}
            """)
            elif subMenu == "2":
                for element in lista_tarefas:
                    if element ["prioridade"] == "MÉDIA":
                        print(f"""
                        Média: 
                        Nome: {element['nome']} 
                        Status: {element['status']}
            """)
            elif subMenu == "3":
                for element in lista_tarefas:
                    if element ["prioridade"] == "BAIXA":
                        print(f"""
                        Baixa: 
                        Nome: {element['nome']} 
                        Status: {element['status']}
            """)
            else:
                print("Prioridade inválida.")
while True:
    menu = input("""
    1 - CADASTRAR TAREFA
    2 - LISTAR TAREFAS 
    3 - MARCAR TAREFA COMO CONCLUÍDA
    4 - FILTRAR TAREFAS POR CATEGORIA
    5 - FILTRAR TAREFAS POR PRIORIDADE
    0 - SAIR
                 
    Insira o que você deseja acessar: """)
    if menu == "1":
       print(adicionarTarefa())
       
    elif menu == "2":
    
     listarTarefas()
             
    elif menu == "3":
       
       print(marcarConcluido())

    elif menu == "4":

       filtrarCategoria()

    elif menu == "5":
            
        filtrarPrioridade()

    elif menu == "0":
        print("Você saiu do cadastrador de tarefas.")
        break
    else:
        print("Opção selecionada é inválida.")