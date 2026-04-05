#codigo gerado por IA, como é um laboratório para estudos foi criado apenas para entender sobre criptografias, como os dados são armazenados no banco de dados e como quebra-las com a ferramenta jhon the ripper


import bcrypt
import sqlite3
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

# Conexão com banco SQLite
conn = sqlite3.connect("users.db", check_same_thread=False)
cursor = conn.cursor()

# Criar tabela se não existir
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    password_hash TEXT NOT NULL
)
""")
conn.commit()

# Página inicial
@app.route('/')
def home():
    return """
    <h1>Servidor Flask com bcrypt + SQLite</h1>
    <p><a href='/register.html'>Cadastro de Usuário</a></p>
    <p><a href='/login.html'>Login de Usuário</a></p>
    """

# Servir página HTML de cadastro
@app.route('/register.html')
def register_page():
    return send_from_directory('.', 'register.html')

# Servir página HTML de login
@app.route('/login.html')
def login_page():
    return send_from_directory('.', 'login.html')

# Registrar usuário
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data['username']
    password = data['password']

    # Gerar hash
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    try:
        cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, hashed.decode()))
        conn.commit()
        return jsonify({"msg": "Usuário criado com sucesso!"})
    except sqlite3.IntegrityError:
        return jsonify({"msg": "Usuário já existe"}), 400

# Login
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data['username']
    password = data['password']

    cursor.execute("SELECT password_hash FROM users WHERE username = ?", (username,))
    row = cursor.fetchone()

    if row and bcrypt.checkpw(password.encode(), row[0].encode()):
        return jsonify({"msg": "Login OK"})
    else:
        return jsonify({"msg": "Senha incorreta ou usuário não existe"}), 401

# Ver hash
@app.route('/hash/<username>', methods=['GET'])
def get_hash(username):
    cursor.execute("SELECT password_hash FROM users WHERE username = ?", (username,))
    row = cursor.fetchone()
    if row:
        return jsonify({"hash": row[0]})
    return jsonify({"msg": "Usuário não encontrado"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

