# Omkar – Training Sandbox

## Purpose
A training repo for learning **Python, FastAPI, MongoDB, PostgreSQL and React**, using **public APIs and synthetic data only**.

## Ground Rules
1. Work only in this repo. Use synthetic data and public APIs.
2. Never commit secrets. Use `.env` (it's gitignored) and copy from `.env.example`.
3. Use one branch per task, named `week<N>/<short-task-name>` (e.g. `week2/vessels-crud`).
4. Open a PR for each task, with a description, how to test it and screenshots.
5. Stuck for more than 2 hours? Ask your mentor.

## Weekly Rhythm
- **Daily:** 15-min check-in
- **Ongoing:** PR reviews
- **Friday:** 45-min demo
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

| Week | Focus | Outcome |
|------|-------|---------|
| [1](week1/README.md) | Git, Docker & the command line | Containerised Express API + Compose stack (API, MongoDB, PostgreSQL); clean PR workflow |
| [2](week2/README.md) | Python, FastAPI & MongoDB | Tested Vessels + Voyages API on MongoDB with 5 aggregations, running in Docker |
| [3](week3/README.md) | PostgreSQL, code quality & CI | Same API on PostgreSQL (SQLAlchemy + Alembic), SQL aggregations, GitHub Actions CI |
| [4](week4/README.md) | React dashboard & capstone | React + TypeScript dashboard; full stack runs with one `docker compose up` |

Each week ends with a Friday demo. Each week's README lists daily tasks as checkboxes; each day folder has its own README.
