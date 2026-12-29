from flask import Flask, render_template

app = Flask(__name__)

# Criar a primeira página do site
# route -> Onde vai aparecer quando o usário clicar no link
# funcao -> O que vai exibir naquela página

@app.route('/')
def homepage():
    return render_template('homepage.html')

@app.route('/contatos')
def contatos():
    return render_template('contatos.html') 

# Pagina para cada um dos usuários
@app.route('/usuarios/<nome_usuario>')
def usuarios(nome_usuario):
    #Para manipuar no html
    return render_template('usuarios.html', nome_usuario=nome_usuario)

@app.route('/blcreative')
def dados():
    dados = {'empresa': 'Blcreative', 'nome': 'Dayane', 'mensagem': 'Empresa de papel artesanal'}
    #Para manipuar no html
    return render_template('dados.html', dados=dados)
# Colocar o site no ar
if __name__ == "__main__":
    app.run(debug=True)
