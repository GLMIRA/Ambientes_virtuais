import sys
from flask import Flask
import flask

# Código 100% compatível com Python 3.11
# (Flask 2.2.5 é a última versão que suportou Py 3.7, 
# mas funciona bem no 3.11 também, bom para um exemplo "legado")

app = Flask(__name__)

@app.route('/')
def hello():
    python_version = sys.version.split()[0]
    flask_version = flask.__version__
    
    return f"""
    <h1>Projeto LEGADO (PY 3.11)</h1>
    <p>Rodando com:</p>
    <ul>
        <li>Python: <strong>{python_version}</strong></li>
        <li>Flask: <strong>{flask_version}</strong></li>
    </ul>
    """

if __name__ == '__main__':
    app.run(port=5011) # Roda na porta 5011
