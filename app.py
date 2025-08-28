from flask import Flask, jsonify, request

app = Flask(__name__)

livros = [{
    
    'id': 1,
    'título': 'Renascença - Assassin ́s Creed',
    'autor': 'Anton Gill'
},
          {
              'id': 2,
              'título': 'A Arte da Guerra',
              'autor': 'Sun Tzu'
          },
          {
              'id': 3,
              'título': '48 leis do poder',
              'autor': 'Robert Greene',
              
          },
          ]
@app.route('/livros', methods=['GET', 'POST'])
def gerenciar_livros():
    if request.method == 'GET':
        return jsonify(livros)
    elif request.method == 'POST':
        novo_livro = request.get_json()
        livros.append(novo_livro)
        return jsonify(livros)

@app.route('/livros/<int:id>', methods=['GET'])
def obter_livros_por_id(id):
    for livro in livros:
        if livro.get('id') == id:
            return jsonify(livro)

@app.route('/livros/<int:id>',methods=['PUT'])
def editar_livro_por_id(id):
    livro_alterado = request.get_json()
    for indice,livro in enumerate(livros):
        if livro.get('id') == id:
            livros[indice].update(livro_alterado)
            return jsonify(livros[indice])
        
@app.route('/livros/novo', methods=['POST'])
def incluir_novo_livro_alternativo():
    novo_livro = request.get_json()
    livros.append(novo_livro)
    return jsonify(livros)

@app.route('/livros/<int:id>',methods=['DELETE'])
def excluir_livro(id):
    for indice, livro in enumerate(livros):
        if livro.get('id') == id:
            del livros[indice]
            
            return jsonify(livros)
        
        
        
    

app.run(port=5000,host='localhost',debug=True)

