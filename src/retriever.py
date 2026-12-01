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
    
    
if __name__ == "__main__":
    results = retrieve_top_k("What is the curfew timing for Block A hostel?", k=3)
    for rank, item in enumerate(results, start=1):
        print(f"#{rank} | score={item['score']:.4f} | source={item['source']}")
        print(item["text"][:120].replace("\n", " ") + "...\n")
