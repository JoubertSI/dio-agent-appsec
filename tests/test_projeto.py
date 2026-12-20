import re
import sqlite3
import unittest
from pathlib import Path
from unittest.mock import Mock

import app
from laboratorio import antes

RAIZ = Path(__file__).resolve().parents[1]
SKILL = "skills/vulnerability-analysis/SKILL.md"


class Login(unittest.TestCase):
    def setUp(self):
        self.db = app.banco_local()
        self.addCleanup(self.db.close)
        for nome in ("Ana", "D'Ávila"):
            app.cadastrar(self.db, nome, "ficticia")

    def test_antes_apostrofo_causa_erro_sql(self):
        with self.assertRaises(sqlite3.OperationalError):
            antes.login(self.db, "D'Ávila", "ficticia")

    def test_depois_apostrofo_preservado(self):
        self.assertTrue(app.login(self.db, "D'Ávila", "ficticia"))

    def test_conta_valida(self):
        self.assertTrue(app.login(self.db, "Ana", "ficticia"))

    def test_senha_errada(self):
        self.assertFalse(app.login(self.db, "Ana", "outra"))

    def test_conta_ausente(self):
        self.assertFalse(app.login(self.db, "Bia", "ficticia"))

    def test_sql_fixo_e_valor_separado(self):
        db = Mock()
        db.execute.return_value.fetchone.return_value = None
        app.login(db, "D'Ávila", "ficticia")
        db.execute.assert_called_once_with(
            "SELECT salt, resumo FROM contas WHERE nome = ?", ("D'Ávila",)
        )


class Documentacao(unittest.TestCase):
    def test_registro_e_metadados(self):
        agentes = (RAIZ / "AGENTS.md").read_text(encoding="utf8")
        self.assertRegex(agentes, r"(?m)^\|.*`" + re.escape(SKILL) + r"` \|$")
        cabecalho = (RAIZ / SKILL).read_text(encoding="utf8").split("---")[1]
        self.assertIn("name: vulnerability-analysis", cabecalho)
        self.assertRegex(cabecalho, r"description: .+")

    def test_referencias_locais(self):
        for arquivo in ("README.md", "skills/vulnerability-analysis/README.md",
                        "evidencias/hermes/README.md", "docs/validacao.md"):
            caminho = RAIZ / arquivo
            for link in re.findall(r"\]\(([^)]+)\)", caminho.read_text(encoding="utf8")):
                if not link.startswith(("https:", "#")):
                    destino = caminho.parent / link
                    self.assertTrue(destino.is_file() and destino.stat().st_size, link)
