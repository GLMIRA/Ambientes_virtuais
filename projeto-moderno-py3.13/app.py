import sys
from flask import Flask
import flask

import requests

# Este código usa a nova sintaxe de f-string (PEP 701), 
# introduzida no Python 3.12.
# Ele VAI FALHAR com 'SyntaxError' se o Python 3.11 tentar lê-lo.

app = Flask(__name__)

def get_modern_feature():
    # Esta sintaxe (reutilizar aspas ' " ' dentro de f"...") 
    # é um SyntaxError no Python 3.11 e anteriores.
    try:
        quote = "aspas"
        # A linha abaixo é a que quebra
        message = f"Reutilizando {quote!r} dentro da f-string: {"OK!"}"
        return message
    except SyntaxError:
        return "FALHA DE SINTAXE"


@app.route('/')
def hello():
    python_version = sys.version.split()[0]
    flask_version = flask.__version__
    
    feature_test = get_modern_feature()
    
    return f"""
    <h1>Projeto MODERNO (PY 3.13)</h1>
    <p>Rodando com:</p>
    <ul>
        <li>Python: <strong>{python_version}</strong></li>
        <li>Flask: <strong>{flask_version}</strong></li>
        <li>Teste de Feature (f-string 3.12+): <strong>{feature_test}</strong></li>
    </ul>
    """

if __name__ == '__main__':
    app.run(port=5013) # Roda na porta 5013
