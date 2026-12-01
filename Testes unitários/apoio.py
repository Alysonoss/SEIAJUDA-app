import sqlite3
import tempfile
from pathlib import Path

class ConexaoComFechamento(sqlite3.Connection):
    def __exit__(self, tipo, valor, traceback):
        try:
            return super().__exit__(tipo, valor, traceback)
        finally:
            self.close()

class BancoTemporario:
    def __init__(self):
        self._arquivo = tempfile.NamedTemporaryFile(suffix='.db', delete=False)
        self.caminho = Path(self._arquivo.name)
        self._arquivo.close()
        with self.conectar() as con:
            con.executescript('''
            CREATE TABLE progresso_aulas (curso_id INTEGER NOT NULL, aula_id INTEGER NOT NULL, concluida INTEGER NOT NULL DEFAULT 0, atualizado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, PRIMARY KEY(curso_id,aula_id));
            CREATE TABLE configuracoes (chave TEXT PRIMARY KEY, valor TEXT);
            CREATE TABLE resultados_avaliacao (id INTEGER PRIMARY KEY AUTOINCREMENT, acertos INTEGER NOT NULL, total INTEGER NOT NULL, percentual INTEGER NOT NULL, respostas_json TEXT, criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
            CREATE TABLE feedback_plataforma (id INTEGER PRIMARY KEY AUTOINCREMENT, clareza INTEGER NOT NULL, navegacao INTEGER NOT NULL, utilidade INTEGER NOT NULL, confianca INTEGER NOT NULL, imagens INTEGER NOT NULL, comentario TEXT, criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
            CREATE TABLE eventos_uso (id INTEGER PRIMARY KEY AUTOINCREMENT, evento TEXT NOT NULL, detalhe TEXT, criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
            ''')
    def conectar(self):
        return sqlite3.connect(self.caminho, factory=ConexaoComFechamento)
    def fechar(self):
        self.caminho.unlink(missing_ok=True)
