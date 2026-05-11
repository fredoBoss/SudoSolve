import flet as ft


def main(page: ft.Page):
    page.title = "SudoSolve"
    page.bgcolor = ft.Colors.BLUE_GREY_900
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    def go_start(e):
        page.clean()
        page.add(start_view())

    def go_welcome(e):
        page.clean()
        page.add(welcome_view())

    def welcome_view():
        return ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=0,
            controls=[
                # Sudoku grid decoration
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=5,
                    controls=[
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.BLUE_400, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.WHITE24, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.BLUE_400, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.WHITE24, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.BLUE_400, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.WHITE24, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.BLUE_400, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.WHITE24, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.BLUE_400, border_radius=4),
                    ],
                ),
                ft.Container(height=8),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=5,
                    controls=[
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.WHITE24, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.BLUE_300, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.WHITE24, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.BLUE_300, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.WHITE24, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.BLUE_300, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.WHITE24, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.BLUE_300, border_radius=4),
                        ft.Container(width=20, height=20, bgcolor=ft.Colors.WHITE24, border_radius=4),
                    ],
                ),
                ft.Container(height=40),
                # Title
                ft.Text(
                    "Welcome to SudoSolve",
                    size=36,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.WHITE,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=14),
                # Subtitle
                ft.Text(
                    "This is your Sudoku practice partner",
                    size=17,
                    color=ft.Colors.BLUE_200,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=52),
                # Start button
                ft.ElevatedButton(
                    "Start Playing",
                    width=230,
                    height=56,
                    style=ft.ButtonStyle(
                        color=ft.Colors.WHITE,
                        bgcolor=ft.Colors.BLUE_500,
                        shape=ft.RoundedRectangleBorder(radius=14),
                        elevation=6,
                    ),
                    on_click=go_start,
                ),
                ft.Container(height=16),
                ft.Text(
                    "Free · No account needed",
                    size=12,
                    color=ft.Colors.WHITE38,
                ),
            ],
        )

    def option_card(icon, title, subtitle, btn_label, btn_color, on_click):
        return ft.Container(
            width=320,
            padding=24,
            border_radius=16,
            bgcolor=ft.Colors.BLUE_GREY_800,
            content=ft.Column(
                spacing=12,
                controls=[
                    ft.Row(
                        spacing=12,
                        controls=[
                            ft.Icon(icon, color=btn_color, size=32),
                            ft.Column(
                                spacing=2,
                                controls=[
                                    ft.Text(title, size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                                    ft.Text(subtitle, size=13, color=ft.Colors.BLUE_200),
                                ],
                            ),
                        ],
                    ),
                    ft.ElevatedButton(
                        btn_label,
                        width=272,
                        height=44,
                        style=ft.ButtonStyle(
                            color=ft.Colors.WHITE,
                            bgcolor=btn_color,
                            shape=ft.RoundedRectangleBorder(radius=10),
                        ),
                        on_click=on_click,
                    ),
                ],
            ),
        )

    def go_check(e):
        pass  # wire up check answer page here

    def go_generate(e):
        pass  # wire up generate problem page here

    def start_view():
        return ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=24,
            controls=[
                ft.Text(
                    "What would you like to do?",
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.WHITE,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    "Pick an option to get started",
                    size=15,
                    color=ft.Colors.BLUE_200,
                ),
                ft.Container(height=8),
                option_card(
                    icon=ft.Icons.CHECK_CIRCLE_OUTLINE,
                    title="Check Sudoku Answer",
                    subtitle="Verify if your solution is correct",
                    btn_label="Check Answer",
                    btn_color=ft.Colors.GREEN_600,
                    on_click=go_check,
                ),
                option_card(
                    icon=ft.Icons.GRID_ON,
                    title="Generate Sudoku Problem",
                    subtitle="Get a fresh puzzle to solve",
                    btn_label="Generate Problem",
                    btn_color=ft.Colors.BLUE_600,
                    on_click=go_generate,
                ),
                ft.Container(height=8),
                ft.TextButton(
                    "Back to Welcome",
                    style=ft.ButtonStyle(color=ft.Colors.BLUE_GREY_300),
                    on_click=go_welcome,
                ),
            ],
        )

    page.add(welcome_view())


ft.app(target=main)
