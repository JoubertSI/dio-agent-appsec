"""Somente para reproduzir a regressão com dados fictícios em memória."""
import hmac
from app import derivar


def login(db, nome, senha):
    consulta = "SELECT salt, resumo FROM contas WHERE nome = '" + nome + "'"
    registro = db.execute(consulta).fetchone()
    if registro is None:
        return False
    salt, resumo = registro
    return hmac.compare_digest(derivar(senha, salt), resumo)
