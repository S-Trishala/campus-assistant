# Campus Assistant - Progress Log

## Current status
- Stage: 1
- Step: 1.1 Complete -> Starting 1.2
- Today's goal: ynthetic dataset and answer key design

## Done so far
- [ ] Stage 1: corpus generated
- [ ] Stage 1: answer key (40 facts) written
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
|  | baseline |  |  |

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
