"""Milestone 2: clean the text and cut it into chunks that keep their source."""
import re

SUPERSEDED = {"returns_policy_v2.pdf"}   # replaced by returns_policy_v3.pdf on 1 April 2025


def clean_page(text: str) -> str:
    """Remove headers, footers and page numbers, and tidy the spacing."""
    keep = []
    for line in text.splitlines():
        if line.startswith("Gift and Bliss Supplies | Internal use"):
            continue
        if re.fullmatch(r"DOC-[A-Z0-9.\-]+", line.strip()):
            continue
        if line.startswith("Gift and Bliss Supplies Pvt. Ltd.") or re.fullmatch(r"\s*Page \d+\s*", line):
            continue
        keep.append(line)
    return re.sub(r"[ \t]+", " ", "\n".join(keep)).strip()


def chunk_pages(pages: list[dict], size: int = 600, overlap: int = 100) -> list[dict]:
    """Cut each cleaned page into chunks of about `size` characters. Every chunk keeps its doc, page and status."""
    chunks = []
    for pg in pages:
        text = clean_page(pg["text"])
        if not text:
            continue
        status = "superseded" if pg["doc"] in SUPERSEDED else "current"
        sentences = re.split(r"(?<=[.!?])\s+", text)
        cur = ""
        for sent in sentences:
            if cur and len(cur) + len(sent) + 1 > size:
                chunks.append({"doc": pg["doc"], "page": pg["page"], "status": status, "text": cur})
                cur = cur[-overlap:] + " " + sent
            else:
                cur = (cur + " " + sent).strip()
        if cur:
            chunks.append({"doc": pg["doc"], "page": pg["page"], "status": status, "text": cur})
    return chunks
