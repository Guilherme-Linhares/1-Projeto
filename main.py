import requests
from datetime import datetime
from tkinter import *
from tkinter import font

url = "http://127.0.0.1:5000/livros"
request = requests.get(url)
dados = request.json()

"""Compoentes da tela"""
def mostrar_na_tela(frame_usado):
        for widget in frame_usado.winfo_children():
            widget.destroy()

        frame_usado.pack(padx=10, pady=10, fill= BOTH, expand= True)

        scroll_vertical = Scrollbar(frame_usado)

        scroll_vertical.pack(side=RIGHT,fill=Y)

        fonte_resultado = font.Font(family="Helvetica", size=12, weight="bold")
    
        text_formatado = Text(frame_usado,wrap='none',font=fonte_resultado,bg="#1e1e2f",
                              fg="#def418",yscrollcommand= scroll_vertical.set)    

        scroll_vertical.config(command=text_formatado.yview)


        scroll_horizontal = Scrollbar(frame_usado,orient=HORIZONTAL,command=text_formatado.xview)
        scroll_horizontal.pack(side=BOTTOM,fill=X,padx=10,pady=(0,5))

        text_formatado.config(xscrollcommand=scroll_horizontal.set)

        return text_formatado

def formatar_texto(dados_selecionados):
    chaves = list(dados_selecionados.keys())
    parte_do_texto = []
    for indice in chaves:
        parte_do_texto.append(f"""
 -- Indice = {indice}: 
            título = {dados[indice]['título']}
            data de publicação = {dados[indice]['data_publicacao']}
            consultas = {dados[indice]['consultas']}
""")
    dados_alterados = ''.join(parte_do_texto)
    return dados_alterados


"""1-Vê todos os livos"""
def ordenação_por_nome():
    itens= list(dados.items())
    itens_ordenados = sorted(itens, key=  lambda item:item[1]['título'])
    return dict(itens_ordenados)

    
def ordenação_por_data():
    itens= list(dados.items())
    formatar_data = "%d/%m/%Y"
    itens_ordenados = sorted(itens, key=  lambda item:datetime.strptime(item[1]['data_publicacao'],formatar_data))

    return dict(itens_ordenados)


def ordenação_por_consultas():
    itens= list(dados.items())
    itens_ordenados = sorted(itens, key=  lambda item:item[1]['consultas'])
    return dict(itens_ordenados)


def opção_1():
    ir_para_tela_2()
    for widget in frame_tela_2.winfo_children():
        widget.destroy()
    Button(frame_tela_2, text="< VOLTAR",font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",
           command=voltar_para_tela1).pack(side=TOP, anchor='nw', pady=5, padx=5)

    frame_resposta= Frame(frame_tela_2,bg="#1e1e2f")
    def ordenar_nome():

        text_formatado=mostrar_na_tela(frame_resposta)

        infromações_ordenadas = ordenação_por_nome()

        resultado = formatar_texto(infromações_ordenadas)

        text_formatado.insert(END,f"{resultado}")
        text_formatado.pack(side=TOP, fill=BOTH, expand=True) 
    def ordenar_data():

        text_formatado=mostrar_na_tela(frame_resposta)

        infromações_ordenadas = ordenação_por_data()

        resultado = formatar_texto(infromações_ordenadas)

        text_formatado.insert(END,f"{resultado}")
        text_formatado.pack(side=TOP, fill=BOTH, expand=True) 
    def ordenar_consultas():

        text_formatado=mostrar_na_tela(frame_resposta)

        infromações_ordenadas = ordenação_por_consultas()

        resultado = formatar_texto(infromações_ordenadas)

        text_formatado.insert(END,f"{resultado}")
        text_formatado.pack(side=TOP, fill=BOTH, expand=True) 


    Label(frame_tela_2,text="Você deseja exibir os livros em ordem em qual critério? :",
          bg="#1e1e2f",fg="#19c9a6",font=fonte_texto).pack(padx=10,pady=10)
    Button(frame_tela_2,text="Nome",bg="#4a32e8",fg="#1e1e2f",
           font=fonte_botão,command=ordenar_nome).pack(padx=10,pady=10)
    Button(frame_tela_2,text="Data",bg="#4a32e8",fg="#1e1e2f",
           font=fonte_botão,command=ordenar_data).pack(pady=10,)
    Button(frame_tela_2,text="Consultas",bg="#4a32e8",fg="#1e1e2f",
           font=fonte_botão,command=ordenar_consultas).pack(pady=10)


