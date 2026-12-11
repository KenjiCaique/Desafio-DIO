"""Versão CORRIGIDA do login.

Mudanças em relação ao app.py:
1. Consulta parametrizada: a entrada é sempre dado, nunca comando SQL.
2. Senhas guardadas com hash (e salt), não em texto puro.
3. Mensagem de erro genérica, sem revelar detalhes.
"""
import sqlite3

from flask import Flask, request
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
DB = "usuarios.db"


def criar_banco():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS usuarios")
    con.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password_hash TEXT)")
    con.execute(
        "INSERT INTO usuarios (username, password_hash) VALUES (?, ?)",
        ("admin", generate_password_hash("S3nh@Forte!")),
    )
    con.execute(
        "INSERT INTO usuarios (username, password_hash) VALUES (?, ?)",
        ("ana", generate_password_hash("ana123")),
    )
    con.commit()
    con.close()


def autenticar(username, password):
    con = sqlite3.connect(DB)
    # CORRIGIDO: o "?" é um parâmetro; o banco nunca interpreta a entrada como SQL
    linha = con.execute(
        "SELECT password_hash FROM usuarios WHERE username = ?", (username,)
    ).fetchone()
    con.close()
    return linha is not None and check_password_hash(linha[0], password)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if autenticar(request.form.get("username", ""), request.form.get("password", "")):
            return "Login realizado com sucesso!"
        return "Usuário ou senha inválidos.", 401
    return """
        <form method="post">
          <input name="username" placeholder="usuário">
          <input name="password" type="password" placeholder="senha">
          <button>Entrar</button>
        </form>
    """


if __name__ == "__main__":
    criar_banco()
    app.run(debug=False)
