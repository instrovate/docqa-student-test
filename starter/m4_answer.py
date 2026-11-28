"""Milestone 4. Run: python starter/m4_answer.py  (needs your free LLM key in .env)"""
import os, sys
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "api"))
from llm import chat
from rag.extract import load_all
from rag.clean import chunk_pages
from rag.search import KeywordIndex
from rag.answer import answer

index = KeywordIndex(chunk_pages(load_all()))
while True:
    q = input("\nAsk a question (blank to stop): ").strip()
    if not q: break
    r = answer(q, index, chat)
    print(r["answer"])
    print("Passages used:", [(s["doc"], s["page"]) for s in r["sources"]])
