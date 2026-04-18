import re

def chunk_code(file):
    content = file["content"]

    raw_chunks = re.split(r"\n(?=def |function |class )", content)

    chunks = []

    for chunk in raw_chunks:
        chunk = chunk.strip()

        if len(chunk) > 50:
            chunks.append({
                "text": chunk,
                "file_path": file["file_path"]
            })

    return chunks


def chunk_all_files(files):
    all_chunks = []

    for file in files:
        all_chunks.extend(chunk_code(file))

    return all_chunks