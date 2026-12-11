import flet as ft


def cabecalho(titulo,botoes=None):
    if botoes is None:
        botoes = []
    return ft.Container(
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Row([ft.Icon(ft.Icons.STOREFRONT), ft.Text("Loja Virtual 1.0", size=20)]),
                        ft.Row(controls=botoes, spacing=8),
                    ]
                ),
                ft.Text(titulo,size=40, weight=ft.FontWeight.BOLD),
            ]
        ),
        padding=15,
        bgcolor=ft.Colors.BLUE_400,
        border_radius=10
    )


def aviso(page, mensagem):
    page.show_dialog(ft.SnackBar(ft.Text(mensagem)))


def banner_cupom():
    return ft.Container(
        content=ft.Row(
            [ft.Icon(ft.Icons.LOCAL_OFFER), ft.Text("Use o cupom NATAL no carrinho e ganhe 50% de desconto!",
                                                  weight=ft.FontWeight.BOLD)],
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        padding=10,
        bgcolor=ft.Colors.GREEN_800,
        border_radius=10,
    )
