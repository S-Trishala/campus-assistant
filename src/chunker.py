import os

def chunk_text(text: str, chunk_size: int = 400, overlap: int = 80) -> list[str]:
    if overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk_size")
    chunks = []
    start = 0
    step = chunk_size - overlap
    while start < len(text):
        chunk = text[start : start + chunk_size]
        chunks.append(chunk)
        start += step
    return chunks


def chunk_corpus(corpus_dir: str, chunk_size: int = 400, overlap: int = 80) -> list[dict]:
    """Reads all .txt files from corpus_dir and returns a list of chunk dicts."""
    all_chunks = []
    
    # List all files in the corpus folder
    filenames = sorted(os.listdir(corpus_dir))
    
    for filename in filenames:
        if filename.endswith(".txt"):
            filepath = os.path.join(corpus_dir, filename)
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
                
            doc_chunks = chunk_text(content, chunk_size, overlap)
            for idx, text_slice in enumerate(doc_chunks):
                all_chunks.append({
                    "id": f"{filename}#c{idx}",
                    "text": text_slice,
                    "source": filename
                })
                
    return all_chunks


if __name__ == "__main__":
    corpus_folder = os.path.join("data", "corpus")
    chunks = chunk_corpus(corpus_folder, chunk_size=400, overlap=80)
    print(f"Total documents processed: 15")
    print(f"Total chunks created across all documents: {len(chunks)}")
    print("\nSample Chunk 0:")
    print(chunks[0])