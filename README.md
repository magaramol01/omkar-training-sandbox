# Omkar – Training Sandbox

## Purpose
A training repo for learning **Python, FastAPI, MongoDB, PostgreSQL and React**, using **public APIs and synthetic data only**.

## Ground Rules
1. Work only in this repo. Use synthetic data and public APIs.
2. Never commit secrets. Use `.env` (it's gitignored) and copy from `.env.example`.
3. Use one branch per task, named `week<N>/<short-task-name>` (e.g. `week1/vessels-crud`).
4. Open a PR for each task, with a description, how to test it and screenshots.
5. Stuck for more than 2 hours? Ask your mentor.

## Weekly Rhythm
- **Daily:** 15-min check-in
- **Ongoing:** PR reviews
- **Friday:** 45-min demo
- **Weekly:** 1:1 with your mentor

## Setup
Prerequisites: Python 3.11+, Docker, Git.

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Create your local environment file
cp .env.example .env

# 3. Start MongoDB
docker compose up -d
```

## Curriculum
- [Week 1 – FastAPI + MongoDB REST API](week1/README.md)
