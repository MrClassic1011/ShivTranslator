from pathlib import Path

from pptx import Presentation

from converter.html_builder import (
    render_paragraphs,
    render_section,
    render_table,
    wrap_html_document,
)
from converter.text_utils import build_paragraphs


def convert_pptx(
    file_path: Path,
    title: str,
    lang: str = "auto",
) -> tuple[str, str, str]:
    prs = Presentation(str(file_path))
    body: list[str] = []
    sample_parts: list[str] = []
    total = len(prs.slides)

    for i, slide in enumerate(prs.slides, 1):
        parts: list[str] = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                raw_text = "\n".join(p.text for p in shape.text_frame.paragraphs)
                if raw_text.strip():
                    sample_parts.append(raw_text)
                    parts.append(render_paragraphs(build_paragraphs(raw_text)))
            if shape.has_table:
                rows = [
                    [cell.text.strip() for cell in row.cells]
                    for row in shape.table.rows
                ]
                if rows and any(any(cell for cell in row) for row in rows):
                    parts.append(render_table(rows))

        body.append(render_section(f"p{i}", "".join(parts), label=f"Slide {i} / {total}"))

    return wrap_html_document(title, "".join(body), "\n".join(sample_parts), lang)
