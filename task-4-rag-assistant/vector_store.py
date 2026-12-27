"""ChromaDB with its free local embedding model (all-MiniLM-L6-v2)."""
from pathlib import Path
import chromadb

from document_loader import load_chunks

DB_DIR = str(Path(__file__).parent / "vector_db")


def build_store():
    client = chromadb.PersistentClient(path=DB_DIR)
    # Rebuild on start so edited or deleted documents never leave stale chunks.
    try:
        client.delete_collection("maintenance")
    except Exception:
        pass  # first run: nothing to delete
    store = client.create_collection("maintenance", metadata={"hnsw:space": "cosine"})
    chunks = load_chunks()
    store.add(ids=[c["id"] for c in chunks],
              documents=[c["text"] for c in chunks],
              metadatas=[{"source": c["source"]} for c in chunks])
    return store


def retrieve(store, question, k=3, max_distance=0.75):
    """Return up to k chunks that are close enough to the question."""
    found = store.query(query_texts=[question], n_results=k)
    rows = zip(found["documents"][0], found["metadatas"][0], found["distances"][0])
    return [{"text": t, "source": m["source"], "distance": round(d, 3)}
            for t, m, d in rows if d <= max_distance]
