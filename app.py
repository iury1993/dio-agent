import sqlite3
import sys


def conectar():
    return sqlite3.connect("usuarios.db")


def criar_usuario():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT,
            senha TEXT
        )
    """)

    cursor.execute("""
        INSERT INTO usuarios (usuario, senha)
        SELECT ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM usuarios WHERE usuario = ?
        )
    """, ("admin", "123456", "admin"))

    conexao.commit()
    conexao.close()


def login(usuario, senha):
    conexao = conectar()
    cursor = conexao.cursor()

    query = """
        SELECT * FROM usuarios
        WHERE usuario = ?
        AND senha = ?
    """

    cursor.execute(query, (usuario, senha))

    resultado = cursor.fetchone()
    conexao.close()

    return resultado


if __name__ == "__main__":
    criar_usuario()

    if len(sys.argv) == 2 and sys.argv[1] == "--injecao":
        with open("payload.txt", "r", encoding="utf-8") as f:
            usuario = f.read()
        senha = "teste"

    elif len(sys.argv) == 3:
        usuario = sys.argv[1]
        senha = sys.argv[2]

    else:
        usuario = input("Usuário: ")
        senha = input("Senha: ")

    if login(usuario, senha):
        print("Login realizado com sucesso!")
    else:
        print("Usuário ou senha incorretos.")
