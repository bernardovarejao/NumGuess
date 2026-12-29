# NumGuess - Jogo de Adivinhar o Número

Projeto feito para praticar lógica de programação e desenvolvimento web.

O sistema sorteia um número secreto e o jogador precisa descobrir qual é. A cada tentativa, o jogo informa se o número é maior ou menor, até o jogador acertar.

## Como funciona

1. O programa sorteia um número aleatório
2. O usuário digita um palpite
3. O sistema compara o palpite com o número secreto
4. Se errar, mostra uma dica: maior ou menor
5. Se acertar, mostra quantas tentativas foram usadas

## Tecnologias usadas

- Python
- Flask
- HTML
- CSS

## O que eu aprendi

- Criar rotas com Flask
- Trabalhar com formulários
- Usar condicionais `if / else`
- Sortear números com `random`
- Ligar o back-end com o front-end

## Como rodar o projeto

```bash
pip install flask
python app.py
http://127.0.0.1:5000/