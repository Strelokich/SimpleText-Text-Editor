import flet as ft


def main(page: ft.Page):
    page.title = "AI Hub"
    page.padding = 0
    page.theme_mode = ft.ThemeMode.DARK

    sidebar = ft.Container(
        width=260,
        padding=20,
        content=ft.Column([
            ft.Text("AI HUB", size=24, weight=ft.FontWeight.BOLD),

            ft.TextField(
                hint_text="Поиск",
            ),

            ft.ElevatedButton(
                "+ Новая группа"
            ),

            ft.Divider(),

            ft.Text("Учёба"),
            ft.TextButton("🤖 GPT"),
            ft.TextButton("✨ Gemini"),

            ft.Text("Программирование"),
            ft.TextButton("🧠 Claude"),
            ft.TextButton("🤖 GPT"),
        ])
    )

    messages = ft.ListView(
        expand=True,
        spacing=15,
    )

    message_input = ft.TextField(
        hint_text="Напишите сообщение...",
        expand=True,
    )

    chat = ft.Column(
        expand=True,
        controls=[
            ft.Container(
                padding=20,
                content=ft.Text(
                    "ChatGPT",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                ),
            ),

            messages,

            ft.Container(
                padding=20,
                content=ft.Row([
                    message_input,
                    ft.IconButton(
                        icon=ft.Icons.SEND
                    ),
                ]),
            ),
        ],
    )

    page.add(
        ft.Row(
            expand=True,
            spacing=0,
            controls=[
                sidebar,
                ft.VerticalDivider(width=1),
                chat,
            ],
        )
    )


ft.run(main)