"""2-Vê um livro específico"""
def exibi_livro(text_formatado,resultado):
    try:
        text_formatado.insert(END,f"""
título = {resultado['título']}
data de publicação = {resultado['data_publicacao']}
consultas = {resultado['consultas']}""")
        text_formatado.pack(side=TOP)
    except :
        text_formatado.insert(END,resultado)
        text_formatado.pack(side=TOP)


def procurar_o_livro_id(id_do_livro):
        if id_do_livro in dados.keys():
            livro_selecionado = dados[id_do_livro]
            return livro_selecionado
        else:
            return f"Livro com o id '{id_do_livro}' não faz parte do banco de dados"

def procurar_o_livro_nome(nome):
    for indice in dados.keys():
        if dados[indice]['título'] == nome:
            livro_selecionado = dados[indice]
            Label(frame_tela_2,text=f"Livro procurado possui o id ={indice}").pack(padx=10,pady=10)
            return livro_selecionado
    return f"Livro com o nome '{nome}' não faz parte do banco de dados"

def procurar_o_livro_data(data):
    for indice in dados.keys():
        if dados[indice]['data_publicacao'] == str(data):
            livro_selecionado = dados[indice]
            Label(frame_tela_2,text=f"Livro procurado possui o id ={indice}").pack(padx=10,pady=10)
            return livro_selecionado
    return f"Livro com a data '{data}' não faz parte do banco de dados"

def procurar_o_livro_consulta(consulta):
    for indice in dados.keys():
        if dados[indice]['consultas'] == consulta:
            livro_selecionado = dados[indice]
            Label(frame_tela_2,text=f"Livro procurado possui o id ={indice}").pack(padx=10,pady=10)
            return livro_selecionado
    return f"Livro com o nome '{consulta}' não faz parte do banco de dados"


def opção_2():
    ir_para_tela_2()
    
    for widget in frame_tela_2.winfo_children():
        widget.destroy()

    botao_sup_esq = Button(frame_tela_2, text="< VOLTAR",font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command=voltar_para_tela1)
    botao_sup_esq.pack(side=TOP, anchor='nw', pady=5, padx=5)


    frame_resposta= Frame(frame_tela_2,bg="#1e1e2f")
    def opção_por_id():
        for widget in frame_pergunta.winfo_children():
            widget.destroy()
        Label(frame_pergunta,text="Qual o id do livro que você quer selecionar?"
              ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto).pack(padx=10,pady=50)
        id_do_livro = Entry(frame_pergunta)
        id_do_livro.pack(padx=10,pady=10) 
        
        def procurar_livro_por_id():
            id = id_do_livro.get()
            if id:
                resultado = procurar_o_livro_id(id)
            
                text_formatado = mostrar_na_tela(frame_resposta)
                exibi_livro(text_formatado,resultado)
                
        Button(frame_pergunta,text="Avançar",font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command=procurar_livro_por_id).pack(padx=20,pady=10)

    def opção_por_nome():
        for widget in frame_pergunta.winfo_children():
            widget.destroy()
        opção = Label(frame_pergunta,text="Qual o nome do livro que você quer selecionar?"
                      ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto)
        opção.pack(padx=10,pady=50)

        nome_do_livro = Entry(frame_pergunta)
        nome_do_livro.pack(padx=10,pady=10) 

        def procurar_livro_por_nome():
            nome = nome_do_livro.get()
            if nome:
                resultado = procurar_o_livro_nome(nome)
                
                text_formatado = mostrar_na_tela(frame_resposta)
                exibi_livro(text_formatado,resultado)
        

        Button(frame_pergunta,text="Avançar",font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command=procurar_livro_por_nome).pack(padx=10,pady=10)
    
    def opção_por_consulta():
        for widget in frame_pergunta.winfo_children():
            widget.destroy()
        opção = Label(frame_pergunta,text="Qual a consulta do livro que você quer selecionar?"
                      ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto)
        opção.pack(padx=10,pady=50)
        consulta_do_livro = Entry(frame_pergunta)
        consulta_do_livro.pack(padx=10,pady=10) 


        def procurar_livro_por_consulta():
            consulta = consulta_do_livro.get()
            if consulta:
                resultado = procurar_o_livro_consulta(consulta)
                
                text_formatado = mostrar_na_tela(frame_resposta)
                exibi_livro(text_formatado,resultado)
                
        Button(frame_pergunta,text="Avançar",font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command=procurar_livro_por_consulta).pack(padx=20,pady=10)
    
    def opção_por_data():
        for widget in frame_pergunta.winfo_children():
            widget.destroy()
        opção = Label(frame_pergunta,text="Qual a data do livro que você quer selecionar?"
                      ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto)
        opção.pack(padx=10,pady=50)
        data_do_livro = Entry(frame_pergunta)
        data_do_livro.pack(padx=10,pady=10) 


        def procurar_livro_por_data():
            data = data_do_livro.get()
            if data:
                resultado = procurar_o_livro_data(data)
                
                text_formatado = mostrar_na_tela(frame_resposta)
                exibi_livro(text_formatado,resultado)
                
        Button(frame_pergunta,text="Avançar",font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command=procurar_livro_por_data).pack(padx=20,pady=10)


    Button(frame_tela_2,text="Nome",font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command=opção_por_nome).pack(pady=10)
    Button(frame_tela_2,text="Id",font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command=opção_por_id).pack(pady=10)
    Button(frame_tela_2,text="Consulta",font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command= opção_por_consulta).pack(pady=10)
    Button(frame_tela_2,text="Data",font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command= opção_por_data).pack(pady=10)
    
    
    frame_pergunta = Frame(frame_tela_2,bg="#1e1e2f")
    frame_pergunta.pack(padx=10,pady=5,fill=BOTH)


