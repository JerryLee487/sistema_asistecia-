from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from docx import Document
import textwrap
import os

EXPORT_DIR = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "data", "export"))

class ExportService:
    def __init__(self, base_dir: str = EXPORT_DIR):
        self.base_dir = base_dir
        os.makedirs(self.base_dir, exist_ok=True)

    def export_pdf(self, filename: str, title: str, content: str) -> str:
        path = os.path.join(self.base_dir, filename)
        c = canvas.Canvas(path, pagesize=letter)
        width, height = letter
        margin = 50
        y = height - margin
        c.setFont("Helvetica-Bold", 14)
        c.drawString(margin, y, title)
        y -= 24
        c.setFont("Helvetica", 11)

        lines = []
        for paragraph in content.split("\n"):
            wrapped = textwrap.wrap(paragraph, 90)
            if not wrapped:
                lines.append("")
            else:
                lines.extend(wrapped)

        for line in lines:
            if y < margin + 20:
                c.showPage()
                y = height - margin
                c.setFont("Helvetica", 11)
            c.drawString(margin, y, line)
            y -= 14
        c.save()
        return path

    def export_word(self, filename: str, title: str, content: str) -> str:
        path = os.path.join(self.base_dir, filename)
        doc = Document()
        doc.add_heading(title, level=1)
        for paragraph in content.split("\n"):
            doc.add_paragraph(paragraph)
        doc.save(path)
        return path
