import unittest
from modelos.aula import Aula
from modelos.curso import Curso
from modelos.progresso import Progresso

class TestModelos(unittest.TestCase):
    def test_21_instancia_aula(self): self.assertEqual(Aula(1,'T','R','C',1).id,1)
    def test_22_instancia_curso(self): self.assertEqual(Curso(1,'T','D','N').aulas,[])
    def test_23_curso_aceita_lista_aulas(self): self.assertEqual(len(Curso(1,'T','D','N',[Aula(1,'A','R','C',1)]).aulas),1)
    def test_24_instancia_progresso_concluido(self): self.assertTrue(Progresso(1,1,True).concluida)
    def test_25_instancia_progresso_aberto(self): self.assertFalse(Progresso(1,1,False).concluida)