"""3-Adicionar um livro novo"""

def adicionar_arquivo(título,data,consultas):
    título = título.get()
    data = data.get()
    consultas = consultas.get()
    novo_livros = {'título': f'{título}',
                   'data_publicacao': f'{data}',
                   'consultas': f'{consultas}'}
    return novo_livros


def opção3():
    ir_para_tela_2()

    for widget in frame_tela_2.winfo_children():
        widget.destroy()
    botao_sup_esq = Button(frame_tela_2, text="< VOLTAR",
                           font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command=voltar_para_tela1)
    botao_sup_esq.pack(side=TOP, anchor='nw', pady=5, padx=5)

    Label(frame_tela_2,text="Informe as seguintes informações"
          ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto).pack(padx=10,pady=10)

    Label(frame_tela_2,text="Informe o título:",
          bg="#1e1e2f",fg="#19c9a6",font=fonte_texto).pack(padx=10,pady=10)
    título = Entry(frame_tela_2,bg="#2c2c46",fg="#d9ece8")
    título.pack(padx=10,pady=10)

    Label(frame_tela_2,text="Informe a data de publicação"
          ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto).pack(padx=10,pady=10)
    data = Entry(frame_tela_2,bg="#2c2c46",fg="#d9ece8")
    data.pack(padx=10,pady=10)
    Label(frame_tela_2,text="Informe as consultas",
          bg="#1e1e2f",fg="#19c9a6",font=fonte_texto).pack(padx=10,pady=10)
    consultas = Entry(frame_tela_2,bg="#2c2c46",fg="#d9ece8")
    consultas.pack(padx=10,pady=10)

    frame_resposta= Frame(frame_tela_2)
    def mostrar_livro_adicionado():
        resultado = adicionar_arquivo(título,data,consultas)
        Label(frame_tela_2,text="Vizualização do artigo selecionado:"
              ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto).pack(padx=10,pady=10)

        text_formatado =  mostrar_na_tela(frame_resposta)
    

        text_formatado.insert(END,f"""
    título = {resultado['título']}
    data de publicação = {resultado['data_publicacao']}
    consultas = {resultado['consultas']}""")
        text_formatado.pack(side=TOP)

        """Adicionando na API"""
        adicionado= requests.post(url,json=resultado)
        print(adicionado.status_code)

        if adicionado.status_code ==201:
            print(adicionado.json())
        else:
            print(adicionado.text)
    

    avançar1 = Button(frame_tela_2,text="Avançar"
                      ,font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command=mostrar_livro_adicionado)
    avançar1.pack(padx=20,pady=10)

