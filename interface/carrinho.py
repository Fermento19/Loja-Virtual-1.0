import flet as ft
import interface.componentes as componentes
import servicos.carrinho as servico
import servicos.produtos


def tela_carrinho(page):
    carrinho = page.data.setdefault("carrinho", {})
    preco = servicos.produtos.formatar_preco
    lista = ft.ListView(expand=True, spacing=10, padding=10)
    campo_cupom = ft.TextField(label="Cupom de desconto", value=page.data.get("cupom") or "", width=250)
    mensagem_cupom = ft.Text("")
    pagamento = ft.RadioGroup(content=ft.Row([ft.Radio(value=p, label=p) for p in servico.PAGAMENTOS]))

    def mudar(acao, produto_id):
        if acao == "mais":
            if not servicos.produtos.adicionar_ao_carrinho(carrinho, produto_id):
                componentes.aviso(page, "Limite do estoque atingido.")
        elif acao == "menos":
            servico.diminuir(carrinho, produto_id)
        else:
            servico.remover(carrinho, produto_id)
        desenhar()
        page.update()

    def aplicar_cupom(e):
        cupom, texto = servico.validar_cupom(campo_cupom.value)
        page.data["cupom"] = cupom
        mensagem_cupom.value = texto
        mensagem_cupom.color = ft.Colors.GREEN if cupom else ft.Colors.RED
        desenhar()
        page.update()

    def finalizar(e):
        sucesso, msg = servico.finalizar(page.data["id"], carrinho, page.data.get("cupom"), pagamento.value)
        componentes.aviso(page, msg)
        if sucesso:
            page.data["cupom"] = None
            page.navigate("/historico")
        elif page.data["id"] == 0:
            page.navigate("/login")
        else:
            desenhar()
            page.update()

    def linha(produto, quantidade):
        produto_id, nome, _, valor, _, emoji = produto
        return ft.Card(content=ft.Container(padding=10, content=ft.Row([
            ft.Text(emoji, size=32),
            ft.Column([ft.Text(nome, weight=ft.FontWeight.BOLD), ft.Text(preco(valor))], expand=True),
            ft.IconButton(ft.Icons.REMOVE, tooltip="Diminuir", on_click=lambda e: mudar("menos", produto_id)),
            ft.Text(str(quantidade), size=18),
            ft.IconButton(ft.Icons.ADD, tooltip="Aumentar", on_click=lambda e: mudar("mais", produto_id)),
            ft.Text(preco(valor * quantidade), width=110, text_align=ft.TextAlign.RIGHT),
            ft.IconButton(ft.Icons.DELETE, tooltip="Remover", on_click=lambda e: mudar("remover", produto_id)),
        ])))

    def desenhar():
        if not carrinho:
            lista.controls = [ft.Text("Seu carrinho está vazio.", size=20)]
            return

        subtotal, desconto, total = servico.calcular(carrinho, page.data.get("cupom"))
        lista.controls = [linha(p, q) for p, q in servico.itens(carrinho)] + [
            ft.Row([campo_cupom, ft.Button("Aplicar", icon=ft.Icons.LOCAL_OFFER, on_click=aplicar_cupom)]),
            mensagem_cupom,
            ft.Text(f"Subtotal: {preco(subtotal)}"),
            ft.Text(f"Desconto: - {preco(desconto)}"),
            ft.Text(f"Total: {preco(total)}", size=24, weight=ft.FontWeight.BOLD),
            ft.Text("Forma de pagamento (simulada):"),
            pagamento,
            ft.Button("Finalizar compra", icon=ft.Icons.CHECK_CIRCLE, on_click=finalizar),
        ]

    campo_cupom.on_submit = aplicar_cupom
    desenhar()

    return ft.View(
        route="/carrinho",
        controls=[
            componentes.cabecalho("Meu Carrinho", [
                ft.Button("Continuar comprando", icon=ft.Icons.ARROW_BACK,
                          on_click=lambda e: page.navigate("/inicio"))]),
            componentes.banner_cupom(),
            lista,
        ],
    )
