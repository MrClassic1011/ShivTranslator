from pathlib import Path

import requests

from converter.config import CHUNK_SIZE, HEADERS, TIMEOUT


def download_file(url: str, dest: Path) -> Path:
    with requests.get(url, headers=HEADERS, timeout=TIMEOUT, stream=True) as response:
        response.raise_for_status()
        with open(dest, "wb") as file:
            for chunk in response.iter_content(chunk_size=CHUNK_SIZE):
                if chunk:
                    file.write(chunk)
    return dest