"""4-Editar um livro"""
def informaçôes_do_livro_selecionado(id_do_livro):
    livro_achado = procurar_o_livro_id(id_do_livro)
    título = livro_achado['título']
    data_de_publicação = livro_achado['data_publicacao']
    consultas = livro_achado['consultas']
    return título,data_de_publicação,consultas


def opção4():
    ir_para_tela_2()
    for widget in frame_tela_2.winfo_children():
        widget.destroy()
    botao_sup_esq = Button(frame_tela_2, text="< VOLTAR",font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command=voltar_para_tela1)
    botao_sup_esq.pack(side=TOP, anchor='nw', pady=5, padx=5)
     
    opção = Label(frame_tela_2,text="Qual o Id do livo que você quer editar?"
                  ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto)
    opção.pack(padx=10,pady=10)

    id_do_livro_selecionado = Entry(frame_tela_2,bg="#2c2c46",fg="#d9ece8")
    id_do_livro_selecionado.pack(padx=10,pady=10)

    def procurar_entre_os_livros():            
        id = id_do_livro_selecionado.get()
        if id:
            for widget in frame_pergunta.winfo_children():
                widget.destroy()

            resultado = procurar_o_livro_id(id)
            
            pergunta = Label(frame_pergunta,text="Escreva as mudanças:"
                             ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto)
            pergunta.pack(padx=10,pady=5)

            Label(frame_pergunta, text=f"Título passado: '{resultado['título']}'"
                  ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto).pack(padx=10,pady=10)
            título_novo = Entry(frame_pergunta,bg="#2c2c46",fg="#d9ece8")
            título_novo.pack(pady=10) 

            data_passada = Label(frame_pergunta,text=f"Data passada: '{resultado['data_publicacao']}'"
                                 ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto)
            data_passada.pack(padx=10,pady=10)    
            data_nova = Entry(frame_pergunta,bg="#2c2c46",fg="#d9ece8")
            data_nova.pack(padx=10,pady=10) 

            consultas_passada = Label(frame_pergunta,text=f"Consulta passada: '{resultado['consultas']}'"
                                      ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto)
            consultas_passada.pack(padx=10,pady=10)
            consultas_novas = Entry(frame_pergunta,bg="#2c2c46",fg="#d9ece8")
            consultas_novas.pack(padx=10,pady=10) 

            def adicionar_arquivo():
                título = título_novo.get()
                data = data_nova.get()
                consultas = consultas_novas.get()
                novo_livros = {'título': f'{título}',
                            'data_publicacao': f'{data}',
                            'consultas': f'{consultas}'}
                """Adicionando na API"""
                url_do_put = f"http://127.0.0.1:5000/livros/{id}" 
                adicionado= requests.put(url_do_put,json=novo_livros)
                print(adicionado.status_code)
                if adicionado.status_code ==200:
                    print(adicionado.json())
                    Label(frame_pergunta,text="Dados salvos com sucesso"
                          ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto).pack(padx=10,pady=101)
                else:
                    print(adicionado.text)
                    return novo_livros

            botão_de_salvar = Button(frame_pergunta,text="Salvar",
                                     font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command= adicionar_arquivo)
            botão_de_salvar.pack(padx=10,pady=10)


        else:
            print(f"O id: {id}")
            erro = Label(frame_tela_2,text="Esse id não se econtra no banco de dados"
                         ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto)
            erro.pack(padx=10,pady=10)
            return 
        
    avançar1 = Button(frame_tela_2,text="Avançar",
                      font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command=procurar_entre_os_livros)
    avançar1.pack(padx=20,pady=10)
    frame_pergunta = Frame(frame_tela_2,bg="#1e1e2f")
    frame_pergunta.pack(padx=10,pady=5,fill=BOTH)


