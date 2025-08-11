from flask import Flask,request,jsonify
from datetime import datetime
import json 
import os

api = Flask(__name__)
if os.path.exists("livros.json"):
    with open("livros.json","r") as file:
        livros = json.load(file)

else:
    livros = {}

def salvar_mudanças():  
    with open("livros.json","w") as file:
        json.dump(livros,file,indent=4)

@api.route('/')
def home():
    return "API Treinamento"

"""Get:"""
@api.route("/livros",methods = ['GET'])
def exibir_dados():
    return jsonify(livros)

"""GET(id):"""
@api.route("/livros/<int:id>")
def pegar_livro_do_ID(id):
    if id in livros.keys():
        return jsonify(livros[id])
    else:
        return jsonify("O id desse livro não exite no banco de dados ")


"""Post:"""
@api.route("/livros",methods = ["POST"])
def adicionar_livros():
    dados = request.get_json()

    if not dados or "título" not in dados or 'data_publicacao' not in dados or "consultas" not in dados:
        return jsonify({"erro":"Você não colocou todas as informações pedidas"}),400
    
    formtação_data = "%d/%m/%Y"
    try:
        datetime.strptime(dados['data_publicacao'],formtação_data)
        pass
    except ValueError:
        return jsonify({"erro":"Essa data não é valida"})
    

    novo_titulo = dados['título'].upper()
    if any(livro['título'].upper() == novo_titulo for livro in livros.values()):
        return jsonify({"erro":"Esse livro já existe"}), 409

    novo_livro = {"título":dados['título'],
                  "data_publicacao":dados['data_publicacao'],
                  "consultas":dados['consultas']}
    
    todos_os_id = list(livros.keys())
    id_novo = int(todos_os_id[-1]) + 1
    livros[id_novo] = novo_livro

    salvar_mudanças()
    
    return jsonify(livros[id_novo]),201
     
@api.route("/livros/<id>",methods = ["PUT"])
def atualizar_informações(id):
    if id not in livros.keys():
        return jsonify({"erro":"O id colocado não está presente nesse banco de dados"}),404
    dados = request.get_json()
    if not dados:
        return jsonify("Nenhuma mudança foi enviada"),400

    for campo in ['título','data_publicacao','consultas']:
        if campo in dados and dados[campo] !='':
            livros[id][campo] = dados[campo]
    salvar_mudanças()
    return jsonify (livros[id]),200
        

@api.route("/livros/<id>",methods = ['DELETE'])
def remover_livro(id):
    if id not in livros.keys():
        return jsonify({"erro":"O id colocado não está presente nesse banco de dados"}),404

    del livros[id]
    salvar_mudanças()
    return jsonify(f"O livro de id = {id} foi removido com sucesso"),200

if __name__ == '__main__':
    api.run(debug=True)