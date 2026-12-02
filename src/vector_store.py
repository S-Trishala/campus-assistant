import os
import chromadb
from src.chunker import chunk_corpus

DB_DIR = os.path.join("data", "chroma_db")
COLLECTION_NAME = "sit_rules"

def get_or_create_vector_store():
    """Initializes a persistent ChromaDB client and gets/creates the collection."""
    client = chromadb.PersistentClient(path=DB_DIR)
    collection = client.get_or_create_collection(name=COLLECTION_NAME)
    return collection
def extract_metadata(source: str) -> dict:
    if "2022" in source:
        return {"source": source, "year": 2022, "is_latest": False}
    elif "2023" in source:
        return {"source": source, "year": 2023, "is_latest": True}
    else:
        return {"source": source, "year": 2024, "is_latest": True}
def ingest_corpus(corpus_dir: str, chunk_size: int = 400, overlap: int = 80):
    """Chunks all documents in corpus_dir and rebuilds the vector store."""
    client = chromadb.PersistentClient(path=DB_DIR)
    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass
    collection = get_or_create_vector_store()
    chunks = chunk_corpus(corpus_dir, chunk_size=chunk_size, overlap=overlap)
    ids = [c["id"] for c in chunks]
    documents = [c["text"] for c in chunks]
    metadatas = [extract_metadata(c["source"]) for c in chunks]
    collection.add(ids=ids, documents=documents, metadatas=metadatas)
    print(f"Success! {collection.count()} chunks are now indexed in '{COLLECTION_NAME}'.")
if __name__ == "__main__":
    corpus_folder = os.path.join("data", "corpus")
    ingest_corpus(corpus_folder, chunk_size=800, overlap=150)
    
    # Quick sanity check query
    col = get_or_create_vector_store()
    test_query = "What is the curfew timing for Block A hostel?"
    results = col.query(query_texts=[test_query], n_results=2)
    
    print("\n--- Test Search Results ---")
    print(f"Query: {test_query}")
    print("Top retrieved document source:", results["metadatas"][0][0]["source"])
    print("Retrieved text snippet:")
    print(results["documents"][0][0][:200] + "...")