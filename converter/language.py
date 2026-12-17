from converter.config import LANG_SAMPLE_LIMIT, RTL_LANGUAGES


def detect_language(text: str) -> str:
    sample = text[:LANG_SAMPLE_LIMIT].strip()
    if not sample:
        return "und"
    try:
        from langdetect import detect

        return detect(sample)
    except Exception:
        return "und"


def resolve_language(sample_text: str, lang: str = "auto") -> str:
    if lang == "auto":
        lang = detect_language(sample_text)
    return lang or "und"


def get_text_direction(lang: str) -> str:
    language_code = lang.lower().split("-")[0]
    return "rtl" if language_code in RTL_LANGUAGES else "ltr"
