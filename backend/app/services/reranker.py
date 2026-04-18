from sentence_transformers import CrossEncoder

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def rerank(query, matches):
    pairs = [(query, m["metadata"]["text"]) for m in matches]

    scores = reranker.predict(pairs)

    ranked = sorted(zip(scores, matches), reverse=True)

    return [m for _, m in ranked[:5]]