import flet as ft
from typing import Optional, List
from controllers.notes_controller import NotesController
from services.export_service import ExportService

class NoteEditorView(ft.View):
    def __init__(self, page: ft.Page, note_id: Optional[str] = None):
        super().__init__(route=f"/edit/{note_id}" if note_id else "/new")
        self.page = page
        self.note_id = note_id

        self.title_field = ft.TextField(label="Título", width=760)
        self.content_field = ft.TextField(label="Contenido", multiline=True, min_lines=12, width=760)
        self.tags_field = ft.TextField(label="Etiquetas (coma)", width=420)
        self.pinned_cb = ft.Checkbox(label="Fijar nota")
        self.encrypt_cb = ft.Checkbox(label="Encriptar nota (sensible)")

        self.save_btn = ft.ElevatedButton("Guardar", on_click=self.save)
        self.delete_btn = ft.ElevatedButton("Eliminar", on_click=self.delete_note, bgcolor=ft.Colors.ERROR_CONTAINER)
        self.export_pdf_btn = ft.ElevatedButton("Exportar PDF", on_click=self.export_pdf)
        self.export_word_btn = ft.ElevatedButton("Exportar Word", on_click=self.export_word)
        self.back_btn = ft.TextButton("Volver", on_click=lambda e: self.page.go("/"))

        self._build_view()
        if self.note_id:
            self._load_note()

    def _build_view(self):
        header = ft.Row([self.back_btn, ft.Container(expand=True), self.save_btn])
        self.content = ft.Column(
            controls=[
                header,
                ft.Row([self.title_field]),
                ft.Row([self.content_field]),
                ft.Row([self.tags_field, ft.Container(width=12), self.pinned_cb, ft.Container(width=8), self.encrypt_cb]),
                ft.Row([self.export_pdf_btn, ft.Container(width=8), self.export_word_btn, ft.Container(width=8), self.delete_btn])
            ],
            scroll="auto",
            expand=True
        )
        self.controls = [ft.AppBar(title=ft.Text("Editor de Nota", color=ft.Colors.ON_SURFACE)), self.content]

    def _load_note(self):
        n = NotesController.get_note(self.note_id)
        if not n:
            return
        if n.get("encrypted", False):
            content = NotesController.decrypt_content(n)
        else:
            content = n.get("content", "")
        self.title_field.value = n.get("title", "")
        self.content_field.value = content
        self.tags_field.value = ", ".join(n.get("tags", []))
        self.pinned_cb.value = n.get("pinned", False)
        self.encrypt_cb.value = n.get("encrypted", False)
        self.page.update()

    def save(self, e: ft.ControlEvent):
        title = self.title_field.value or "Sin título"
        content = self.content_field.value or ""
        tags = [t.strip() for t in (self.tags_field.value or "").split(",") if t.strip()]
        pinned = bool(self.pinned_cb.value)
        encrypted = bool(self.encrypt_cb.value)

        if self.note_id:
            NotesController.update_note(self.note_id, title, content, tags=tags, pinned=pinned, encrypted=encrypted)
            self.page.snack_bar = ft.SnackBar(ft.Text("Nota actualizada"))
        else:
            NotesController.create_note(title, content, tags=tags, pinned=pinned, encrypted=encrypted)
            self.page.snack_bar = ft.SnackBar(ft.Text("Nota creada"))

        self.page.snack_bar.open = True
        self.page.go("/")
        self.page.update()

    def delete_note(self, e: ft.ControlEvent):
        if self.note_id:
            NotesController.delete_note(self.note_id)
            self.page.go("/")
            self.page.update()

    def export_pdf(self, e: ft.ControlEvent):
        title = self.title_field.value or "Sin título"
        content = self.content_field.value or ""
        es = ExportService()
        import datetime
        filename = f"{title.replace(' ','_')}_{datetime.datetime.utcnow().strftime('%Y%m%d%H%M%S')}.pdf"
        path = es.export_pdf(filename, title, content)
        self.page.snack_bar = ft.SnackBar(ft.Text(f"Exportado: {path}"))
        self.page.snack_bar.open = True
        self.page.update()

    def export_word(self, e: ft.ControlEvent):
        title = self.title_field.value or "Sin título"
        content = self.content_field.value or ""
        es = ExportService()
        import datetime
        filename = f"{title.replace(' ','_')}_{datetime.datetime.utcnow().strftime('%Y%m%d%H%M%S')}.docx"
        path = es.export_word(filename, title, content)
        self.page.snack_bar = ft.SnackBar(ft.Text(f"Exportado: {path}"))
        self.page.snack_bar.open = True
        self.page.update()
