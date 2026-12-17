import re

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://www.cninfo.com.cn/",
}
TIMEOUT = 60
CHUNK_SIZE = 1 << 20
LANG_SAMPLE_LIMIT = 15000

SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".pptx", ".txt"}

RTL_LANGUAGES = {"ar", "fa", "he", "ur", "ps", "sd", "ug", "yi"}

SENTENCE_END = set(
    ".!?;:"
    "。！？；："
    "．"
    "؟؛"
    "।॥"
    "։"
    "۔"
    "።፧"
    "｡"
)

CLOSING_PUNCTUATION = set(
    "\"'”’»›"
    "）)]}】〕〉》」』"
)

HEADING_RE = re.compile(
    r"""
    ^\s*(
        [•●▪◦■◆▶►➢➤*-]\s+
        |
        \d+[\.\)、．]\s*
        |
        [IVXLCDMivxlcdm]+[\.\)]\s+
        |
        [A-Za-z][\.\)]\s+
        |
        第.{1,12}[章节条篇部分]
        |
        [（(]\s*\d+\s*[）)]
        |
        [（(]\s*[一二三四五六七八九十百]+\s*[）)]
        |
        [一二三四五六七八九十百]+[、]
    )
    """,
    re.VERBOSE,
)

CJK_RANGES = (
    (0x2E80, 0x2EFF),
    (0x2F00, 0x2FDF),
    (0x3000, 0x303F),
    (0x3040, 0x309F),
    (0x30A0, 0x30FF),
    (0x3100, 0x312F),
    (0x3130, 0x318F),
    (0x31F0, 0x31FF),
    (0x3400, 0x4DBF),
    (0x4E00, 0x9FFF),
    (0xAC00, 0xD7AF),
    (0xF900, 0xFAFF),
    (0xFF00, 0xFFEF),
)

CSS = """
* {
    box-sizing: border-box;
}
body {
    font-family:
        -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans",
        "Noto Sans CJK SC", "Noto Sans CJK JP", "Noto Sans CJK KR",
        "Noto Sans Devanagari", "Noto Sans Arabic", "Noto Sans Hebrew",
        "Noto Sans Bengali", "Noto Sans Tamil", "Noto Sans Thai",
        "Noto Sans Ethiopic", "Microsoft YaHei", "Yu Gothic",
        "Malgun Gothic", "Arial", sans-serif;
    max-width: 1000px;
    margin: 2rem auto;
    padding: 0 1.2rem;
    line-height: 1.8;
    color: #222;
    overflow-wrap: anywhere;
    word-break: normal;
}
p {
    margin: 0.5rem 0 1rem;
    text-align: start;
}
section.page {
    border-top: 1px dashed #bbb;
    padding-top: 0.5rem;
    margin-top: 1.5rem;
}
.pn {
    font-size: 0.75rem;
    color: #888;
    margin-bottom: 1rem;
}
.tbl {
    overflow-x: auto;
    margin: 1rem 0;
    max-width: 100%;
}
table {
    border-collapse: collapse;
    font-size: 0.9rem;
    width: 100%;
}
td, th {
    border: 1px solid #ccc;
    padding: 0.4rem 0.6rem;
    vertical-align: top;
    overflow-wrap: anywhere;
}
th {
    background: #f3f3f3;
}
[dir="rtl"] {
    text-align: right;
}
@media(prefers-color-scheme: dark) {
    body { background: #181818; color: #ddd; }
    td, th { border-color: #444; }
    th { background: #2a2a2a; }
    section.page { border-color: #555; }
}
@media print {
    body { max-width: none; margin: 0; }
    section.page { break-inside: auto; }
}
"""
