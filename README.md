# Omkar – Training Sandbox

## Purpose
A training repo for learning **Python, FastAPI, MongoDB, PostgreSQL and React**, using **public APIs and synthetic data only**.

## Ground Rules
1. Work only in this repo. Use synthetic data and public APIs.
2. Never commit secrets. Use `.env` (it's gitignored) and copy from `.env.example`.
3. Use one branch per task, named `week<N>/<short-task-name>` (e.g. `week2/vessels-crud`).
4. Open a PR for each task, with a description, how to test it and screenshots.
5. Stuck for more than 2 hours? Ask your mentor.
6. Write the code yourself. See [Using AI Tools](#using-ai-tools) below.

## Using AI Tools
Try not to use AI for any coding task. Learn from AI, but don't let it do your job.

| ✅ OK: learning with AI | ❌ Not OK: AI doing the work |
|---|---|
| Asking it to explain a concept, error message or piece of documentation | Asking it to write the code for a task |
| Asking why your own code doesn't work, then fixing it yourself | Pasting its code into your branch |
| Asking for practice questions or a quiz on a topic | Using AI autocomplete or agents (e.g. Copilot, Cursor) to write code in this repo |
| Comparing approaches after you have written your own solution | Using AI to write PR descriptions, notes or the retrospective |

At every review, expect to explain any line of your code. If you can't explain it, rewrite it until you can.

## Weekly Rhythm
- **Daily:** 15-min check-in
- **Ongoing:** PR reviews
- **Monday:** 45-min weekly review and demo of the previous week's work
- **Weekly:** 1:1 with your mentor

## Setup
Prerequisites: Git, Docker (with Compose), Python 3.11+, Node.js 22+.

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Create your local environment file
cp .env.example .env

# 3. Start MongoDB
docker compose up -d
```

## 4-Week Plan

| Week | Dates | Review | Focus | Outcome |
|------|-------|--------|-------|---------|
| [1](week1/README.md) | Mon 21 – Fri 25 Dec 2026 | Mon 28 Dec | Git, Docker & the command line | Containerised Express API + Compose stack (API, MongoDB, PostgreSQL); clean PR workflow |
| [2](week2/README.md) | Mon 28 Dec 2026 – Fri 1 Jan 2027 | Mon 4 Jan | Python, FastAPI & MongoDB | Tested Vessels + Voyages API on MongoDB with 5 aggregations, running in Docker |
| [3](week3/README.md) | Mon 4 – Fri 8 Jan 2027 | Mon 11 Jan | PostgreSQL, code quality & CI | Same API on PostgreSQL (SQLAlchemy + Alembic), SQL aggregations, GitHub Actions CI |
| [4](week4/README.md) | Mon 11 – Fri 15 Jan 2027 | Mon 18 Jan (final review) | React dashboard & capstone | React + TypeScript dashboard; full stack runs with one `docker compose up` |

Each week's work is reviewed and demoed on the following Monday, before the next week starts. Raise the week's PR by end of Friday so it can be reviewed beforehand. Each week's README lists daily tasks as checkboxes; each day folder has its own README.
