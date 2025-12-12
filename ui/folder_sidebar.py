import flet as ft
from controllers.folders_controller import FoldersController

class FolderSidebar(ft.Column):
    def __init__(self, page: ft.Page, on_select):
        super().__init__(spacing=8, width=260, scroll="auto")
        self.page = page
        self.on_select = on_select
        self.build_initial()

    def build_initial(self):
        self.controls = [
            ft.Row([ft.Text("Carpetas", weight="bold", size=16), ft.Container(expand=True)]),
            ft.ElevatedButton("Todas", on_click=lambda e: self.on_select(None)),
            ft.Container(height=8)
        ]
        self.refresh_list()

    def refresh_list(self):
        folders = FoldersController.list_folders()
        base = self.controls[:3]
        for f in folders:
            base.append(ft.TextButton(f["name"], on_click=lambda e, fid=f["id"]: self.on_select(fid)))
        self.controls = base
        try:
            self.page.update()
        except Exception:
            pass
