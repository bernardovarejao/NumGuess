from flask import Flask, render_template, request, redirect, url_for
import random


numero = random.randint(1,100)
tentativas = 0

app = Flask(__name__)

# GET = metodo para pegar a mensagem
# POST = metodo para fazer com que a mensagem chege no flask
@app.route('/', methods=['GET', 'POST'])
def akinator():
    mensagem = ""
    global tentativas
    # Abrir a mensagem do número
    if request.method == 'POST':
        tentativas += 1
        chute = int(request.form['chute'])
        if tentativas == 10:
            mensagem = f'Você perdeu o número secreto era {numero}'
        elif chute > numero:
            mensagem = 'É menor!'
        elif chute < numero:
            mensagem = 'É maior!'
        else:
            mensagem = 'Parabéns você acertou o número secreto!!!'
    return render_template('akinator.html',mensagem=mensagem, tentativas=tentativas)


@app.route('/reiniciar')
def reiniciar():
    global numero, tentativas
    numero = random.randint(1,100)
    tentativas = 0
    return redirect(url_for('akinator'))

if __name__ == "__main__":
    app.run(debug=True)