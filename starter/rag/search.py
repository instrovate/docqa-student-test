"""Milestone 3: find the right passage. First by keywords, then by meaning."""
import json, os
import numpy as np

HERE = os.path.dirname(__file__)


class KeywordIndex:
    """TF-IDF keyword search. Fast, free, and good when the question uses the same words as the document."""
    def __init__(self, chunks):
        # TODO M3: fit a TfidfVectorizer on the chunk texts
        raise NotImplementedError("Your turn: see the TODO above")

    def search(self, question: str, k: int = 4, include_superseded: bool = False):
        # TODO M3: score every chunk against the question, return the best k; skip superseded chunks unless asked
        raise NotImplementedError("Your turn: see the TODO above")


class MeaningIndex:
    """Embedding search. Finds passages with the same meaning even when the words differ ('sacked' vs 'terminated')."""
    def __init__(self, chunks, model="BAAI/bge-small-en-v1.5"):
        # TODO M3: embed every chunk with fastembed's TextEmbedding and keep the vectors as a numpy array
        raise NotImplementedError("Your turn: see the TODO above")

    def search(self, question: str, k: int = 4, include_superseded: bool = False):
        # TODO M3: embed the question, take cosine similarity against every chunk, return the best k
        raise NotImplementedError("Your turn: see the TODO above")


def hit_rate(index, k: int = 4) -> float:
    """Share of the practice questions where the right document and page is in the top k results."""
    qs = json.load(open(os.path.join(HERE, "..", "..", "practice_questions.json")))["questions"]
    hits = 0
    for q in qs:
        got = index.search(q["question"], k=k)
        ok = any(g["doc"] == q["source"] and g["page"] == q["page"] for g in got)
        hits += ok
        if not ok: print("  missed:", q["id"], q["question"])
    return hits / len(qs)
