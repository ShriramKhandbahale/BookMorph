from rag.retriever import get_retriever
from llm.llm import llm
import re

def format_history(history, max_turns=5):
    return "\n".join(history[-max_turns:])


def clean_rewrite_output(text: str, fallback: str) -> str:
    text = text.strip()

    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)

    lines = text.split("\n")
    lines = [l.strip() for l in lines if l.strip()]

    valid_lines = [
        l for l in lines
        if len(l.split()) > 3 and not l.lower().startswith(("sure", "here", "rewritten"))
    ]

    if valid_lines:
        text = valid_lines[0]
    else:
        text = fallback

    text = text.replace('"', '').replace("'", "")

    return text.strip()


def rewrite_query(query: str, history_text: str, agent_name: str):
    prompt = f"""
Rewrite the user's question into a clean, standalone search query.

Conversation:
{history_text}

User question:
{query}

IMPORTANT:
- Assume the user is asking about {agent_name}
- Replace "you", "your", "he", etc. with {agent_name}

Rules:
- Output ONLY the rewritten query
- No explanations
- No formatting

Rewritten query:
"""
    response = llm.invoke(prompt)
    text = getattr(response, "content", str(response)).strip()

    return clean_rewrite_output(text, query)

def rag_node(state):
    agent_config = state["agent_config"]
    query = state["user_input"]
    history = state.get("history", [])

    history_text = format_history(history)

    retrieval_query = rewrite_query(query, history_text, agent_config["display_name"])

    docs = []
    for src in agent_config["knowledge_sources"]:
        retriever = get_retriever(src)
        try:
            docs.extend(retriever.invoke(retrieval_query))
        except Exception as e:
            print(f"Retriever error for {src}:", e)

    seen = set()
    unique_docs = []
    for d in docs:
        if d.page_content not in seen:
            unique_docs.append(d)
            seen.add(d.page_content)

    ranked_docs = sorted(
        unique_docs,
        key=lambda d: len(d.page_content),
        reverse=True
    )

    top_docs = ranked_docs[:3]

    context = "\n\n".join([
        f"[Source: {d.metadata.get('source', 'unknown')}]\n{d.page_content}"
        for d in top_docs
    ])

    if not context.strip():
        context = "No relevant context found."

    return {
        **state,
        "context": context,
        "retrieval_query": retrieval_query
    }