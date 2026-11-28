# Gift and Bliss Supplies: Ask the Documents

Starter code for the **AI Guided: Gift and Bliss Supplies, Ask the Documents** project by **Instrovate Technologies** ([cvfine.com](https://cvfine.com)).

You build an app that answers questions from a pile of messy company PDFs: read the PDFs, clean and cut them up, search them by keyword and by meaning, make an AI answer only from what it finds, show its sources, and put a chat page on top. This repository is only the starting point; the documents are fetched for you with your personal token.

## Start here (no installs needed)

1. Click the green **Use this template** button, then **Create a new repository**. Name it, choose **Public**, and create it. This is your own copy.
2. On your new repository click **Code**, then **Codespaces**, then **Create codespace on main**. A full VS Code opens in your browser. Wait about two minutes for it to finish setting up.
3. In the terminal at the bottom run: `bash get_docs.sh` and paste your personal token when asked. You should see 9 PDF files.
4. Open `.env`, paste your free AI key (see the comments in `.env.example`), and save.
5. Follow the step-by-step instructions for each milestone on your cvfine.com project page.

| Milestone | File to work in | Run it |
|---|---|---|
| 1. Meet the PDFs | `starter/rag/extract.py` | `python starter/m1_extract.py` |
| 2. Clean and chunk | `starter/rag/clean.py` | `python starter/m2_chunk.py` |
| 3. Search | `starter/rag/search.py` | `python starter/m3_search.py` |
| 4. Grounded answers | `starter/rag/answer.py`, `starter/rag/answer_rules.md` | `python starter/m4_answer.py` |
| 5. Ten-question test | `challenge.py` | `python challenge.py` |
| 6. API | `starter/api/main.py` | `cd starter && uvicorn api.main:app --port 8000` |
| 7. Chat page | `starter/web/src/App.jsx` | `cd starter/web && npm run dev` |

Your work is saved in your own repository. Link it when you submit a milestone, and share it with the world.

## Credit

Documents and project design: Instrovate Technologies, cvfine.com. When you publish what you build, please keep the line "Built on the Gift and Bliss Supplies project by Instrovate Technologies (cvfine.com)".

## Run the chat page

1. Terminal 1: cd starter && uvicorn api.main:app --port 8000
2. Terminal 2: cd starter/web && npm install && npm run dev
3. Open the port 5173 pop-up and ask a question. Answers show their document and page as chips.

Built on the Gift and Bliss Supplies project by Instrovate Technologies (cvfine.com)
