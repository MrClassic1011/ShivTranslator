from pathlib import Path

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph

from converter.html_builder import (
    render_paragraphs,
    render_section,
    render_table,
    wrap_html_document,
)


def convert_docx(
    file_path: Path,
    title: str,
    lang: str = "auto",
) -> tuple[str, str, str]:
    doc = Document(str(file_path))
    parts: list[str] = []
    sample_parts: list[str] = []

    for child in doc.element.body.iterchildren():
        tag = child.tag.split("}")[-1]
        if tag == "p":
            para = Paragraph(child, doc)
            text = para.text.strip()
            if text:
                sample_parts.append(text)
                parts.append(render_paragraphs([text]))
        elif tag == "tbl":
            table = Table(child, doc)
            rows = [[cell.text.strip() for cell in row.cells] for row in table.rows]
            if rows and any(any(cell for cell in row) for row in rows):
                parts.append(render_table(rows))

    body_html = render_section("p1", "".join(parts))
    return wrap_html_document(title, body_html, "\n".join(sample_parts), lang)
