"""Generate an answer grounded in the retrieved chunks."""
NO_ANSWER = "The knowledge base does not provide sufficient information."

PROMPT = """You are an industrial maintenance assistant.
Answer using ONLY the context below. Cite the source file names.
If the context does not contain the answer, reply exactly: {refusal}

Context:
{context}

Question: {question}"""


def answer(question, chunks, llm=None):
    if not chunks:
        return NO_ANSWER
    if llm is not None:
        context = "\n\n".join(f"[{c['source']}]\n{c['text']}" for c in chunks)
        try:
            return llm.invoke(PROMPT.format(
                refusal=NO_ANSWER, context=context, question=question)).content
        except Exception as error:
            print(f"[warning] LLM failed ({type(error).__name__}); showing best match.")
    best = chunks[0]
    return f"(No LLM - closest passage from {best['source']})\n{best['text']}"
