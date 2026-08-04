import asyncio

import flet
from flet import ThemeMode, View, Colors, ListView, Icons, ListTile, Image, Column, Text, \
    Pagelet, NavigationBar, NavigationBarDestination, ScrollMode, FontWeight, TextOverflow, Card, Row, Icon

from src.app_endpoints import get_produtos


def main(page: flet.Page):
    # Configurações
    page.title = "Exemplo de API"
    page.theme_mode = ThemeMode.DARK  # ou ThemeMode.Light
    page.window.width = 400
    page.window.height = 700
    # Funções

    # Navegar
    def navegar(route):
        asyncio.create_task(
            page.push_route(route)
        )

    def montar_lista_produtos():
        print("Fazer")
        list_view.controls.clear()

        lista_dados = get_produtos()

        for item in lista_dados["products"]:
            list_view.controls.append(
                Card(
                    height=250,
                    content=Row([
                        Image(src=item["images"][0], width=60, height=150),
                        Column([
                            Text(item["title"], weight=FontWeight.BOLD, color=Colors.WHITE),
                            Text(item["description"], max_lines=4, overflow=TextOverflow.ELLIPSIS, color=Colors.WHITE),
                            Text(item["category"], max_lines=4, overflow=TextOverflow.ELLIPSIS, color=Colors.WHITE),
                            Text(item["price"], max_lines=4, overflow=TextOverflow.ELLIPSIS, color=Colors.GREEN),
                            Text(item["discountPercentage"], max_lines=4, overflow=TextOverflow.ELLIPSIS, color=Colors.GREEN),
                            Text(item["rating"], max_lines=4, overflow=TextOverflow.ELLIPSIS, color=Colors.WHITE),
                            Text(item["stock"], max_lines=4, overflow=TextOverflow.ELLIPSIS, color=Colors.WHITE),
                            Text(item["tags"], max_lines=4, overflow=TextOverflow.ELLIPSIS, color=Colors.WHITE),

                        ]),
                    ],
                        margin=1
                    ),
                )
            )
        # TODO: Montar a lista de personagens do seu jeito, capricha ein


    # Gerenciar as telas(routes)
    def route_change():

        # montar_lista()
        montar_lista_produtos()

        page.views.clear()

        page.views.append(
            View(
                route="/",
                controls=[
                    flet.AppBar(
                        title=Text("Produtos", weight=FontWeight.BOLD),
                        bgcolor=Colors.BLUE
                    ),
                    Column([
                        pagelet,
                    ])
                ],
                padding=0
            )
        )

    # Voltar
    async def view_pop(e):
        if e.view is not None:
            page.views.remove(e.view)
            top_view = page.views[-1]
            await page.push_route(top_view.route)

    # Componentes
    list_view = ListView(height=600)

    pagelet = Pagelet(
        navigation_bar=NavigationBar(
            destinations=[
                NavigationBarDestination(icon=Icons.MAN, label="Produtos"),
                NavigationBarDestination(icon=Icons.BLUR_ON, label="configuracoes"),
            ],
            on_change=get_produtos(),
        ),
        content=Column([
            list_view,
        ],
            scroll=ScrollMode.HIDDEN,
            height=500
        ),
        height=600,
    )

    #  eventos
    page.on_route_change = route_change
    page.on_view_pop = view_pop

    route_change()


flet.run(main)
