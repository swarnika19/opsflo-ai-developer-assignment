import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from common.llm import get_llm
from llm_handler import answer
from vector_store import build_store, retrieve

LOG = Path(__file__).parent / "logs" / "retrieval_logs.jsonl"
DEMO = [
    "How do I inspect a conveyor belt?",
    "Why is my conveyor belt vibrating?",
    "How often should bearings be lubricated?",
    "What should I do before repairs?",
    "What causes a motor to overheat?",
    "How is a temperature sensor calibrated?",
    "What should I do if I see sparks?",
    "What is checked daily?",
    "Who invented the telephone?",
]


def ask(store, question, llm):
    chunks = retrieve(store, question)
    reply = answer(question, chunks, llm)
    print(f"\nQUESTION: {question}\nRETRIEVED CHUNKS:")
    for c in chunks:
        print(f"  - {c['source']} (distance {c['distance']})\n    {c['text']}")
    if not chunks:
        print("  none above the relevance threshold")
    print(f"ANSWER: {reply}")
    LOG.parent.mkdir(exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"time": datetime.now().isoformat(timespec="seconds"),
                            "question": question, "chunks": chunks,
                            "answer": reply}) + "\n")


def main():
    llm = get_llm()
    print("Mode:", "Groq LLM" if llm else "retrieval only (no API key)")
    print("Building vector database (first run downloads the embedding model)...")
    store = build_store()
    if "--demo" in sys.argv:
        for q in DEMO:
            ask(store, q, llm)
        print(f"\nLog saved to {LOG}")
        return
    print("Ask a question, or type 'exit'.")
    while True:
        q = input("\nQuestion> ").strip()
        if q.lower() == "exit":
            break
        if q:
            ask(store, q, llm)


if __name__ == "__main__":
    main()
