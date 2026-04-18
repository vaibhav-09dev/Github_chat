from fastapi import APIRouter
from pydantic import BaseModel


from app.services.retriver import retriver
from app.services.reranker import rerank
from app.services.context import build_context
from app.services.genrator import generate_answer

router = APIRouter()

# 
class ChatRequest(BaseModel):
    query: str


chat_history = []

@router.post("/chat")
def chat(req: ChatRequest):
    query = req.query

    # 1️ Retrieve
    results = retriver(query)

    # 2️ Rerank
    reranked = rerank(query, results["matches"])

    # 3️ Build context
    context = build_context({"matches": reranked})

    # 4️ Generate answer
    answer = generate_answer(query, context, chat_history)

    # 5️ Save history
    chat_history.append({
        "question": query,
        "answer": answer
    })
    

    return {
        "answer": answer,
        "sources": [m["metadata"]["file"] for m in reranked]
    }
