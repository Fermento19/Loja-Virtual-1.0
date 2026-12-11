import sqlite3
from dados.conexao import Database


def inserir(usuario_id, produto_id, estrelas):
    db = Database()
    try:
        db.cursor.execute("INSERT INTO avaliacoes VALUES (?, ?, ?)", (usuario_id, produto_id, estrelas))
        db.conexao.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        db.fechar()


def media(produto_id):

    db = Database()
    try:
        db.cursor.execute("SELECT AVG(estrelas), COUNT(*) FROM avaliacoes WHERE produto_id = ?", (produto_id,))
        valor, total = db.cursor.fetchone()
        return (valor or 0), total
    finally:
        db.fechar()


def buscar(usuario_id, produto_id):
    db = Database()
    try:
        db.cursor.execute("SELECT estrelas FROM avaliacoes WHERE usuario_id = ? AND produto_id = ?",
                          (usuario_id, produto_id))
        linha = db.cursor.fetchone()
        return None if linha is None else linha[0]
    finally:
        db.fechar()
