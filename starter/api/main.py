"""Milestone 6: FastAPI. Run from the starter folder: uvicorn api.main:app --port 8000"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(__file__), "..", "..", ".env"))
from fastapi import FastAPI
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
    # TODO M6: reject empty or very long questions, and return a friendly error if the AI call fails
    raise NotImplementedError("Your turn: see the TODO above")
