from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return  "Olá, Eliane! Este é meu primeiro projeto com Flask"

@app.route("/sobre")
def sobre():
    return "Este projeto foi feito para a tarefa prática do curso do Python Pro."

if __name__ == "__main__":
    app.run(debug=True)
