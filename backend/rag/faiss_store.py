import faiss
import numpy as np
import pickle
import os

_BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Index_Path = os.path.join(_BASE_DIR, "faiss_index.bin")
Chunks_Path = os.path.join(_BASE_DIR, "chunks.pkl")

def build_and_save_index(embeddings: np.ndarray,chunks: list[str]):
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    faiss.normalize_L2(embeddings)
    index.add(embeddings)
    faiss.write_index(index,Index_Path)
    with open(Chunks_Path,"wb") as f:
        pickle.dump(chunks,f)
    print(f"Index saved: {index.ntotal} vectors")

def load_index():
    index = faiss.read_index(Index_Path)
    with open(Chunks_Path,"rb") as f:
        chunks = pickle.load(f)
    return index, chunks

def search(query_embedding: np.ndarray,index, chunks: list[str], top_k=5):
    query_embedding = query_embedding.reshape(1,-1).astype('float32')
    faiss.normalize_L2(query_embedding)
    distances, indices = index.search(query_embedding, top_k)
    return [chunks[i] for i in indices[0] if i < len(chunks)]


