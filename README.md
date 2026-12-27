# OpsFlo AI Developer Intern Assignment
**Task 1** Intelligent Maintenance Agent and **Task 4** RAG Assistant.
Stack: Python, SQLite, ChromaDB, LangChain, Groq free tier, Pydantic.

## Run
Needs Python 3.10-3.12 and internet for the first run.
- Windows: double-click `run.bat`
- Mac/Linux: `bash run.sh`

Optional LLM: create a free key at https://console.groq.com/keys, put it in `.env`
as `GROQ_API_KEY=...`, and start again. Without a key, Task 1 uses rules and
Task 4 shows the closest retrieved passage (no generated answer).

## Structure
- `task-1-maintenance-agent/`: input, classification, validation, SQLite
- `task-4-rag-assistant/`: documents, chunking, embeddings, retrieval, answer, logs
- `common/`: LLM setup
- `documentation/`: architecture, assumptions, trade-offs, production improvements

## Samples
Sample inputs are the `DEMO` lists in each `main.py`. Menu options 2 and 4 write
`task-1-maintenance-agent/outputs/sample_output.json` and
`task-4-rag-assistant/logs/retrieval_logs.jsonl`. Commit both before submitting.

Edge cases: vague complaint (Unknown), complaint under 3 characters (rejected),
off-topic question (refused).
