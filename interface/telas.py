import flet as ft
import interface.componentes
from interface.catalogo import catalogo

import servicos.login as login
import servicos.usuarios

def tela_login(page):
    tf_email = ft.TextField()
    tf_senha = ft.TextField(password=True,can_reveal_password=True)
    mensagem = ft.Text("")
    def entrar(e):

        usuario = login.validar_campos(
            tf_email.value,
            tf_senha.value
        )

        if usuario is None:

            mensagem.value = "E-mail ou senha incorretos."
            mensagem.color = ft.Colors.RED

        else:
            anterior = page.data or {}
            if anterior.get("id") == 0:
                usuario["carrinho"] = anterior.get("carrinho", {})
                usuario["cupom"] = anterior.get("cupom")
            page.data = usuario
            page.navigate("/carrinho" if usuario.get("carrinho") else "/inicio")

        page.update()
    
    def guest(e):
        page.data = {
            "id": 0,
            "nome": 'visitante',
            "email": 'email@gmail.com'
        }
        page.navigate("/inicio")

    body = ft.Container(
        ft.Column(
            controls=[
                ft.Row([ft.Text("Email: ",size=20), tf_email],alignment=ft.MainAxisAlignment.CENTER),
                ft.Row([ft.Text("Senha: ",size=20), tf_senha],alignment=ft.MainAxisAlignment.CENTER),
                mensagem,
                ft.Button("Logar", on_click=entrar),
                ft.Button("Entrar como visitante", on_click=guest)

            ],alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),expand=True,alignment=ft.Alignment.CENTER
    )
    
    return ft.View(
        route="/login",
        controls=[
            interface.componentes.cabecalho("Login", [ft.Button("Me cadastrar", on_click=lambda e: page.navigate("/cadastro"))]),
            body
        ]
    )


def tela_cad(page):
    tf_nome = ft.TextField()
    tf_email = ft.TextField()
    tf_senha = ft.TextField(password=True,can_reveal_password=True)
    mensagem = ft.Text("")
    def enviar(e):

        sucesso, msg = servicos.usuarios.cadastrar(
            tf_nome.value,
            tf_email.value,
            tf_senha.value
        )
        mensagem.value = msg

        if sucesso:
            mensagem.color = ft.Colors.GREEN
        else:
            mensagem.color = ft.Colors.RED
        
        page.update()
    

    body = ft.Container(
        ft.Column(
            controls=[
                ft.Row([ft.Text("Nome: ",size=20), tf_nome],alignment=ft.MainAxisAlignment.CENTER),
                ft.Row([ft.Text("Email: ",size=20), tf_email],alignment=ft.MainAxisAlignment.CENTER),
                ft.Row([ft.Text("Senha: ",size=20), tf_senha],alignment=ft.MainAxisAlignment.CENTER),
                mensagem,
                ft.Button("Cadastrar", on_click=enviar)

            ],alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),expand=True,alignment=ft.Alignment.CENTER
    )
    return ft.View(
        route="/cadastro",
        controls=[
            interface.componentes.cabecalho("Cadastro", [ft.Button("Fazer Login", on_click=lambda e: page.navigate("/login"))]),

            body,

            
        ]
    )

def tela_inicio(page):
    botao_carrinho = ft.Button(icon=ft.Icons.SHOPPING_CART, on_click=lambda e: page.navigate("/carrinho"))

    def atualizar_carrinho():
        total = sum(page.data.get("carrinho", {}).values())
        botao_carrinho.content = f"Carrinho ({total})"

    def sair(e):
        page.data = None
        page.navigate("/login")

    corpo = catalogo(page, atualizar_carrinho)
    atualizar_carrinho()

    return ft.View(
        route="/inicio",
        controls=[
            interface.componentes.cabecalho(
                f"Bem Vindo, {page.data['nome']}",
                [
                    botao_carrinho,
                    ft.Button("Histórico", icon=ft.Icons.HISTORY, on_click=lambda e: page.navigate("/historico")),
                    ft.Button("Sair", icon=ft.Icons.LOGOUT, on_click=sair),
                ],
            ),
            interface.componentes.banner_cupom(),
            corpo,
        ],
    )
