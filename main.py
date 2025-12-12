import flet as ft
from ui.home_view import HomeView
from ui.note_editor import NoteEditorView

def main(page: ft.Page):
    page.title = "AppNotas - Dark"
    page.window_width = 1200
    page.window_height = 760
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = "auto"

    def route_change(e):
        route = page.route
        page.views.clear()

        if route == "/" or route == "":
            page.views.append(HomeView(page))

        elif route.startswith("/edit/"):
            nid = route.split("/edit/")[1]
            page.views.append(NoteEditorView(page, nid))

        elif route == "/new":
            page.views.append(NoteEditorView(page, None))

        else:
            page.views.append(HomeView(page))

        page.update()

    page.on_route_change = route_change
    page.go("/")

ft.app(target=main)
