from utils.db import connection
from flask import Flask, request, jsonify
from flask_cors import CORS
from mysql.connector import Error

app = Flask(__name__)
CORS(app)

def getByEmail(email):
    try:
        conn = connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("select * from usuario where email = %s", (email,))
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        return user
    
    except Error as e:
        print(f"Erro ao tentar buscar por email: {e}")
        return None
    

def getAll():
    try:
        conn = connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("select * from peca")
        peca = cursor.fetchall()
        cursor.close()
        conn.close()
        return peca
    
    except Error as e:
        print(f"Erro ao listar peças: {e}")
        return None
    

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    print("DATA RECEBIDA:", data)
    email = data.get("email")
    senha = data.get("senha")

    if not all([email, senha]):
        return jsonify({"error": "Campos obrigatórios"}), 400
    
    user = getByEmail(email)
    if user is None:
        return jsonify({"error": "Email inválido"}), 401
    
    if user["senha"] != senha:
        return jsonify({"error", "Senha incorreta"}), 401
    
    return jsonify({"user": user}), 200

@app.route("/pecas", methods=["GET"])
def itens():
    return jsonify({"peca": getAll()})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
    
