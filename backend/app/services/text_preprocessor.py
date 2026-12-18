
import re
import unicodedata


def normalize_unicode(text):
    return unicodedata.normalize("NFC", text)


def remove_control_characters(text):
    return "".join(
        char for char in text
        if unicodedata.category(char) != "Cc"
        or char in "\n\t"
    )


def normalize_whitespace(text):
    text = re.sub(r"[^\S\n]+", " ", text)

    text = "\n".join(
        line.strip() for line in text.split("\n")
    )

    return text.strip()


def normalize_line_breaks(text):
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    return re.sub(r"\n{3,}", "\n\n", text)


def preprocess_text(text):
    text = normalize_unicode(text)
    text = normalize_line_breaks(text)
    text = remove_control_characters(text)
    text = normalize_whitespace(text)
    text = normalize_line_breaks(text)

    return text.strip()


def preprocess_pages(pages):
    processed_pages = []

    for page in pages:
        cleaned_text = preprocess_text(page["text"])

        if cleaned_text:
            processed_pages.append({
                **page,
                "text": cleaned_text
            })

    if not processed_pages:
        raise ValueError("No readable text after preprocessing")

    return processed_pages
