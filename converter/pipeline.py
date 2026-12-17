from pathlib import Path
from typing import Callable

from converter.extractors import convert_docx, convert_pdf, convert_pptx, convert_txt


def convert_document(
    file_path: Path,
    ext: str,
    title: str,
    lang: str = "auto",
    on_progress: Callable[[int, int], None] | None = None,
) -> tuple[str, str, str]:
    ext = ext.lower()
    if ext == ".pdf":
        return convert_pdf(file_path, title, lang, on_progress=on_progress)
    if ext == ".docx":
        return convert_docx(file_path, title, lang)
    if ext == ".pptx":
        return convert_pptx(file_path, title, lang)
    if ext == ".txt":
        return convert_txt(file_path, title, lang)
    raise ValueError(f"Unsupported file type: {ext}")
