# Architecture
```mermaid
flowchart LR
  A[Complaint] --> B[LLM or rules] --> C[Pydantic validation] --> D[(SQLite)] --> E[JSON]
```
```mermaid
flowchart LR
  F[Documents] --> G[Chunks] --> H[MiniLM embeddings] --> I[(ChromaDB)]
  Q[Question] --> I --> R[Top 3 within threshold] --> L[Groq LLM] --> S[Answer and log]
```
