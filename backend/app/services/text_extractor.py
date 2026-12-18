
from pathlib import Path

from pypdf import PdfReader
from bs4 import BeautifulSoup
import markdown


def extract_pdf(file_path):
    reader = PdfReader(file_path)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        pages.append({
            "page_number": page_number,
            "text": page.extract_text() or ""
        })

    return pages


def extract_txt(file_path):
    text = Path(file_path).read_text(
        encoding="utf-8-sig"
    )

    return [{
        "page_number": None,
        "text": text
    }]


def extract_markdown(file_path):
    content = Path(file_path).read_text(
        encoding="utf-8-sig"
    )

    html = markdown.markdown(content)
    soup = BeautifulSoup(html, "html.parser")

    return [{
        "page_number": None,
        "text": soup.get_text(separator="\n", strip=True)
    }]


def extract_html(file_path):
    content = Path(file_path).read_text(
        encoding="utf-8-sig"
    )

    soup = BeautifulSoup(content, "html.parser")

    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    return [{
        "page_number": None,
        "text": soup.get_text(separator="\n", strip=True)
    }]


def extract_text(file_path):
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError("Document not found")

    extension = path.suffix.lower()

    if extension == ".pdf":
        pages = extract_pdf(path)

    elif extension == ".txt":
        pages = extract_txt(path)

    elif extension == ".md":
        pages = extract_markdown(path)

    elif extension == ".html":
        pages = extract_html(path)

    else:
        raise ValueError("Unsupported file format")

    if not any(page["text"].strip() for page in pages):
        raise ValueError("No readable text found")

    return pages
