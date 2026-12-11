from dados.conexao import Database

def criar_tabela_usuarios():
    db = Database()

    try:
        db.cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                senha TEXT NOT NULL
            )
        """)

        db.conexao.commit()

    finally:
        db.fechar()

def inserir(nome, email, senha):
    db = Database()

    try:
        db.cursor.execute("""
            INSERT INTO usuarios (nome, email, senha)
            VALUES (?, ?, ?)
        """, (nome, email, senha))

        db.conexao.commit()

    finally:
        db.fechar()

def buscar_por_email(email):
    db = Database()

    try:
        db.cursor.execute("""
            SELECT id, nome, email, senha
            FROM usuarios
            WHERE email = ?
        """, (email,))

        usuario = db.cursor.fetchone()

        return usuario

    finally:
        db.fechar()

