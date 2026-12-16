# Day 3 – MongoDB

Branch: `week1/mongodb-store`

## Tasks
- [ ] Start MongoDB via Docker: `docker compose up -d`
- [ ] Practise CRUD in `mongosh` (insert, find, update, delete)
- [ ] Swap the in-memory store for MongoDB (motor or pymongo), reading `MONGO_URI` from `.env`
- [ ] Write a seed script for:
  - [ ] `vessels`: 20 documents (from `day1-python-basics/data/vessels.csv`)
  - [ ] `voyages`: 100+ synthetic documents with `vessel_id`, departure port, arrival port, departure/arrival dates, `distance_nm`, `avg_speed_kn`, `fuel_used_t`
- [ ] Write a short note on **embedding vs referencing**, and which you chose for voyages and why

## Resources
- Python tutorial: https://docs.python.org/3/tutorial/
- FastAPI: https://fastapi.tiangolo.com/tutorial/
- Pydantic: https://docs.pydantic.dev/
- MongoDB University: https://learn.mongodb.com/
- Aggregation: https://www.mongodb.com/docs/manual/aggregation/
- pytest: https://docs.pytest.org/
