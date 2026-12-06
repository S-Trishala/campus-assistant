import json
import os
import time
from src.rag import ans_q, client
from src.retriever import retrieve_top_k, retrieve_hybrid
from src.retriever import retrieve_reranked


def grade_answer(question, expected, predicted):

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        system_instruction=(
            "You are a strict grader. Compare Predicted vs Expected "
            "for the Question. Reply ONLY with PASS if the Predicted "
            "answer gives the same core fact, otherwise reply FAIL."
        ),
        input=f"Question: {question}\nExpected: {expected}\nPredicted: {predicted}",
    )

    result = interaction.output_text.strip().upper()

    if "PASS" in result:
        return True
    else:
        return False


def eval_answers(k=3, limit=12):

    correct = 0

    for item in GROUND_TRUTH[:limit]:

        predicted = ans_q(item["question"], k=k)

        passed = grade_answer(
            item["question"],
            item["expected_answer"],
            predicted
        )

        if passed:
            correct += 1

        else:
            print("FAIL")
            print("ID:", item["id"])
            print("Expected:", item["expected_answer"])
            print("Predicted:", predicted)
            print()

        time.sleep(1.5)

    accuracy = (correct / limit) * 100

    print(f"Answer Accuracy @{k}: {correct}/{limit} ({accuracy:.1f}%)")
with open(os.path.join("data", "ground_truth.json"), "r", encoding="utf-8") as f:
    GROUND_TRUTH = json.load(f)
def eval_retrieval(k: int = 3, fn=retrieve_top_k):
    hits = 0
    misses = []
    for item in GROUND_TRUTH:
       results = fn(item["question"], k=k)
       retrieved_sources = [r["source"] for r in results]
       if item["source_doc"] in retrieved_sources:
          hits+=1
       else:
          misses.append((item["id"], item["category"], item["source_doc"], retrieved_sources))
    print( f"Retrieval Hit Rate @{k}: {hits}/{len(GROUND_TRUTH)} ({hits / len(GROUND_TRUTH) * 100:.1f}%)")
    for miss in misses:
        print(miss)

if __name__ == "__main__":
    print("--- Vector Only ---")
    eval_retrieval(k=1, fn=retrieve_top_k)
    print("--- Hybrid Search ---")
    eval_retrieval(k=1, fn=retrieve_hybrid)
    print("--- Hybrid + Rerank ---")
    eval_retrieval(k=1, fn=retrieve_reranked)
    eval_answers(k=3, limit=12)