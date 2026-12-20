"""Login didático em SQLite. Sem servidor ou dados persistentes."""
import hashlib
import hmac
import secrets
import sqlite3


def derivar(senha, salt):
    return hashlib.scrypt(senha.encode(), salt=salt, n=2**14, r=8, p=1)


def banco_local():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE contas (nome TEXT PRIMARY KEY, salt BLOB, resumo BLOB)")
    return db


def cadastrar(db, nome, senha):
    salt = secrets.token_bytes(16)
    db.execute("INSERT INTO contas VALUES (?, ?, ?)",
               (nome, salt, derivar(senha, salt)))


def login(db, nome, senha):
    registro = db.execute(
        "SELECT salt, resumo FROM contas WHERE nome = ?", (nome,)
    ).fetchone()
    if registro is None:
        return False
    salt, resumo = registro
    return hmac.compare_digest(derivar(senha, salt), resumo)


if __name__ == "__main__":
    banco = banco_local()
    try:
        cadastrar(banco, "D'Ávila", "exemplo-ficticio")
        print("Login com apóstrofo:", login(banco, "D'Ávila", "exemplo-ficticio"))
        print("Senha incorreta:", login(banco, "D'Ávila", "outra"))
    finally:
        banco.close()
