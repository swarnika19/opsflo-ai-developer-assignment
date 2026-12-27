# Trade-offs
- SQLite over PostgreSQL: no server needed.
- ChromaDB and local embeddings over hosted services: free and private.
- Groq free tier: no cost, but rate limited and models get retired (set `GROQ_MODEL`).
- Rule fallback: always runs, but misses synonyms and negation ("no sparks").
- 400-character chunks with 60 overlap: keeps a short section together.
- Distance threshold 0.75: a starting value; it can reject valid or accept unrelated questions.
- With a key, complaints and retrieved text are sent to Groq.
