from app.services.config import index, embeedings
from functools import lru_cache

@lru_cache(maxsize=100)
 

def get_embeed(text):
   return embeedings(text)

def retriver(query):
    q_emb = get_embeed(query)

    results = index.query(
        vector=q_emb,
        top_k=5,
        include_metadata=True
    )

    final = []

    for match in results["matches"]:
        text = match["metadata"].get("text", "").lower()

        keyword_score = sum(
            word in text for word in query.lower().split()
        )

        score = match["score"] + keyword_score
        final.append((score, match))

    final.sort(reverse=True, key=lambda x: x[0])

    return {"matches": [x[1] for x in final[:10]]}