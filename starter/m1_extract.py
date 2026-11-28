"""Milestone 1. Run: python starter/m1_extract.py"""
from rag.extract import load_all, find_problems

pages = load_all()
print(f"{len(pages)} pages read from the PDFs\n")
for p in pages[:3]:
    print("---", p["doc"], "page", p["page"], "---")
    print(p["text"][:300], "\n")
prob = find_problems(pages)
print("Pages with no text (probably scans):", prob["empty_pages"])
print("Lines repeated on many pages (headers and footers):")
for ln in prob["repeated_lines"]:
    print("  ", ln)
print("\nNow open docs/staff_handbook.pdf and docs/returns_policy_v2.pdf and v3. Write down in NOTES.md every problem you can see.")
