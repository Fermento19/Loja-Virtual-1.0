from dados import produtos


def listar():
    return produtos.listar()


def consultar_estoque(produto_id):
    for produto in produtos.listar():
        if produto[0] == produto_id:
            return produto[4]
    return 0


def adicionar_ao_carrinho(carrinho, produto_id):
    quantidade = carrinho.get(produto_id, 0)
    if quantidade >= consultar_estoque(produto_id):
        return False
    carrinho[produto_id] = quantidade + 1
    return True


def formatar_preco(centavos):
    return f"R$ {centavos // 100},{centavos % 100:02d}"
