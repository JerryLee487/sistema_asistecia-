import flet as ft
from typing import Callable

def topbar(page: ft.Page, theme_toggle: Callable[[], None], on_new: Callable[[], None]) -> ft.Container:
    left = ft.Row(controls=[ft.Icon(ft.Icons.NOTE), ft.Text("  AppNotas", weight="bold", size=18)], alignment=ft.MainAxisAlignment.START)
    right = ft.Row(controls=[
        ft.IconButton(icon=ft.Icons.BRIGHTNESS_6, tooltip="Toggle theme", on_click=lambda e: theme_toggle()),
        ft.IconButton(icon=ft.Icons.SEARCH, tooltip="Buscar", on_click=lambda e: page.focus()),
        ft.ElevatedButton("Nueva Nota", on_click=lambda e: on_new())
    ], alignment=ft.MainAxisAlignment.END)
    return ft.Container(
        ft.Row(controls=[left, ft.Container(expand=True), right], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        padding=ft.padding.symmetric(horizontal=12, vertical=8),
        bgcolor=ft.Colors.SURFACE
    )
