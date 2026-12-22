import re
DEFAULT_CHUNK_SIZE = 500
DEFAULT_CHUNK_OVERLAP = 100


def fixed_size_chunking(
    pages,
    chunk_size=DEFAULT_CHUNK_SIZE,
    chunk_overlap=DEFAULT_CHUNK_OVERLAP
):

    if chunk_size <= 0:
        raise ValueError(
            "Chunk size must be greater than zero"
        )

    if chunk_overlap < 0:
        raise ValueError(
            "Chunk overlap cannot be negative"
        )

    if chunk_overlap >= chunk_size:
        raise ValueError(
            "Chunk overlap must be smaller than chunk size"
        )

    chunks = []
    chunk_index = 0

    for page in pages:

        text = page["text"]

        if not text.strip():
            continue

        page_number = page.get("page_number")

        start = 0

        while start < len(text):

            end = min(start + chunk_size, len(text))

            content = text[start:end]

            if content.strip():

                chunks.append({
                    "chunk_index": chunk_index,
                    "content": content,
                    "chunking_strategy": "fixed_size",
                    "page_number": page_number
                })

                chunk_index += 1

            if end == len(text):
                break

            start = end - chunk_overlap

    if not chunks:
        raise ValueError(
            "No chunks generated from document"
        )

    return chunks

def structure_aware_chunking(
    pages,
    chunk_size=DEFAULT_CHUNK_SIZE
):

    if chunk_size <= 0:
        raise ValueError(
            "Chunk size must be greater than zero"
        )

    chunks = []

    for page in pages:

        text = page["text"].strip()

        if not text:
            continue

        page_number = page.get("page_number")

        paragraphs = re.split(r"\n\s*\n", text)

        units = []

        for paragraph in paragraphs:

            paragraph = paragraph.strip()

            if not paragraph:
                continue

            if len(paragraph) <= chunk_size:

                units.append(paragraph)

            else:

                sentences = re.split(
                    r"(?<=[.!?])\s+",
                    paragraph
                )

                for sentence in sentences:

                    if len(sentence) <= chunk_size:

                        units.append(sentence)

                    else:

                        for start in range(
                            0, len(sentence), chunk_size
                        ):

                            units.append(
                                sentence[start:start + chunk_size]
                            )

        current_chunk = ""

        for unit in units:

            combined = (
                current_chunk + "\n\n" + unit
                if current_chunk
                else unit
            )

            if len(combined) <= chunk_size:

                current_chunk = combined

            else:

                if current_chunk:

                    chunks.append({
                        "chunk_index": len(chunks),
                        "content": current_chunk,
                        "chunking_strategy": "structure_aware",
                        "page_number": page_number
                    })

                current_chunk = unit

        if current_chunk:

            chunks.append({
                "chunk_index": len(chunks),
                "content": current_chunk,
                "chunking_strategy": "structure_aware",
                "page_number": page_number
            })

    if not chunks:
        raise ValueError(
            "No chunks generated from document"
        )

    return chunks
