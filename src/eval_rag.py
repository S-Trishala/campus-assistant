import json
import os
from src.retriever import retrieve_top_k

with open(os.path.join("data", "ground_truth.json"), "r", encoding="utf-8") as f:
    GROUND_TRUTH = json.load(f)
def eval_retrieval(k: int = 3):
    hits = 0
    misses = []
    for item in GROUND_TRUTH:
       results = retrieve_top_k(item["question"], k=k)
       retrieved_sources = [r["source"] for r in results]
       if item["source_doc"] in retrieved_sources:
          hits+=1
       else:
          misses.append((item["id"], item["category"], item["source_doc"], retrieved_sources))
    print( f"Retrieval Hit Rate @{k}: {hits}/{len(GROUND_TRUTH)} ({hits / len(GROUND_TRUTH) * 100:.1f}%)")
    for miss in misses:
        print(misses)
if __name__ == "__main__":
    eval_retrieval(k=1)