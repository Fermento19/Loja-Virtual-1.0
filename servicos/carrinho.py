from datetime import datetime

from dados import produtos, pedidos

CUPONS = {"NATAL": 50}
PAGAMENTOS = ["Pix", "Cartão de crédito", "Boleto"]


def itens(carrinho):
    return [(p, carrinho[p[0]]) for p in produtos.listar() if p[0] in carrinho]


def diminuir(carrinho, produto_id):
    if carrinho.get(produto_id, 0) <= 1:
        carrinho.pop(produto_id, None)
    else:
        carrinho[produto_id] -= 1


def remover(carrinho, produto_id):
    carrinho.pop(produto_id, None)


def validar_cupom(codigo):
    codigo = (codigo or "").strip().upper()
    if codigo in CUPONS:
        return codigo, f"Cupom {codigo} aplicado: {CUPONS[codigo]}% de desconto!"
    return None, "Cupom inválido."


def calcular(carrinho, cupom=None):
    subtotal = sum(p[3] * qtd for p, qtd in itens(carrinho))
    desconto = subtotal * CUPONS.get(cupom, 0) // 100
    return subtotal, desconto, subtotal - desconto


def finalizar(usuario_id, carrinho, cupom, pagamento):
    if usuario_id == 0:
        return False, "Faça login para finalizar a compra."
    if not carrinho:
        return False, "Seu carrinho está vazio."
    if pagamento not in PAGAMENTOS:
        return False, "Escolha uma forma de pagamento."

    _, desconto, total = calcular(carrinho, cupom)
    lista = [(p[0], p[1], p[3], qtd) for p, qtd in itens(carrinho)]
    data = datetime.now().strftime("%d/%m/%Y %H:%M")

    pedido_id = pedidos.registrar(usuario_id, data, pagamento, cupom, desconto, total, lista)
    if pedido_id is None:
        return False, "Estoque insuficiente. Revise seu carrinho."

    carrinho.clear()
    return True, f"Pedido nº {pedido_id} confirmado! (pagamento simulado)"
