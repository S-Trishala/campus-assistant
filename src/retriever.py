import math
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
from src.vector_store import get_or_create_vector_store
def cos_similarity(vec_a,vec_b):
    dp=0.0
    sumsqa=0.0
    sumsqb=0.0
    for i in range(len(vec_a)):
        dp+=(vec_a[i] * vec_b[i])
        sumsqa+=(vec_a[i] * vec_a[i])
        sumsqb+=(vec_b[i] * vec_b[i])
    mag_a=math.sqrt(sumsqa)
    mag_b=math.sqrt(sumsqb)
    if mag_a==0 or mag_b==0:
        return 0.0
    return dp/(mag_a*mag_b)
def retrieve_top_k(query: str, k: int = 3) -> list[dict]:
    col = get_or_create_vector_store()
    data = col.get(include=["embeddings", "documents", "metadatas"])
    ef = DefaultEmbeddingFunction()
    query_vec = ef([query])[0]
    scored=[]
    for i in range(len(data["documents"])):
        score = cos_similarity(query_vec, data["embeddings"][i])
        scored.append({"score": score, "source": data["metadatas"][i]["source"], "text": data["documents"][i]})
    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:k]
def keyword_score(query, text):
    stopwords = {"what", "is", "the", "a", "an", "in", "for", "of", "to", "and", "or", "are", "can", "how", "any", "with", "on"}

    clean = query.lower().replace("?", " ").replace(",", " ").replace(".", " ")
    words = [w for w in clean.split() if w not in stopwords]

    if len(words) == 0:
        return 0.0

    text_lower = text.lower()
    matches = sum(1 for w in words if w in text_lower)

    return matches / len(words)


def retrieve_hybrid(query, k=3, alpha=0.6):
    col = get_or_create_vector_store()
    data = col.get(include=["embeddings", "documents", "metadatas"])

    ef = DefaultEmbeddingFunction()
    query_vec = ef([query])[0]

    scored = []

    for i in range(len(data["documents"])):
        vec_score = cos_similarity(query_vec, data["embeddings"][i])
        kw_score = keyword_score(query, data["documents"][i])

        final_score = alpha * vec_score + (1 - alpha) * kw_score

        scored.append({
            "score": final_score,
            "source": data["metadatas"][i]["source"],
            "text": data["documents"][i]
        })

    scored.sort(key=lambda x: x["score"], reverse=True)

    return scored[:k]
    
if __name__ == "__main__":
    q = "What is the replacement fine for blowing an STM32 or FPGA board?"
    print("Vector only @1:", retrieve_top_k(q, k=1)[0]["source"])
    print("Hybrid @1:     ", retrieve_hybrid(q, k=1)[0]["source"])