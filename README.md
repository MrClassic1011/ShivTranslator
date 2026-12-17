# Document → Original-language HTML

Too overcome the Google Translate limitionations (for 10MB+ and 300 pages document) A modular Streamlit web application that converts **PDF**, **DOCX**, **PPTX**, and **TXT** documents—either uploaded locally or fetched from a URL—into clean, semantic, **original-language HTML** while preserving tables, paragraph flow, headings, CJK spacing, and right-to-left (RTL) text direction.

---

## Features

- **Multiple input formats:** Upload `.pdf`, `.docx`, `.pptx`, or `.txt` files directly, or paste a remote document URL.
- **CORS-free URL fetching:** Downloads remote files server-side via `requests` with configurable `User-Agent` and `Referer` headers.
- **Table extraction:** Preserves table structures across PDF (`pdfplumber`), DOCX (`python-docx`), and PPTX (`python-pptx`) as responsive HTML tables.
- **Smart paragraph reconstruction:**
  - Joins wrapped lines intelligently across Latin and CJK scripts (no unwanted spaces between CJK characters).
  - Re-joins hyphenated line breaks (`exam-` + `ple` → `example`).
  - Detects headings, numbered sections, Roman numerals, Chinese chapter markers (`第…章/节/条/篇/部分`), and bulleted lists.
  - Recognizes sentence-ending punctuation across Latin, CJK, Arabic, Devanagari, Armenian, Urdu, and Ethiopic scripts.
- **Automatic language detection & RTL support:** Uses `langdetect` to set the HTML `<html lang="..." dir="...">` attributes automatically (supports manual language override as well).
- **Clean, responsive output:** Includes dark-mode CSS (`prefers-color-scheme: dark`), print-friendly rules, and multi-script font fallbacks (`Noto Sans` family).
- **In-app preview & export:** Inspect the rendered HTML or raw source code side-by-side and download the result as a standalone `.html` file.

---

## Project Structure

```text
doc_to_html/
├── app.py                  # Streamlit UI entry point
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── converter/
    ├── __init__.py         # Public exports (convert_document, download_file)
    ├── config.py           # Headers, timeouts, regexes, CJK/RTL configs, CSS
    ├── downloader.py       # Remote file downloader (streaming)
    ├── html_builder.py     # HTML table, paragraph, section, and document wrappers
    ├── language.py         # Language detection and LTR/RTL direction helper
    ├── pipeline.py         # Extension-based dispatcher
    ├── text_utils.py       # Character checks, heading/sentence detection, line joining
    └── extractors/
        ├── __init__.py     # Extractor exports
        ├── pdf.py          # pdfplumber page & table extraction with progress callback
        ├── docx.py         # python-docx body paragraph & table extraction
        ├── pptx.py         # python-pptx slide text & table extraction
        └── txt.py          # Plain-text UTF-8 extraction
```

---

## Local Setup & Installation

### 1. Prerequisites

- Python **3.10+** (recommended)
- `pip`

### 2. Install Dependencies

From inside the `doc_to_html` directory:

```bash
pip install -r requirements.txt
```

### 3. Run the App

```bash
streamlit run app.py
```

Streamlit will open the app automatically in your browser (by default at `http://localhost:8501`).

---

## Usage

1. **Choose Source Type:**
   - **Upload file:** Drag and drop or browse for a `.pdf`, `.docx`, `.pptx`, or `.txt` file.
   - **From URL:** Paste a direct link to a document (e.g., `https://example.com/report.pdf`).
2. **Select Language:**
   - Leave it on `auto` to detect the document's original language automatically.
   - Or pick a specific language code (`en`, `zh-cn`, `zh-tw`, `ja`, `ko`, `ar`, `fa`, `he`, `hi`, `fr`, `de`, `es`, `ru`, `pt`).
3. **Click `Convert to HTML`:**
   - PDF conversions display a live page-by-page progress bar.
4. **Preview & Download:**
   - Switch between **Rendered Preview** and **HTML Source**.
   - Click **Download Original-Language HTML** to save the standalone `.html` file.

---

## Deploying to Streamlit Community Cloud (Free)

1. Push the contents of `doc_to_html/` (`app.py`, `requirements.txt`, `README.md`, and the `converter/` folder) to a **public** GitHub repository.
2. Go to [share.streamlit.io](https://share.streamlit.io/) and sign in with GitHub.
3. Click **New app**.
4. Select your repository, branch (`main`), and set **Main file path** to `app.py`.
5. Click **Deploy**.

---

## Configuration

All tunable settings live in `converter/config.py`:

| Constant               | Description                                    | Default                                           |
| :--------------------- | :--------------------------------------------- | :------------------------------------------------ |
| `HEADERS`              | HTTP headers used when downloading remote URLs | `Mozilla/5.0` User-Agent, `cninfo.com.cn` Referer |
| `TIMEOUT`              | Request timeout in seconds                     | `60`                                              |
| `CHUNK_SIZE`           | Streaming download chunk size in bytes         | `1048576` (1 MB)                                  |
| `LANG_SAMPLE_LIMIT`    | Max characters sampled for language detection  | `15000`                                           |
| `SUPPORTED_EXTENSIONS` | Allowed document formats                       | `{".pdf", ".docx", ".pptx", ".txt"}`              |
| `RTL_LANGUAGES`        | Language codes that trigger `dir="rtl"`        | `ar, fa, he, ur, ps, sd, ug, yi`                  |
| `CSS`                  | Embedded stylesheet for the generated HTML     | Responsive light/dark/print theme                 |

---

## Dependencies

- [`streamlit`](https://streamlit.io/) — Web UI framework
- [`pdfplumber`](https://github.com/jsvine/pdfplumber) — PDF text and table extraction
- [`requests`](https://requests.readthedocs.io/) — HTTP downloads for remote URLs
- [`langdetect`](https://github.com/Mimino666/langdetect) — Automatic language detection
- [`python-docx`](https://python-docx.readthedocs.io/) — Word `.docx` extraction
- [`python-pptx`](https://python-pptx.readthedocs.io/) — PowerPoint `.pptx` extraction
