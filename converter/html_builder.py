import html

from converter.config import CSS
from converter.language import get_text_direction, resolve_language


def render_table(rows) -> str:
    output = ["<div class='tbl'><table>"]
    for i, row in enumerate(rows):
        tag = "th" if i == 0 else "td"
        cells = "".join(
            f"<{tag}>{html.escape((cell or '').replace(chr(10), ' ').strip())}</{tag}>"
            for cell in row
        )
        output.append(f"<tr>{cells}</tr>")
    output.append("</table></div>")
    return "".join(output)


def render_paragraphs(paragraphs: list[str]) -> str:
    return "".join(f"<p>{html.escape(p)}</p>" for p in paragraphs)


def render_section(section_id: str, content_html: str, label: str | None = None) -> str:
    header = f"<div class='pn'>{html.escape(label)}</div>" if label else ""
    return f"<section class='page' id='{html.escape(section_id, quote=True)}'>{header}{content_html}</section>"


def wrap_html_document(
    title: str,
    body_html: str,
    sample_text: str,
    lang: str = "auto",
) -> tuple[str, str, str]:
    resolved_lang = resolve_language(sample_text, lang)
    direction = get_text_direction(resolved_lang)

    document = (
        "<!DOCTYPE html>"
        f"<html lang='{html.escape(resolved_lang, quote=True)}' dir='{direction}'>"
        "<head>"
        "<meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width,initial-scale=1'>"
        f"<title>{html.escape(title)}</title>"
        f"<style>{CSS}</style>"
        "</head>"
        f"<body>{body_html}</body>"
        "</html>"
    )
    return document, resolved_lang, direction
