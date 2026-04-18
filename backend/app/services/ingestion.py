from app.services.config import index, embeedings

def upsert_chunks(chunks, repo_name):
    batch = []

    for i, chunk in enumerate(chunks):
        emb = embeedings(chunk["text"])

        batch.append((
            f"{repo_name}_{i}",
            emb,
            {
                "file": chunk["file_path"],
                "repo": repo_name,
                "text": chunk["text"]   
            }
        ))

        
        if len(batch) == 100:
            index.upsert(batch)
            batch = []

    # remaining
    if batch:
        index.upsert(batch)