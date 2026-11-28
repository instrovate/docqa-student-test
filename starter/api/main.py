"""Milestone 6: FastAPI. Run from the starter folder: uvicorn api.main:app --port 8000"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(__file__), "..", "..", ".env"))
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from llm import chat
from rag.extract import load_all
from rag.clean import chunk_pages
from rag.search import KeywordIndex, MeaningIndex
from rag.answer import answer

app = FastAPI(title="Gift and Bliss Supplies - Ask the documents")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["*"], allow_headers=["*"])

_chunks = chunk_pages(load_all())
try:   # meaning search if the model is available, otherwise keyword search
    index = MeaningIndex(_chunks) if os.environ.get("SEARCH", "meaning") == "meaning" else KeywordIndex(_chunks)
except Exception:
    index = KeywordIndex(_chunks)


class Ask(BaseModel):
    question: str


@app.get("/health")
def health():
    return {"ok": True, "chunks": len(_chunks), "search": type(index).__name__}


@app.post("/ask")
def ask(body: Ask):
    q = body.question.strip()
    if not q:
        raise HTTPException(status_code=400, detail="Please type a question.")
    if len(q) > 500:
        raise HTTPException(status_code=400, detail="That question is too long. Please keep it under 500 characters.")
    try:
        r = answer(q, index, chat)
    except Exception:
        raise HTTPException(status_code=503, detail="The assistant is not reachable right now. Please try again in a minute.")
    return {"answer": r["answer"], "sources": r["sources"]}
