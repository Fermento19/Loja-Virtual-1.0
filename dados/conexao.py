import sqlite3

class Database:

    def __init__(self):
        self.conexao = None
        self.cursor = None
        self.conectar()

    def conectar(self):
        self.conexao = sqlite3.connect("banco.db")
        self.cursor = self.conexao.cursor()

    def verificar_conexao(self):
        try:
            self.cursor.execute("SELECT 1")
        except sqlite3.Error:
            self.conectar()

    def fechar(self):
        self.conexao.close()

