"""Milestone 2: clean the text and cut it into chunks that keep their source."""
import re

SUPERSEDED = {"returns_policy_v2.pdf"}   # replaced by returns_policy_v3.pdf on 1 April 2025


def clean_page(text: str) -> str:
    """Remove headers, footers and page numbers, and tidy the spacing."""
    # TODO M2: drop the repeated header/footer lines you found in M1, then collapse extra spaces
    raise NotImplementedError("Your turn: see the TODO above")


def chunk_pages(pages: list[dict], size: int = 600, overlap: int = 100) -> list[dict]:
    """Cut each cleaned page into chunks of about `size` characters. Every chunk keeps its doc, page and status."""
    # TODO M2: split on sentence ends so a fact is not cut in half; keep doc, page and status on every chunk
    raise NotImplementedError("Your turn: see the TODO above")
