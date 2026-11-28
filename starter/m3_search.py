"""Milestone 3. Run: python starter/m3_search.py
Compares keyword search with meaning search on the 12 practice questions."""
from rag.extract import load_all
from rag.clean import chunk_pages
from rag.search import KeywordIndex, MeaningIndex, hit_rate

chunks = chunk_pages(load_all())
kw = KeywordIndex(chunks)
print("Keyword search hit rate:", round(hit_rate(kw), 2))
try:
    me = MeaningIndex(chunks)
    print("Meaning search hit rate:", round(hit_rate(me), 2))
except Exception as e:
    print("Meaning search could not start (the first run downloads a small model; check your connection and run again):", e)
q = input("\nTry your own question: ")
for r in kw.search(q):
    print(f'  {r["doc"]} p.{r["page"]}  score {r["score"]:.2f}\n    {r["text"][:160]}')
