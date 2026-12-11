import flet as ft
import servicos.produtos as servico
import servicos.avaliacoes as avaliacoes
from interface.componentes import aviso


def catalogo(page, ao_mudar):
    carrinho = page.data.setdefault("carrinho", {})
    grade = ft.GridView(expand=True, max_extent=260, child_aspect_ratio=0.7,
                        spacing=10, run_spacing=10)
    busca = ft.TextField(label="Buscar produto")

    def comprar(produto_id):
        if servico.adicionar_ao_carrinho(carrinho, produto_id):
            desenhar()
            ao_mudar()
            aviso(page, "Item adicionado ao carrinho.")
            page.update()

    def cartao(produto):
        produto_id, nome, descricao, preco, estoque, emoji = produto
        disponivel = estoque - carrinho.get(produto_id, 0)
        return ft.Card(content=ft.Container(padding=10, content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(emoji, size=48),
                ft.Text(nome, weight=ft.FontWeight.BOLD),
                ft.Text(descricao, size=12),
                ft.Text(avaliacoes.resumo(produto_id), color=ft.Colors.AMBER),
                ft.Text(servico.formatar_preco(preco), size=18),
                ft.Text(f"{disponivel} disponíveis" if disponivel else "Esgotado"),
                ft.Button("Adicionar", disabled=disponivel == 0,
                          on_click=lambda e: comprar(produto_id)),
            ],
        )))

    ordenacoes = {
        "Padrão": (lambda p: p[0], False),
        "Melhor avaliados": (lambda p: avaliacoes.media(p[0]), True),
        "Pior avaliados": (lambda p: avaliacoes.media(p[0]), False),
        "Maior preço": (lambda p: p[3], True),
        "Menor preço": (lambda p: p[3], False),
        "Nome (A-Z)": (lambda p: p[1].lower(), False),
    }
    ordem = ft.Dropdown(label="Ordenar por", value="Padrão", width=220,
                        options=[ft.dropdown.Option(nome) for nome in ordenacoes])
    nota_minima = ft.Dropdown(label="Avaliação mínima", value="0", width=220,
                              options=[ft.dropdown.Option(key="0", text="Todas")] +
                                      [ft.dropdown.Option(key=str(n), text=f"{n}+ estrelas") for n in range(1, 6)])
    maior_preco = max((p[3] for p in servico.listar()), default=0) / 100
    texto_preco = ft.Text()
    preco_maximo = ft.Slider(min=0, max=maior_preco, value=maior_preco)
    so_estoque = ft.Checkbox(label="Somente disponíveis")

    def desenhar():
        termo = (busca.value or "").strip().lower()
        limite = round(preco_maximo.value * 100)
        minimo = int(nota_minima.value)
        texto_preco.value = f"Preço até {servico.formatar_preco(limite)}"

        lista = [
            p for p in servico.listar()
            if termo in p[1].lower()
            and p[3] <= limite
            and avaliacoes.media(p[0]) >= minimo
            and (not so_estoque.value or p[4] - carrinho.get(p[0], 0) > 0)
        ]
        chave, inverso = ordenacoes[ordem.value]
        lista.sort(key=chave, reverse=inverso)
        grade.controls = [cartao(p) for p in lista] or [ft.Text("Nenhum produto encontrado.")]

    def filtrar(e):
        desenhar()
        page.update()

    def limpar(e):
        busca.value = ""
        ordem.value = "Padrão"
        nota_minima.value = "0"
        preco_maximo.value = maior_preco
        so_estoque.value = False
        filtrar(e)

    busca.on_change = filtrar
    ordem.on_select = filtrar
    nota_minima.on_select = filtrar
    preco_maximo.on_change = filtrar
    so_estoque.on_change = filtrar
    desenhar()

    barra_lateral = ft.Container(
        width=250,
        padding=10,
        border_radius=10,
        bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
        content=ft.Column(scroll=ft.ScrollMode.AUTO, spacing=15, controls=[
            ft.Text("Filtros", size=20, weight=ft.FontWeight.BOLD),
            busca,
            ordem,
            nota_minima,
            texto_preco,
            preco_maximo,
            so_estoque,
            ft.Button("Limpar filtros", icon=ft.Icons.FILTER_ALT_OFF, on_click=limpar),
        ]),
    )

    return ft.Row(expand=True, vertical_alignment=ft.CrossAxisAlignment.STRETCH,
                  controls=[barra_lateral, grade])
