from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.route('/mensagem')
def mensagem():
    return "Conexão com o Python funcionando perfeitamente! 🚀"

if __name__ == '__main__':
    app.run(debug=True)