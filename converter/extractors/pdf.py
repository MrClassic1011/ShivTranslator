import logging
from pathlib import Path
from typing import Callable

import pdfplumber

from converter.config import LANG_SAMPLE_LIMIT
from converter.html_builder import (
    render_paragraphs,
    render_section,
    render_table,
    wrap_html_document,
)
from converter.text_utils import build_paragraphs

logging.getLogger("pdfminer").setLevel(logging.ERROR)


def _extract_page_html(page) -> str:
    tables = sorted(page.find_tables(), key=lambda table: table.bbox[1])
    width = page.width
    height = page.height
    output: list[str] = []
    y = 0.0

    def add_text_band(y0: float, y1: float) -> None:
        if y1 - y0 < 2:
            return
        text = page.within_bbox((0, y0, width, y1)).extract_text()
        output.append(render_paragraphs(build_paragraphs(text or "")))

    for table in tables:
        _, top, _, bottom = table.bbox
        add_text_band(y, top)
        rows = table.extract()
        if rows and any(any(cell for cell in row) for row in rows):
            output.append(render_table(rows))
        y = max(y, bottom)

    add_text_band(y, height)
    return "".join(output)


def convert_pdf(
    file_path: Path,
    title: str,
    lang: str = "auto",
    on_progress: Callable[[int, int], None] | None = None,
) -> tuple[str, str, str]:
    body: list[str] = []
    detected_text: list[str] = []
    sample_len = 0

    with pdfplumber.open(file_path) as pdf:
        total = len(pdf.pages)
        for i, page in enumerate(pdf.pages, 1):
            if lang == "auto" and sample_len < LANG_SAMPLE_LIMIT:
                extracted = page.extract_text() or ""
                if extracted.strip():
                    detected_text.append(extracted)
                    sample_len += len(extracted)

            page_html = _extract_page_html(page)
            body.append(render_section(f"p{i}", page_html, label=f"Page {i} / {total}"))
            if on_progress:
                on_progress(i, total)

    return wrap_html_document(title, "".join(body), "\n".join(detected_text), lang)
