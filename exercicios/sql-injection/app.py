"""APP VULNERÁVEL - uso exclusivo para estudo, em ambiente local.

Login que monta a consulta SQL juntando o texto digitado pelo usuário.
NÃO use este código em produção.
"""
import sqlite3

from flask import Flask, request

app = Flask(__name__)
DB = "usuarios.db"


def criar_banco():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS usuarios")
    con.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    con.execute("INSERT INTO usuarios (username, password) VALUES ('admin', 'S3nh@Forte!')")
    con.execute("INSERT INTO usuarios (username, password) VALUES ('ana', 'ana123')")
    con.commit()
    con.close()


def autenticar(username, password):
    con = sqlite3.connect(DB)
    # VULNERÁVEL: a entrada do usuário vira parte do comando SQL
    query = f"SELECT id FROM usuarios WHERE username = '{username}' AND password = '{password}'"
    resultado = con.execute(query).fetchone()
    con.close()
    return resultado is not None


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if autenticar(request.form["username"], request.form["password"]):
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
