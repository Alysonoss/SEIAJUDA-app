import unittest
from unittest.mock import patch
from servicos.servico_avaliacao import ServicoAvaliacao
from testes.apoio import BancoTemporario

class TestServicoAvaliacao(unittest.TestCase):
    def setUp(self):
        self.db=BancoTemporario()
        with patch('servicos.servico_avaliacao.ServicoBanco') as cls:
            cls.return_value=self.db; self.s=ServicoAvaliacao()
    def tearDown(self): self.db.fechar()
    def test_08_avaliacao_100_porcento(self): self.assertEqual(self.s.salvar_resultado(10,10,[]),100)
    def test_09_avaliacao_zero_porcento(self): self.assertEqual(self.s.salvar_resultado(0,10,[]),0)
    def test_10_avaliacao_parcial(self): self.assertEqual(self.s.salvar_resultado(7,10,[]),70)
    def test_11_total_zero(self): self.assertEqual(self.s.salvar_resultado(0,0,[]),0)
    def test_12_feedback_salvo_e_limpo(self):
        self.s.salvar_feedback(5,4,5,4,3,'  bom aplicativo  ')
        with self.db.conectar() as c: self.assertEqual(c.execute('select comentario from feedback_plataforma').fetchone()[0],'bom aplicativo')
    def test_13_evento_registrado(self):
        self.s.registrar_evento('teste','detalhe')
        with self.db.conectar() as c: self.assertEqual(c.execute('select evento, detalhe from eventos_uso').fetchone(),('teste','detalhe'))
    def test_14_resumo_vazio(self): self.assertEqual(self.s.resumo(),{'tentativas':0,'melhor_percentual':0,'ultimo_percentual':0,'feedbacks':0,'eventos':0})
    def test_15_resumo_com_registros(self):
        self.s.salvar_resultado(8,10,[]); self.s.salvar_resultado(6,10,[]); self.s.salvar_feedback(1,2,3,4,5,'ok')
        r=self.s.resumo(); self.assertEqual((r['tentativas'],r['melhor_percentual'],r['ultimo_percentual'],r['feedbacks'],r['eventos']),(2,80,60,1,3))
