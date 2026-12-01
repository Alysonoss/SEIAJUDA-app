import sqlite3
import unittest
from pathlib import Path
from unittest.mock import patch
import servicos.servico_banco as modulo

class TestServicoBanco(unittest.TestCase):
    def setUp(self):
        import tempfile
        self.tmp=tempfile.TemporaryDirectory(); self.base=Path(self.tmp.name)
        original=modulo.Path
        class CaminhoFake:
            def __new__(cls, valor): return self.base/'servico_banco.py'
        self.patch=patch('servicos.servico_banco.Path',CaminhoFake); self.patch.start()
        self.s=modulo.ServicoBanco()
    def tearDown(self): self.patch.stop(); self.tmp.cleanup()
    def test_26_cria_as_cinco_tabelas(self):
        with self.s.conectar() as c:
            nomes={r[0] for r in c.execute("select name from sqlite_master where type='table'")}
        self.assertTrue({'progresso_aulas','configuracoes','resultados_avaliacao','feedback_plataforma','eventos_uso'}.issubset(nomes))
    def test_27_reinicializacao_preserva_tabelas(self):
        self.s._criar_tabelas()
        with self.s.conectar() as c: self.assertIsNotNone(c.execute("select name from sqlite_master where name='progresso_aulas'").fetchone())
