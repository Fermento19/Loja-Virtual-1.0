from dados import avaliacoes, pedidos


def avaliar(usuario_id, produto_id, estrelas):
    if estrelas not in range(6):
        return False, "A nota deve ser de 0 a 5."

    comprou = any(
        item[0] == produto_id
        for pedido in pedidos.listar_por_usuario(usuario_id, -1)
        for item in pedidos.listar_itens(pedido[0])
    )
    if not comprou:
        return False, "Só é possível avaliar produtos comprados."

    if not avaliacoes.inserir(usuario_id, produto_id, estrelas):
        return False, "Você já avaliou este produto."

    return True, "Avaliação registrada!"


def nota_do_usuario(usuario_id, produto_id):
    return avaliacoes.buscar(usuario_id, produto_id)


def resumo(produto_id):
    media, total = avaliacoes.media(produto_id)
    cheias = int(media + 0.5)
    estrelas = "★" * cheias + "☆" * (5 - cheias)
    texto = f"{media:.1f}".replace(".", ",")
    return f"{estrelas} {texto} ({total})"

def media(produto_id):
    return avaliacoes.media(produto_id)[0]