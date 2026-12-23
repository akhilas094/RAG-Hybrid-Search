
import hashlib
import numpy as np

from backend.app.services.embedding_service import (
    generate_embeddings
)

def generate_content_hash(content):

    return hashlib.sha256(
        content.encode("utf-8")
    ).hexdigest()


def remove_exact_duplicates(chunks):

    seen_hashes = {}

    unique_chunks = []

    duplicate_count = 0

    for chunk in chunks:

        content = chunk["content"]

        content_hash = generate_content_hash(content)

        source = {
            "original_chunk_index": chunk["chunk_index"],
            "page_number": chunk.get("page_number")
        }

        if content_hash in seen_hashes:

            existing_chunk = seen_hashes[content_hash]

            existing_chunk["sources"].append(source)

            duplicate_count += 1

            continue

        new_chunk = {
            **chunk,
            "chunk_index": len(unique_chunks),
            "content_hash": content_hash,
            "sources": [source]
        }

        seen_hashes[content_hash] = new_chunk

        unique_chunks.append(new_chunk)

    return {
        "original_count": len(chunks),
        "unique_count": len(unique_chunks),
        "duplicates_removed": duplicate_count,
        "chunks": unique_chunks
    }

def remove_near_duplicates(
    chunks,
    similarity_threshold=0.95
):

    if not 0 <= similarity_threshold <= 1:
        raise ValueError(
            "Similarity threshold must be between 0 and 1"
        )

    exact_result = remove_exact_duplicates(chunks)

    candidates = exact_result["chunks"]

    if not candidates:
        return {
            "original_count": len(chunks),
            "unique_count": 0,
            "exact_duplicates_removed": 0,
            "near_duplicates_removed": 0,
            "duplicates_removed": 0,
            "chunks": []
        }

    texts = [
        chunk["content"]
        for chunk in candidates
    ]

    embeddings = generate_embeddings(texts)

    unique_chunks = []

    unique_embeddings = []

    near_duplicate_count = 0

    for i, chunk in enumerate(candidates):

        duplicate_index = None

        if unique_embeddings:

            similarities = np.dot(
                np.array(unique_embeddings),
                embeddings[i]
            )

            best_index = int(np.argmax(similarities))

            if similarities[best_index] >= similarity_threshold:

                duplicate_index = best_index

        if duplicate_index is not None:

            existing_chunk = unique_chunks[duplicate_index]

            existing_chunk.setdefault(
                "near_duplicate_sources", []
            ).append({
                "content": chunk["content"],
                "content_hash": chunk["content_hash"],
                "sources": chunk["sources"]
            })

            near_duplicate_count += 1

            continue

        new_chunk = {
            **chunk,
            "chunk_index": len(unique_chunks),
            "near_duplicate_sources": []
        }

        unique_chunks.append(new_chunk)

        unique_embeddings.append(embeddings[i])

    return {
        "original_count": len(chunks),
        "unique_count": len(unique_chunks),
        "exact_duplicates_removed":
            exact_result["duplicates_removed"],
        "near_duplicates_removed":
            near_duplicate_count,
        "duplicates_removed":
            len(chunks) - len(unique_chunks),
        "chunks": unique_chunks
    }
