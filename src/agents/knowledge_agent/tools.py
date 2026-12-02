from langchain_core.tools import tool

from src.retrieval.retriever import search


@tool
def search_policy(query: str) -> str:
    """Search the lease contract, fee schedule and building rules.

    Args:
        query: A self-contained question, e.g. "late payment fee".
    """
    chunks = search(query)
    if not chunks:
        return "NO_RESULTS: no matching clause found."
    return "\n\n".join(f"[{c.file} | {c.section}]\n{c.text}" for c in chunks)


TOOLS = [search_policy]