"""5-Remover um livro"""
def opção5():
    ir_para_tela_2()
    for widget in frame_tela_2.winfo_children():
        widget.destroy()
    botao_sup_esq = Button(frame_tela_2, text="< VOLTAR",font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command=voltar_para_tela1)
    botao_sup_esq.pack(side=TOP, anchor='nw', pady=5, padx=5)
   
    
    Label(frame_tela_2,text="Informe o id do livro que você quer remover"
          ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto).pack(padx=10,pady=10)
    id_a_se_remover = Entry(frame_tela_2,bg="#2c2c46",fg="#d9ece8")
    id_a_se_remover.pack(padx=10)
    
    def exibir_livro_removido():
        id = id_a_se_remover.get()
        if id :
            ir_para_tela_2()
            resultado = procurar_o_livro_id(id)
            Label(frame_tela_2,text="Informações do livro a ser removido:"
                  ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto).pack(padx=10,pady=10)
            frame_resposta = Frame(frame_tela_2)
            text_formatado=mostrar_na_tela(frame_resposta)
            text_formatado.insert(END,f"""
    título = {resultado['título']}
    data de publicação = {resultado['data_publicacao']}
    consultas = {resultado['consultas']}""")
            text_formatado.pack(side=TOP)

            Label(frame_tela_2,text="Confirme se é esse livro que você deseja remover"
                  ,bg="#1e1e2f",fg="#19c9a6",font=fonte_texto).pack(padx=10,pady=5)
            def confirmar_deleção():
                """Adicionando na API"""
                livro_a_ser_removido = dados[id]
                url_do_put = f"http://127.0.0.1:5000/livros/{id}" 

                adicionado= requests.delete(url_do_put,json=livro_a_ser_removido)
                print(adicionado.status_code)
                if adicionado.status_code ==200:
                    print(adicionado.json())
                    Label(frame_tela_2,text="Dados removido com sucesso",
                          bg="#1e1e2f",fg="#19c9a6",font=fonte_texto).pack(padx=10,pady=10)
                else:
                    print(adicionado.text)
                    return livro_a_ser_removido
            Button(frame_tela_2,text="Confirmar",command=confirmar_deleção
                   ,font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f").pack(padx=10,pady=5)

            

    botão = Button(frame_tela_2,text="AVANÇAR"
                   ,font=fonte_botão,relief="flat",bg="#19c9a6",fg="#1e1e2f",command=exibir_livro_removido)
    botão.pack(padx=10)



janela = Tk()
janela.title("1° Projeto")
janela.geometry("900x600")
janela.config(bg="#1e1e2f")

fonte_texto = font.Font(family="Helvetica", size=14, weight="bold")
fonte_botão = font.Font(family="Helvetica", size=12, weight="bold")
def ir_para_tela_2():
    frame_tela_1.pack_forget()
    
    frame_tela_2.pack() 

def voltar_para_tela1():
    frame_tela_2.pack_forget()
    frame_tela_1.pack()


frame_tela_1 = Frame(janela,bg="#1e1e2f")
frame_tela_2 = Frame(janela,bg="#1e1e2f")

def escolhas():
    Label(frame_tela_1,text="Clique na opção que você quer realizar:",
          bg="#1e1e2f",fg="#19c9a6",font=fonte_texto).pack(padx=10,pady=10)

    ler_livro= Button(frame_tela_1,text="1-Vê todos os livos"
                      ,bg="#19c9a6",fg="#1e1e2f",relief="flat",font=fonte_botão,command=opção_1)
    ler_livro.pack(padx=10,pady=10)

    vê_1_livro = Button(frame_tela_1,text="2-Vê um livro específico"
                        ,bg="#19c9a6",fg="#1e1e2f",relief="flat",font=fonte_botão,command=opção_2)
    vê_1_livro.pack(padx=10,pady=10)

    adicionar_livro= Button(frame_tela_1,text="3-Adicionar um livro novo",
                            bg="#19c9a6",fg="#1e1e2f",relief="flat",font=fonte_botão,command=opção3)
    adicionar_livro.pack(padx=10,pady=10)

    editar_livro = Button(frame_tela_1,text="4-Editar um livro",
                          bg="#19c9a6",fg="#1e1e2f",relief="flat",font=fonte_botão,command=opção4)
    editar_livro.pack(padx=10,pady=10)

    remover_livro = Button(frame_tela_1,text="5-Remover um livro",
                           bg="#19c9a6",fg="#1e1e2f",relief="flat",font=fonte_botão,command=opção5)
    remover_livro.pack(padx=10,pady=10)

escolhas()

frame_tela_1.pack()
janela.mainloop()
