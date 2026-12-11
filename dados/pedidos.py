from dados.conexao import Database


def criar_tabelas_pedidos():
    db = Database()
    try:
        db.cursor.executescript("""
            CREATE TABLE IF NOT EXISTS pedidos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER NOT NULL,
                data TEXT NOT NULL,
                pagamento TEXT NOT NULL,
                cupom TEXT,
                desconto INTEGER NOT NULL,
                total INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS pedido_itens (
                pedido_id INTEGER NOT NULL,
                produto_id INTEGER NOT NULL,
                nome TEXT NOT NULL,
                preco INTEGER NOT NULL,
                quantidade INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS avaliacoes (
                usuario_id INTEGER NOT NULL,
                produto_id INTEGER NOT NULL,
                estrelas INTEGER NOT NULL CHECK (estrelas BETWEEN 0 AND 5),
                UNIQUE (usuario_id, produto_id)
            );
        """)
        db.conexao.commit()
    finally:
        db.fechar()


def registrar(usuario_id, data, pagamento, cupom, desconto, total, itens):

    db = Database()
    try:
        db.cursor.execute(
            "INSERT INTO pedidos (usuario_id, data, pagamento, cupom, desconto, total) VALUES (?, ?, ?, ?, ?, ?)",
            (usuario_id, data, pagamento, cupom, desconto, total))
        pedido_id = db.cursor.lastrowid

        for produto_id, nome, preco, quantidade in itens:
            db.cursor.execute(
                "UPDATE produtos SET estoque = estoque - ? WHERE id = ? AND estoque >= ?",
                (quantidade, produto_id, quantidade))
            if db.cursor.rowcount == 0:
                db.conexao.rollback()
                return None
            db.cursor.execute("INSERT INTO pedido_itens VALUES (?, ?, ?, ?, ?)",
                              (pedido_id, produto_id, nome, preco, quantidade))

        db.conexao.commit()
        return pedido_id
    finally:
        db.fechar()


def listar_por_usuario(usuario_id, limite=10):
    db = Database()
    try:
        db.cursor.execute(
            "SELECT id, data, pagamento, cupom, desconto, total FROM pedidos "
            "WHERE usuario_id = ? ORDER BY id DESC LIMIT ?", (usuario_id, limite))
        return db.cursor.fetchall()
    finally:
        db.fechar()


def listar_itens(pedido_id):
    db = Database()
    try:
        db.cursor.execute(
            "SELECT produto_id, nome, preco, quantidade FROM pedido_itens WHERE pedido_id = ?", (pedido_id,))
        return db.cursor.fetchall()
    finally:
        db.fechar()
