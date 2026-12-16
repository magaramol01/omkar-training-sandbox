# Week 2 – Python, FastAPI & MongoDB

**Dates:** Mon 28 Dec 2026 – Fri 1 Jan 2027  
**Review & demo:** Mon 4 Jan 2027

## Goal
Build a small, tested REST API in Python (FastAPI) backed by MongoDB, running in Docker.

## Day 1 – Python Basics ([details](day1-python-basics/README.md))
- [ ] Create a virtual environment (`python -m venv .venv`) and a `requirements.txt`
- [ ] Practise comprehensions, f-strings, classes, dataclasses, exceptions and type hints
- [ ] Write `week2/notes/python-vs-js.md`: 10 things that differ from JavaScript
- [ ] Write a script that reads `data/vessels.csv` and prints totals by vessel type (count and gross tonnage)
- [ ] Write pytest tests for the script

## Day 2 – FastAPI ([details](day2-fastapi/README.md))
- [ ] Create a FastAPI app with `GET /health`
- [ ] Define Pydantic `Vessel` models (create, update and response)
- [ ] Implement in-memory CRUD for `/vessels`
- [ ] Return correct status codes: 201 on create, 404 when not found, 422 on validation errors
- [ ] Explore the interactive docs at `/docs`; compare with how you built Express APIs

## Day 3 – MongoDB ([details](day3-mongodb/README.md))
- [ ] Start MongoDB via Docker: `docker compose up -d`
- [ ] Practise CRUD in `mongosh`
- [ ] Swap the in-memory store for MongoDB (motor or pymongo), reading `MONGO_URI` from `.env`
- [ ] Seed `vessels` (20, from Day 1's CSV) and `voyages` (100+ synthetic: `vessel_id`, departure/arrival port, dates, `distance_nm`, `avg_speed_kn`, `fuel_used_t`)
- [ ] Write a short note on embedding vs referencing, and which you chose for voyages and why

## Day 4 – Aggregation ([details](day4-aggregation/README.md))
- [ ] Average speed per vessel
- [ ] Fuel used per vessel per month
- [ ] Top 5 longest voyages
- [ ] Number of voyages per departure port
- [ ] Fuel per nautical mile per vessel type (via `$lookup`)
- [ ] Expose 2 of these as API endpoints
- [ ] Add indexes and compare `explain()` output before and after

## Day 5 – Tests, Docker & Demo ([details](day5-tests-demo/README.md))
- [ ] Write 10+ API tests with FastAPI `TestClient` (happy paths and error cases)
- [ ] Write a Dockerfile for the FastAPI app and add it to the Compose stack from Week 1
- [ ] Write a README covering setup, run, test and example requests
- [ ] Raise the PR by end of Friday; demo it at the Monday review

## Deliverables
- [ ] Vessels + Voyages API on MongoDB
- [ ] 5 aggregations, 2 exposed as endpoints
- [ ] 10+ API tests
- [ ] API containerised and added to the Compose stack
- [ ] README with setup, run, test and example requests

## Resources
- Python tutorial: https://docs.python.org/3/tutorial/
- FastAPI: https://fastapi.tiangolo.com/tutorial/
- Pydantic: https://docs.pydantic.dev/
- MongoDB University: https://learn.mongodb.com/
- Aggregation: https://www.mongodb.com/docs/manual/aggregation/
- pytest: https://docs.pytest.org/
