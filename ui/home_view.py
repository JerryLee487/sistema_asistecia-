import flet as ft
from typing import Optional, List, Dict, Any
from controllers.notes_controller import NotesController
from controllers.search_controller import SearchController
from ui.folder_sidebar import FolderSidebar
from ui.topbar import topbar
from ui.theme_manager import ThemeManager
from services.export_service import ExportService


class HomeView(ft.View):
    def __init__(self, page: ft.Page):
        super().__init__(route="/")
        self.page = page
        self.theme_mgr = ThemeManager(page)
        self.notes_ctrl = NotesController()
        self.search_ctrl = SearchController()
        self.selected_folder: Optional[str] = None

        self.search_field = ft.TextField(
            label="Buscar notas...",
            width=380,
            on_change=self.on_search
        )

        self.notes_column = ft.Column(scroll="auto", spacing=12, expand=True)
        self.sidebar = FolderSidebar(page, self.select_folder)

        # build UI
        top = topbar(self.page, self.theme_mgr.toggle, self.go_new)
        self.controls = [
            top,
            ft.Row(
                controls=[
                    self.sidebar,
                    ft.Container(width=12),
                    ft.Column(
                        controls=[
                            ft.Row([
                                self.search_field,
                                ft.Container(width=8),
                                ft.ElevatedButton("Exportar todo PDF", on_click=self.export_all_pdf)
                            ]),
                            self.notes_column
                        ],
                        expand=True
                    )
                ],
                expand=True
            )
        ]

        # load notes
        self.refresh_notes(initial=True)

    # ------------- NAVIGATION ----------------
    def go_new(self):
        self.page.go("/new")

    # ------------- FOLDERS -------------------
    def select_folder(self, folder_id: Optional[str]):
        self.selected_folder = folder_id
        self.refresh_notes()
        self.page.update()

    # ------------- SEARCH --------------------
    def on_search(self, e: ft.ControlEvent):
        q = e.control.value
        if q:
            results = self.search_ctrl.search(q)
            self._render_notes(results)
        else:
            self.refresh_notes()

    # ------------- REFRESH -------------------
    def refresh_notes(self, initial: bool = False):
        notes = NotesController.list_notes()

        if self.selected_folder:
            notes = [n for n in notes if n.get("folder_id") == self.selected_folder]

        notes = sorted(notes, key=lambda x: (not x.get("pinned", False), x.get("updated")))

        self._render_notes(notes)

        if not initial:
            self.page.update()

    # ------------- RENDER NOTES --------------
    def _render_notes(self, notes: List[Dict[str, Any]]):
        self.notes_column.controls.clear()

        for n in notes:
            title = n.get("title") or "[Sin título]"
            snippet = (n.get("content") or "")[:220]

            # --- Card ---
            card = ft.Card(
                elevation=2,
                surface_tint_color=ft.Colors.WHITE,
                margin=10,
                content=ft.Container(
                    padding=12,
                    content=ft.Column(
                        controls=[
                            ft.Row([
                                ft.Text(title, weight="bold", size=16),
                                ft.Container(expand=True),
                                ft.Row([
                                    ft.IconButton(
                                        icon=ft.Icons.PUSH_PIN if n.get("pinned") else ft.Icons.PIN_DROP_OUTLINED,
                                        on_click=lambda e, nid=n["id"]: self._toggle_pin_and_refresh(nid)
                                    ),
                                    ft.IconButton(
                                        icon=ft.Icons.EDIT,
                                        on_click=lambda e, nid=n["id"]: self.page.go(f"/edit/{nid}")
                                    ),
                                    ft.IconButton(
                                        icon=ft.Icons.DELETE,
                                        on_click=lambda e, nid=n["id"]: self.delete_note_confirm(nid)
                                    )
                                ])
                            ]),
                            ft.Text(snippet),
                        ]
                    )
                )
            )

            animated = ft.Container(
                animate=ft.Animation(300, "easeInOut"),
                content=card
            )

            self.notes_column.controls.append(animated)

        try:
            self.page.update()
        except:
            pass

    # ------------- PIN -----------------------
    def _toggle_pin_and_refresh(self, nid: str):
        NotesController.toggle_pin(nid)
        self.refresh_notes()
        self.page.update()

    # ------------- DELETE --------------------
    def delete_note_confirm(self, note_id: str):
        dlg = ft.AlertDialog(
            title=ft.Text("Eliminar nota"),
            content=ft.Text("¿Seguro deseas eliminar esta nota?"),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: self._close_dialog(dlg)),
                ft.TextButton("Eliminar", on_click=lambda e: self._delete_and_close(note_id, dlg))
            ]
        )
        self.page.dialog = dlg
        dlg.open = True
        self.page.update()

    def _close_dialog(self, dlg: ft.AlertDialog):
        dlg.open = False
        self.page.update()

    def _delete_and_close(self, note_id: str, dlg: ft.AlertDialog):
        NotesController.delete_note(note_id)
        dlg.open = False
        self.refresh_notes()
        self.page.update()

    # ------------- EXPORT PDF ----------------
    def export_all_pdf(self, e: ft.ControlEvent):
        es = ExportService()
        import datetime

        filename = f"all_notes_{datetime.datetime.utcnow().strftime('%Y%m%d%H%M%S')}.pdf"
        content = "\n\n".join(
            [f"{n.get('title')}\n{n.get('content')}" for n in NotesController.list_notes()]
        )

        path = es.export_pdf(filename, "Todas las notas", content)

        self.page.snack_bar = ft.SnackBar(ft.Text(f"Exportado: {path}"))
        self.page.snack_bar.open = True
        self.page.update()
