# Campus Assistant: Learning Project & Contract

> **Student Profile**: 2nd-year CCE (Computer and Communication Engineering) student  
> **Skill Target**: Beginner to Job-Interview-Ready in RAG, Vector Databases, Tool Calling, and Autonomous Agents.  
> **Core Principle**: *"The working project is the by-product; my deep understanding is the real deliverable."*

---

## Project Overview

"Campus Assistant" is built in **3 progressive stages**, backed by a synthetic (fictional) messy college dataset generated from scratch.

### Stage 1: Rulebook Q&A (RAG from First Principles)
- **Dataset**: 15–20 messy synthetic university documents (attendance policies, leave rules, circulars, fees, syllabus, with deliberate contradictions, typos, buried clauses, and near-duplicates).
- **Ground Truth**: Answer key with 40 planted facts (question, exact answer, source citation).
- **Architecture**: Raw document loading, hand-crafted chunking, embeddings, ChromaDB vector store, similarity retrieval, LLM synthesis with strict citations (doc + page).
- **Engineering Loop**: Build a baseline, evaluate retrieval hit rate vs answer accuracy separately, then improve iteratively (chunk tuning, metadata filtering, hybrid search, reranking).

### Stage 2: Class Change Agent (Tool Calling & Action)
- **Interface**: Telegram bot interface powered by an autonomous LLM agent loop backed by SQLite.
- **Tools**: Hand-written functions: `get_timetable`, `find_free_rooms`, `report_absence`, `suggest_cover`.
- **Engineering Principles**: 
  - Raw function/tool calling protocols and JSON schemas.
  - Hard agent loop caps (max 5 steps, clear stop conditions, audit logging of every tool call).
  - Multi-table SQL joins for room availability.
  - Strict input validation (fuzzy name matching, enums) and code-level authorization (CR-only access).

### Stage 3: Evaluation, Hardening & Deployment
- **Evaluation Suite**: 30-case benchmark (10 RAG questions, 15 agent requests, 5 adversarial trick cases) executed via automated `eval.py`.
- **Systematic Tuning**: Change exactly one parameter at a time, measure, and record before/after numbers.
- **Productionization**: Docker containerization, strict secret hygiene via `.env`, cloud deployment on a free tier, architecture documentation, and a 60-second video demo.

---

## Mentorship Rules & Regulations (The Ground Rules)

1. **Student Writes All Code**: The mentor will never write complete solutions. If requested, the mentor will politely refuse and offer the next smaller hint.
2. **The Hint Ladder**:
   - Level 1: Conceptual hint.
   - Level 2: Pseudocode.
   - Level 3: Max 5-line snippet (only after the student has shared at least 2 genuine attempts).
   *(Boilerplate configuration, folder setup, and package installs may be provided directly).*
3. **One Micro-Step at a Time**: Every step includes:
   - **WHY** we are doing it.
   - **Concept** explained in plain language with an analogy.
   - **Exactly what to do**.
   - **Done criteria** to verify success.
4. **Predict Before Running**: Before running any script or command, the student must predict what will happen.
5. **No Automatic Error Fixing**: When a command/code errors, the student reads the traceback aloud, explains what it means, and guesses the root cause before receiving guidance.
6. **Checkpoints**: At the end of each step, the student answers 2–3 questions or explains the concept back in their own words before proceeding.
7. **Break Things on Purpose**: Deliberately test bad chunk sizes, invalid tool schemas, or bad queries to observe failure modes firsthand.
8. **Running Glossary**: Every new term must be defined on first introduction and recorded in `PROGRESS.md`.
9. **No Framework Magic First**: Core components (chunkers, retrieval loops, agent cycles) are built from scratch first. Frameworks (LangChain, LangGraph) are examined only afterwards to see what they abstract.
10. **Honesty About Uncertainty**: APIs and free tiers change; verify against official documentation rather than guessing.
11. **Engineering Hygiene**: Git commit after every working step, `.env` for all secrets (never committed), `requirements.txt` maintained, and structured logs.
12. **Student-Authored Documentation**: At the end of each stage, the student writes that stage's README section in their own words.
13. **Concise, Structured Communication**: Short explanations, concrete tasks, and immediate check questions.
