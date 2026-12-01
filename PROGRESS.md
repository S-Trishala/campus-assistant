# Campus Assistant - Progress Log

## Current status
- Stage: 1
- Step: 1.7a Baseline Retrieval Measured -> Next: 1.7c Answer Accuracy
- Today's goal: Built vector store, hand-built cosine retriever, Gemini RAG, and 40-question retrieval eval

## Done so far
- [x ] Stage 1: corpus generated
- [x] Stage 1: answer key (40 facts) written
- [ ] Stage 1: baseline RAG built and scored
- [ ] Stage 1: improvements (one at a time) with scores
- [ ] Stage 2: SQLite timetable loaded
- [ ] Stage 2: tools written and tested
- [ ] Stage 2: agent loop + validation + CR-only check
- [ ] Stage 3: eval set (30 cases) + eval.py
- [ ] Stage 3: Docker + deployment
- [ ] README written in my own words

## Scores log
| Date | What I changed | Retrieval hit rate | Answer accuracy |
|---|---|---|---|
| 2026-12-01 | baseline (chunk=400, overlap=80, k=1) | 90.0% (36/40) | TBD |
| 2026-12-01 | baseline (chunk=400, overlap=80, k=3) | 100.0% (40/40) | TBD |

## Session log
### 2026-11-27
- Built: Project workspace initialized with PROGRESS.md, README.md, and gitignore.
- Learned (in my own words): 
- What broke and how I fixed it: 
- Still unclear: 
- Next step: Answer diagnostic questions & complete Step 1.1 verification.
### 2026-11-28
- Built: Installed Python 3.15, created .venv sandbox, configured .gitignore, and initialized Git repo.
- Learned (in my own words): A venv keeps project libraries isolated so they don't break my computer's global Python. .gitignore tells Git to ignore heavy or secret folders like .venv.
- What broke and how I fixed it: PowerShell blocked Activate.ps1 with an ExecutionPolicy error. Fixed it for this terminal using: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process.
Next step: Step 1.2 - Generate synthetic campus documents and 40-question answer key.
### 2026-12-01
- Built: Chunker (`src/chunker.py`), ChromaDB vector store (`src/vector_store.py`), hand-built cosine similarity + top-k (`src/retriever.py`), Gemini cited RAG (`src/rag.py`), and retrieval evaluator (`src/eval_rag.py`).
- Learned (in my own words): <WRITE THIS YOURSELF IN 1-2 LINES>
- What broke and how I fixed it: Python 3.15 failed to build numpy (switched venv to Python 3.12); `dp/mag_a*mag_b` gave 25.0 (fixed operator precedence with brackets); `GGEMINI_API_KEY`/60-char `.env` error (fixed key name and pasted clean 39-char key); `gemini-3.8-flash` 503 retries (switched to `gemini-3.5-flash-lite`); `misses.append` 4-arg TypeError (wrapped in a tuple).
- Still unclear: <WRITE ANYTHING UNCLEAR, OR "None">
- Next step: Answer the 1-sentence @1 vs @3 checkpoint, measure Answer Accuracy separately (1.7c), run single-change improvements (1.8: bad chunk size, metadata filter, hybrid search), then start Stage 2.

## My glossary
- virtual environment = 
- gitignore = 
- environment variable = 
- chunk = 
- embedding = 
- top-k = 
- cosine similarity = 
- vector store = 
- hybrid search = 
- reranking = 
- function calling = 
- agent loop = 
- corpus=
