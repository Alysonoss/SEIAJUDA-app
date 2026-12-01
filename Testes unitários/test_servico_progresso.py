import unittest
from unittest.mock import patch
from servicos.servico_progresso import ServicoProgresso
from testes.apoio import BancoTemporario

class TestServicoProgresso(unittest.TestCase):
    def setUp(self):
        self.db = BancoTemporario()
        with patch('servicos.servico_progresso.ServicoBanco') as cls:
            cls.return_value = self.db
            self.servico = ServicoProgresso()
    def tearDown(self): self.db.fechar()
    def test_01_aula_nao_concluida_inicialmente(self): self.assertFalse(self.servico.aula_concluida(1,1))
    def test_02_concluir_aula(self):
        self.servico.concluir_aula(1,1); self.assertTrue(self.servico.aula_concluida(1,1))
    def test_03_reabrir_aula(self):
        self.servico.concluir_aula(1,1); self.servico.reabrir_aula(1,1); self.assertFalse(self.servico.aula_concluida(1,1))
    def test_04_contagem_por_curso(self):
        self.servico.concluir_aula(1,1); self.servico.concluir_aula(1,2); self.servico.concluir_aula(2,1)
        self.assertEqual(self.servico.quantidade_concluida(1),2)
    def test_05_total_concluido(self):
        self.servico.concluir_aula(1,1); self.servico.concluir_aula(2,1); self.assertEqual(self.servico.total_concluido(),2)
    def test_06_repetir_conclusao_nao_duplica(self):
        self.servico.concluir_aula(1,1); self.servico.concluir_aula(1,1)
        with self.db.conectar() as c: self.assertEqual(c.execute('select count(*) from progresso_aulas').fetchone()[0],1)
    def test_07_reabrir_aula_inexistente_cria_registro_aberto(self):
        self.servico.reabrir_aula(9,9); self.assertFalse(self.servico.aula_concluida(9,9))
