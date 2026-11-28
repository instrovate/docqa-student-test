"""Milestone 3: find the right passage. First by keywords, then by meaning."""
import json, os
import numpy as np

HERE = os.path.dirname(__file__)


def _top(chunks, scores, k, include_superseded):
    out = []
    for i in np.argsort(-scores):
        c = chunks[i]
        if c.get("status") == "superseded" and not include_superseded:
            continue
        out.append({**c, "score": float(scores[i])})
        if len(out) == k: break
    return out


class KeywordIndex:
    """TF-IDF keyword search. Fast, free, and good when the question uses the same words as the document."""
    def __init__(self, chunks):
        from sklearn.feature_extraction.text import TfidfVectorizer
        self.chunks = chunks
        self.vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.m = self.vec.fit_transform([c["text"] for c in chunks])

    def search(self, question: str, k: int = 4, include_superseded: bool = False):
        scores = (self.m @ self.vec.transform([question]).T).toarray().ravel()
        return _top(self.chunks, scores, k, include_superseded)


class MeaningIndex:
    """Embedding search. Finds passages with the same meaning even when the words differ ('sacked' vs 'terminated')."""
    def __init__(self, chunks, model="BAAI/bge-small-en-v1.5"):
        from fastembed import TextEmbedding
        self.chunks = chunks
        self.model = TextEmbedding(model)
        v = np.array(list(self.model.embed([c["text"] for c in chunks])))
        self.v = v / np.linalg.norm(v, axis=1, keepdims=True)

    def search(self, question: str, k: int = 4, include_superseded: bool = False):
        q = np.array(list(self.model.embed([question])))[0]
        q = q / np.linalg.norm(q)
        return _top(self.chunks, self.v @ q, k, include_superseded)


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
