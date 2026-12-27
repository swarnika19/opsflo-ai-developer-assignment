"""Shared access to Groq's free tier. Returns None when no key is configured."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def get_llm():
    try:
        from dotenv import load_dotenv
        load_dotenv(ROOT / ".env")
    except ImportError:
        pass
    key = os.getenv("GROQ_API_KEY", "").strip()
    if not key:
        return None
    from langchain_groq import ChatGroq
    model = os.getenv("GROQ_MODEL", "").strip() or "openai/gpt-oss-20b"
    return ChatGroq(api_key=key, model=model, temperature=0, timeout=30, max_retries=2)
