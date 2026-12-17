from pathlib import Path

from converter.html_builder import (
    render_paragraphs,
    render_section,
    wrap_html_document,
)
from converter.text_utils import build_paragraphs


def convert_txt(
    file_path: Path,
    title: str,
    lang: str = "auto",
) -> tuple[str, str, str]:
    raw_text = file_path.read_text(encoding="utf-8", errors="replace")
    content_html = render_paragraphs(build_paragraphs(raw_text))
    body_html = render_section("p1", content_html)
    return wrap_html_document(title, body_html, raw_text, lang)
