"""Load text documents and split them into chunks with source metadata."""
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter

DOCS = Path(__file__).parent / "documents"


def load_chunks():
    splitter = RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=60)
    chunks = []
    for file in sorted(DOCS.glob("*.txt")):
        for i, text in enumerate(splitter.split_text(file.read_text(encoding="utf-8"))):
            chunks.append({"id": f"{file.stem}-{i}", "text": text, "source": file.name})
    if not chunks:
        raise RuntimeError(f"No .txt documents found in {DOCS}")
    return chunks
