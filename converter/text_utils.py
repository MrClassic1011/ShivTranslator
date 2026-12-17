import unicodedata

from converter.config import (
    CJK_RANGES,
    CLOSING_PUNCTUATION,
    HEADING_RE,
    SENTENCE_END,
)


def is_cjk(char: str) -> bool:
    if not char:
        return False
    code = ord(char)
    return any(start <= code <= end for start, end in CJK_RANGES)


def is_letter(char: str) -> bool:
    return unicodedata.category(char).startswith("L")


def is_lowercase_letter(char: str) -> bool:
    return unicodedata.category(char) == "Ll"


def ends_sentence(text: str) -> bool:
    text = text.rstrip()
    if not text:
        return False
    while text and text[-1] in CLOSING_PUNCTUATION:
        text = text[:-1].rstrip()
    if not text:
        return False
    return text[-1] in SENTENCE_END


def is_heading(line: str) -> bool:
    line = line.strip()
    if not line:
        return False
    if HEADING_RE.match(line):
        return True
    letters = [c for c in line if c.isalpha()]
    return bool(letters and len(line) < 90 and all(c.isupper() for c in letters))


def join_lines(prev: str, nxt: str) -> str:
    prev = prev.rstrip()
    nxt = nxt.lstrip()
    if not prev:
        return nxt
    if not nxt:
        return prev

    last = prev[-1]
    first = nxt[0]

    if (
        len(prev) > 1
        and len(nxt) > 1
        and last in ("-", "\u00ad")
        and is_letter(prev[-2])
        and is_lowercase_letter(nxt[0])
        and is_letter(nxt[1])
    ):
        return prev[:-1] + nxt

    if is_cjk(last) or is_cjk(first):
        return prev + nxt
    if unicodedata.category(first).startswith("P"):
        return prev + nxt
    if unicodedata.category(last) in ("Ps", "Pi"):
        return prev + nxt
    return prev + " " + nxt


def build_paragraphs(text: str) -> list[str]:
    paragraphs: list[str] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if not paragraphs:
            paragraphs.append(line)
            continue
        previous = paragraphs[-1]
        previous_is_heading = is_heading(previous) and len(previous) < 120
        current_is_heading = is_heading(line)
        if not ends_sentence(previous) and not previous_is_heading and not current_is_heading:
            paragraphs[-1] = join_lines(previous, line)
        else:
            paragraphs.append(line)
    return paragraphs
