"""Milestone 2. Run: python starter/m2_chunk.py"""
from rag.extract import load_all
from rag.clean import chunk_pages

chunks = chunk_pages(load_all())
print(len(chunks), "chunks")
for c in chunks[:4]:
    print(f'--- {c["doc"]} p.{c["page"]} [{c["status"]}] ({len(c["text"])} chars)')
    print(c["text"], "\n")
