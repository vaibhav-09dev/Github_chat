from fastapi import APIRouter
from pydantic import BaseModel

# 🔥 services import
from app.services.loader import load_repo
from app.services.chunker import chunk_all_files
from app.services.ingestion import upsert_chunks

router = APIRouter()

# 🔹 request schema
class IngestRequest(BaseModel):
    repo_url: str
    repo_name: str | None = None   # optional

# 🔹 API
@router.post("/ingest")
def ingest_repo(req: IngestRequest):
    try:
        # 🔥 auto repo name (agar user na de)
        repo_name = req.repo_name or req.repo_url.split("/")[-1]

        print(f"🚀 Ingesting repo: {repo_name}")

        # 🔹 1. Load repo
        files = load_repo(req.repo_url)

        if not files:
            return {"error": "No valid files found in repo ❌"}

        print(f"📂 Files loaded: {len(files)}")

        # 🔹 2. Chunk files
        chunks = chunk_all_files(files)

        if not chunks:
            return {"error": "No chunks created ❌"}

        print(f"🧩 Chunks created: {len(chunks)}")

        # 🔹 3. Upsert to Pinecone
        upsert_chunks(chunks, repo_name)

        print("✅ Ingestion complete")

        return {
            "message": "Repo ingested successfully 🚀",
            "repo": repo_name,
            "files": len(files),
            "chunks": len(chunks)
        }

    except Exception as e:
        return {"error": str(e)}