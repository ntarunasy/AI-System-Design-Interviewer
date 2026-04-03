import sys
import os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))

from rag.embedded import get_embeddings
from rag.faiss_store import build_and_save_index

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")

def chunk_documents(data_dir: str, chunk_size: int = 100) -> list[str]:
    chunks = []
    for filename in os.listdir(data_dir):
        if not filename.endswith(".txt"):
            continue
        with open(os.path.join(data_dir, filename), "r") as f:
            text = f.read()
        sections = text.split("## TOPIC:")
        for section in sections:
            if not section.strip():
                continue
            words = section.split()
            for i in range(0, len(words), chunk_size):
                chunk = " ".join(words[i:i + chunk_size])
                if chunk.strip():
                    chunks.append(chunk)
    return chunks

if __name__ == "__main__":
    print("Loading documents...")
    chunks = chunk_documents(DATA_PATH)
    print(f"Created {len(chunks)}  chunks")

    print("Generating embeddings...")
    embeddings = get_embeddings(chunks)

    print("Building FAISS index...")
    build_and_save_index(embeddings,chunks)
    print("Done! Index is ready")