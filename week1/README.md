# Week 1 – FastAPI + MongoDB REST API

## Goal
Build a small, tested REST API in Python (FastAPI) backed by MongoDB.

## Day 1 – Python Basics ([details](day1-python-basics/README.md))
- [ ] Set up a venv and `requirements.txt`
- [ ] Practise Python basics: comprehensions, f-strings, classes, dataclasses, exceptions, type hints
- [ ] Write a script that reads `vessels.csv` and prints totals by vessel type
- [ ] Write pytest tests for the script

## Day 2 – FastAPI ([details](day2-fastapi/README.md))
- [ ] Create a FastAPI app with `GET /health`
- [ ] Define Pydantic `Vessel` models
- [ ] Implement in-memory CRUD for `/vessels`
- [ ] Return correct status codes (201 / 404 / 422)
- [ ] Explore the interactive docs at `/docs`

## Day 3 – MongoDB ([details](day3-mongodb/README.md))
- [ ] Run MongoDB via Docker (`docker compose up -d`)
- [ ] Practise CRUD in `mongosh`
- [ ] Swap the in-memory store for MongoDB (motor or pymongo)
- [ ] Seed `vessels` (20) and `voyages` (100+: `vessel_id`, departure/arrival port, dates, `distance_nm`, `avg_speed_kn`, `fuel_used_t`)
- [ ] Write a short note on embedding vs referencing

## Day 4 – Aggregation ([details](day4-aggregation/README.md))
- [ ] Average speed per vessel
- [ ] Fuel per vessel per month
- [ ] Top 5 longest voyages
- [ ] Voyages per departure port
- [ ] Fuel per nm per vessel type (via `$lookup`)
- [ ] Expose 2 aggregations as API endpoints
- [ ] Add indexes and compare `explain()` before and after

## Day 5 – Tests & Demo ([details](day5-tests-demo/README.md))
- [ ] Write 10+ API tests with `TestClient`
- [ ] Write a README with setup, run, test and example requests
- [ ] Raise the PR and demo it

## Deliverables
- [ ] Vessels + Voyages API on MongoDB
- [ ] 5 aggregations
- [ ] Tests
- [ ] README
