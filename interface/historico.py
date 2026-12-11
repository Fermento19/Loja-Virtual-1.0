import flet as ft
import interface.componentes as componentes
import dados.pedidos
import servicos.avaliacoes as avaliacoes
from servicos.produtos import formatar_preco as preco


def tela_historico(page):
    usuario_id = page.data["id"]
    lista = ft.ListView(expand=True, spacing=10, padding=10)

    def pedir_confirmacao(produto_id, nome, estrelas):
        def confirmar(e):
            _, msg = avaliacoes.avaliar(usuario_id, produto_id, estrelas)
            page.pop_dialog()
            componentes.aviso(page, msg)
            desenhar()
            page.update()

        page.show_dialog(ft.AlertDialog(
            title=ft.Text("Confirmar avaliação"),
            content=ft.Text(f"Dar {estrelas} estrela(s) para {nome}? Não será possível alterar."),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: page.pop_dialog()),
                ft.TextButton("Confirmar", on_click=confirmar),
            ],
        ))

    def area_estrelas(produto_id, nome):
        nota = avaliacoes.nota_do_usuario(usuario_id, produto_id)
        if nota is not None:
            return ft.Text("Sua nota: " + "★" * nota + "☆" * (5 - nota), color=ft.Colors.AMBER)

        botoes = [
            ft.IconButton(ft.Icons.STAR_BORDER, tooltip=f"{n} estrela(s)",
                          on_click=lambda e, n=n: pedir_confirmacao(produto_id, nome, n))
            for n in range(1, 6)
        ]
        zero = ft.TextButton("Nota 0", on_click=lambda e: pedir_confirmacao(produto_id, nome, 0))
        return ft.Row([ft.Text("Avaliar:"), *botoes, zero], spacing=0)

    def cartao(pedido):
        pedido_id, data, pagamento, cupom, desconto, total = pedido
        controles = [ft.Text(f"Pedido nº {pedido_id} - {data}", weight=ft.FontWeight.BOLD),
                     ft.Text(f"Pagamento: {pagamento}")]

        for produto_id, nome, valor, quantidade in dados.pedidos.listar_itens(pedido_id):
            controles.append(ft.Text(f"{quantidade}x {nome} - {preco(valor * quantidade)}"))
            controles.append(area_estrelas(produto_id, nome))

        if cupom:
            controles.append(ft.Text(f"Cupom {cupom}: - {preco(desconto)}"))
        controles.append(ft.Text(f"Total: {preco(total)}", size=18))
        return ft.Card(content=ft.Container(padding=10, content=ft.Column(controles)))

    def desenhar():
        pedidos = dados.pedidos.listar_por_usuario(usuario_id)
        if usuario_id == 0:
            lista.controls = [ft.Text("Faça login para ver seu histórico.", size=20)]
        elif not pedidos:
            lista.controls = [ft.Text("Você ainda não fez compras.", size=20)]
        else:
            lista.controls = [cartao(p) for p in pedidos]

    desenhar()

    return ft.View(
        route="/historico",
        controls=[
            componentes.cabecalho("Histórico de Compras", [
                ft.Button("Início", icon=ft.Icons.HOME, on_click=lambda e: page.navigate("/inicio"))]),
            lista,
        ],
    )
