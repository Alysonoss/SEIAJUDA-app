import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from servicos.servico_cursos import ServicoCursos

class TestServicoCursos(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.arquivo=Path(self.tmp.name)/'cursos.json'
        self.arquivo.write_text(json.dumps([{'id':1,'titulo':'Curso','descricao':'Desc','nivel':'Básico','aulas':[{'id':2,'titulo':'Aula','resumo':'Resumo','conteudo':'Texto','ordem':1}]}]),encoding='utf-8')
        self.s=ServicoCursos()
        self.s.caminho_conteudo=self.arquivo
    def tearDown(self): self.tmp.cleanup()
    def test_16_carrega_lista_de_cursos(self): self.assertEqual(len(self.s.listar_cursos()),1)
    def test_17_mapeia_atributos_do_curso(self):
        c=self.s.listar_cursos()[0]; self.assertEqual((c.id,c.titulo,c.descricao,c.nivel),(1,'Curso','Desc','Básico'))
    def test_18_mapeia_aula(self):
        a=self.s.listar_cursos()[0].aulas[0]; self.assertEqual((a.id,a.titulo,a.resumo,a.conteudo,a.ordem),(2,'Aula','Resumo','Texto',1))
    def test_19_curso_sem_aulas(self):
        self.arquivo.write_text(json.dumps([{'id':1,'titulo':'C','descricao':'D','nivel':'N','aulas':[]}]),encoding='utf-8')
        self.assertEqual(self.s.listar_cursos()[0].aulas,[])
    def test_20_json_invalido_gera_erro(self):
        self.arquivo.write_text('{invalido',encoding='utf-8')
        with self.assertRaises(json.JSONDecodeError): self.s.listar_cursos()
