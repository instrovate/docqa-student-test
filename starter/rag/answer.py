"""Milestone 4: grounded answers. The AI may only use the passages we give it, and must say so when the answer is not there."""
import os

HERE = os.path.dirname(__file__)
NOT_FOUND = "I could not find this in the documents."


def rules() -> str:
    with open(os.path.join(HERE, "answer_rules.md"), encoding="utf-8") as f:
        return f.read().strip()


def build_prompt(question: str, passages: list[dict]) -> list[dict]:
    """Messages for the LLM: your rules, the numbered passages, then the question."""
    blocks = [f"[{i}] {p['doc']} p.{p['page']}\n{p['text']}" for i, p in enumerate(passages, 1)]
    user = "Passages:\n\n" + "\n\n".join(blocks) + f"\n\nQuestion: {question}"
    return [{"role": "system", "content": rules()}, {"role": "user", "content": user}]


def cited_sources(text: str, passages: list[dict]) -> list[dict]:
    """The documents and pages the AI says it used (from its 'Sources:' line). If it named none, fall back to the best passage."""
    import re
    found, seen = [], set()
    for doc, page in re.findall(r"([\w\-]+\.pdf)\s*(?:p\.|page)?\s*(\d+)?", text):
        pg = int(page) if page else None
        key = (doc, pg)
        if key in seen: continue
        seen.add(key)
        if any(p["doc"] == doc for p in passages):
            found.append({"doc": doc, "page": pg if pg else next(p["page"] for p in passages if p["doc"] == doc)})
    return found or [{"doc": passages[0]["doc"], "page": passages[0]["page"]}]


def answer(question: str, index, chat, k: int = 4) -> dict:
    """Return {"answer": text, "sources": [{"doc", "page"}], "passages": [...]}."""
    passages = index.search(question, k=k)
    text = chat(build_prompt(question, passages))
    sources = [] if NOT_FOUND in text else cited_sources(text, passages)
    return {"answer": text, "sources": sources, "passages": passages}
