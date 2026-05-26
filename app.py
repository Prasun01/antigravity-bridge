import flet as ft

def main(page: ft.Page):
    page.title = "Antigravity Bridge"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#121212"
    page.padding = 20

    # Modern header
    header = ft.Text("Antigravity Bridge", size=32, weight=ft.FontWeight.BOLD, color=ft.colors.BLUE_200)
    
    # Chat output placeholder
    chat_list = ft.ListView(expand=True, spacing=10)
    
    # Input area
    input_field = ft.TextField(hint_text="Talk to the bridge...", expand=True, bgcolor="#1e1e1e", border_radius=10)
    send_button = ft.IconButton(icon=ft.icons.SEND_ROUNDED, icon_color="blue")

    # Add to page
    page.add(
        header,
        chat_list,
        ft.Row([input_field, send_button])
    )

ft.app(target=main)
