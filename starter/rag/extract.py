"""Milestone 1: read the PDFs and find out what breaks.  Run: python starter/m1_extract.py"""
import os
from pypdf import PdfReader

DOCS = os.path.join(os.path.dirname(__file__), "..", "..", "docs")


def extract_pages(path: str) -> list[dict]:
    """Return one dict per page: {"doc": file name, "page": 1-based page number, "text": the text on that page}."""
    reader = PdfReader(path)
    name = os.path.basename(path)
    return [{"doc": name, "page": i + 1, "text": (pg.extract_text() or "")} for i, pg in enumerate(reader.pages)]


def load_all() -> list[dict]:
    out = []
    for fn in sorted(os.listdir(DOCS)):
        if fn.lower().endswith(".pdf"):
            out += extract_pages(os.path.join(DOCS, fn))
    return out


def find_problems(pages: list[dict]) -> dict:
    """Report what will hurt search later. Return {"empty_pages": [...], "repeated_lines": [...]}."""
    # TODO M1: pages with no text are scans; lines that repeat on many pages are headers/footers
    raise NotImplementedError("Your turn: see the TODO above")
