import numpy as np
from rag.embedded import get_embeddings
from rag.faiss_store import load_index, search

def retrieve(query: str,top_k: int=2) -> list[str]:
    index,chunks = load_index()
    query_vec = np.array(get_embeddings(query)).astype('float32')
    results = search(query_vec,index,chunks,top_k=top_k)
    return "\n\n".join(results)