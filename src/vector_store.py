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

def ingest_corpus(corpus_dir: str):
    """Chunks all documents in corpus_dir and populates the vector store."""
    collection = get_or_create_vector_store()
    
    # 1. Get all chunks with metadata
    chunks = chunk_corpus(corpus_dir, chunk_size=400, overlap=80)
    print(f"Preparing to embed and store {len(chunks)} chunks into ChromaDB...")
    
    # 2. Unpack into parallel lists required by ChromaDB
    ids = [c["id"] for c in chunks]
    documents = [c["text"] for c in chunks]
    metadatas = [{"source": c["source"]} for c in chunks]
    
    # 3. Add to collection
    collection.add(
        ids=ids,
        documents=documents,
        metadatas=metadatas
    )
    print(f"Success! {collection.count()} chunks are now indexed in '{COLLECTION_NAME}'.")

if __name__ == "__main__":
    corpus_folder = os.path.join("data", "corpus")
    ingest_corpus(corpus_folder)
    
    # Quick sanity check query
    col = get_or_create_vector_store()
    test_query = "What is the curfew timing for Block A hostel?"
    results = col.query(query_texts=[test_query], n_results=2)
    
    print("\n--- Test Search Results ---")
    print(f"Query: {test_query}")
    print("Top retrieved document source:", results["metadatas"][0][0]["source"])
    print("Retrieved text snippet:")
    print(results["documents"][0][0][:200] + "...")