import tempfile
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from converter import convert_document, download_file
from converter.config import SUPPORTED_EXTENSIONS

st.set_page_config(
    page_title="Document → Original-language HTML",
    page_icon="📄",
    layout="wide",
)


def _save_upload_to_temp(uploaded_file) -> tuple[Path, str, str]:
    title = uploaded_file.name
    ext = Path(title).suffix.lower() or ".pdf"
    with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tmp:
        tmp.write(uploaded_file.getbuffer())
        return Path(tmp.name), ext, title


def _download_url_to_temp(url: str) -> tuple[Path, str, str]:
    title = Path(url.split("?")[0]).name or "document.pdf"
    ext = Path(title).suffix.lower()
    if ext not in SUPPORTED_EXTENSIONS:
        ext = ".pdf"
    with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tmp:
        tmp_path = Path(tmp.name)
    download_file(url, tmp_path)
    return tmp_path, ext, title


def _render_inputs() -> tuple[str, str, object, str]:
    col_input, col_lang = st.columns([3, 1])

    with col_input:
        input_mode = st.radio(
            "Source type",
            ["Upload file", "From URL"],
            horizontal=True,
        )

    with col_lang:
        lang_choice = st.selectbox(
            "Language",
            ["auto", "en", "zh-cn", "zh-tw", "ja", "ko", "ar", "fa", "he", "hi", "fr", "de", "es", "ru", "pt"],
            index=0,
            help="Use 'auto' to detect the document's original language automatically.",
        )

    uploaded_file = None
    doc_url = ""

    if input_mode == "Upload file":
        uploaded_file = st.file_uploader(
            "Upload document",
            type=["pdf", "docx", "pptx", "txt"],
        )
    else:
        doc_url = st.text_input(
            "Document URL",
            placeholder="https://example.com/report.pdf",
        )

    return input_mode, lang_choice, uploaded_file, doc_url


def _render_result() -> None:
    if "html_output" not in st.session_state:
        return

    st.success(
        f"Converted successfully — Language: `{st.session_state['detected_lang']}` "
        f"| Direction: `{st.session_state['direction'].upper()}`"
    )

    st.download_button(
        label="⬇️ Download Original-Language HTML",
        data=st.session_state["html_output"].encode("utf-8"),
        file_name=st.session_state["out_name"],
        mime="text/html",
    )

    tab_preview, tab_source = st.tabs(["Rendered Preview", "HTML Source"])
    with tab_preview:
        components.html(st.session_state["html_output"], height=700, scrolling=True)
    with tab_source:
        st.code(st.session_state["html_output"], language="html")


def main() -> None:
    st.title("Pravin's Translator: Download and Open in the file in Chrome")
    st.caption(
        "Right click and translate the document using Google Translate to view it in your preferred language."
        "No OCR supported yet, so scanned PDFs will not work. For scanned PDFs, please use an OCR tool first."
    )

    input_mode, lang_choice, uploaded_file, doc_url = _render_inputs()

    if st.button("Translate", type="primary"):
        tmp_path: Path | None = None
        try:
            if input_mode == "Upload file":
                if not uploaded_file:
                    st.warning("Please upload a file first.")
                    return
                tmp_path, ext, title = _save_upload_to_temp(uploaded_file)
            else:
                if not doc_url.strip():
                    st.warning("Please enter a valid URL.")
                    return
                with st.spinner("Downloading document..."):
                    tmp_path, ext, title = _download_url_to_temp(doc_url.strip())

            progress_bar = st.progress(0, text="Starting conversion...") if ext == ".pdf" else None

            def update_progress(current: int, total: int) -> None:
                if progress_bar and total > 0:
                    progress_bar.progress(current / total, text=f"Converted page {current} / {total}")

            with st.spinner("Reconstructing HTML..."):
                html_output, detected_lang, direction = convert_document(
                    tmp_path,
                    ext,
                    title,
                    lang=lang_choice,
                    on_progress=update_progress,
                )

            if progress_bar:
                progress_bar.empty()

            st.session_state["html_output"] = html_output
            st.session_state["detected_lang"] = detected_lang
            st.session_state["direction"] = direction
            st.session_state["out_name"] = f"{Path(title).stem}.html"
        except Exception as exc:
            st.error(f"Conversion failed: {exc}")
        finally:
            if tmp_path and tmp_path.exists():
                tmp_path.unlink(missing_ok=True)

    _render_result()


if __name__ == "__main__":
    main()
