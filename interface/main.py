import flet as ft
import interface.telas
from interface.carrinho import tela_carrinho
from interface.historico import tela_historico
from dados.pedidos import criar_tabelas_pedidos
from dados.usuarios import criar_tabela_usuarios
from dados.produtos import restaurar_catalogo


def main(page: ft.Page):
    page.window.min_width = 700
    page.window.min_height = 600
    def navegar(e):
        page.views.clear()

        if page.data is None and page.route not in ("/login", "/cadastro"):
            page.navigate("/login")
            return

        if page.route == "/login":
            page.views.append(interface.telas.tela_login(page))

        elif page.route == "/cadastro":
            page.views.append(interface.telas.tela_cad(page))

        elif page.route == "/inicio":
            page.views.append(interface.telas.tela_inicio(page))

        elif page.route == "/carrinho":
            page.views.append(tela_carrinho(page))

        elif page.route == "/historico":
            page.views.append(tela_historico(page))

        page.update()
    
    page.on_route_change = navegar

    page.navigate("/login")


criar_tabela_usuarios()
restaurar_catalogo()
criar_tabelas_pedidos()
ft.run(main)