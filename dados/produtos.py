from dados.conexao import Database
from dados.catalogo_padrao import PRODUTOS


def restaurar_catalogo():
    db = Database()
    try:
        db.cursor.execute("DROP TABLE IF EXISTS produtos")
        db.cursor.execute("""
            CREATE TABLE produtos (
                id INTEGER PRIMARY KEY,
                nome TEXT NOT NULL,
                descricao TEXT,
                preco INTEGER NOT NULL,
                estoque INTEGER NOT NULL DEFAULT 0,
                emoji TEXT
            )
        """)
        db.cursor.executemany("INSERT INTO produtos VALUES (?, ?, ?, ?, ?, ?)", PRODUTOS)
        db.conexao.commit()
    finally:
        db.fechar()


def listar():
    db = Database()
    try:
        db.cursor.execute("SELECT * FROM produtos ORDER BY id")
        return db.cursor.fetchall()
    finally:
        db.fechar()


def atualizar_estoque(produto_id, quantidade):
    db = Database()
    try:
        db.cursor.execute("UPDATE produtos SET estoque = ? WHERE id = ?", (quantidade, produto_id))
        db.conexao.commit()
    finally:
        db.fechar()
