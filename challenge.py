"""Milestone 5: pull a fresh set of 10 questions from the course server, answer them with YOUR system, submit the answers.
The server marks them and tells you which passed. Correct answers are never shown."""
import os, sys, json, requests
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "starter"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "starter", "api"))
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
from llm import chat
from rag.extract import load_all
from rag.clean import chunk_pages
from rag.search import KeywordIndex, MeaningIndex
from rag.answer import answer

BASE = os.environ.get("GBS_COURSE_API", "https://cvfine-api-prod-f2ffafhcfvgtfmfb.centralus-01.azurewebsites.net/api")
TOKEN = os.environ["GBS_TOKEN"]  # shown on your cvfine.com project page
H = {"Authorization": f"Bearer {TOKEN}"}
chunks = chunk_pages(load_all())
try:
    index = MeaningIndex(chunks)
except Exception:
    index = KeywordIndex(chunks)
resp = requests.get(f"{BASE}/v1/docqa/challenge", headers=H, timeout=30).json()
if "questions" not in resp:
    raise SystemExit("The test is not open yet: " + str(resp.get("error") or resp) + "\nFinish Milestones 1 to 4 on your cvfine.com project page first, then run this again.")
qs = resp["questions"]
out = []
for q in qs:
    r = answer(q["text"], index, chat)
    out.append({"id": q["id"], "answer": r["answer"], "sources": [f'{s["doc"]}' for s in r["sources"]]})
print(json.dumps(requests.post(f"{BASE}/v1/docqa/challenge/submit", headers=H, json={"answers": out}, timeout=90).json(), indent=2))
