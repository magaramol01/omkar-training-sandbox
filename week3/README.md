# Week 3 – PostgreSQL, Code Quality & CI

**Dates:** Mon 4 – Fri 8 Jan 2027  
**Review & demo:** Mon 11 Jan 2027

## Goal
Store the same vessel and voyage data in PostgreSQL, compare it with MongoDB, and add automated checks so every PR is linted, tested and built.

## Day 1 – PostgreSQL & SQL ([details](day1-postgres-sql/README.md))
- [ ] Add `postgres:16` to the Compose stack with a named volume and health check
- [ ] Design tables for `vessels` and `voyages` (keys, foreign key, constraints, sensible types)
- [ ] Load the same synthetic data as Week 2
- [ ] Rewrite the 5 Week 2 aggregations in SQL (`GROUP BY`, `JOIN`, `date_trunc`, window functions)
- [ ] Use `EXPLAIN ANALYZE`; add indexes and compare

## Day 2 – SQLAlchemy & Alembic ([details](day2-sqlalchemy-alembic/README.md))
- [ ] Model the tables with SQLAlchemy 2.0 (typed `Mapped[...]` style)
- [ ] Create the schema with Alembic migrations, not `create_all`
- [ ] Add a repository layer so the API can use MongoDB or PostgreSQL, chosen by an env variable
- [ ] Port the vessels and voyages endpoints to the PostgreSQL repository

## Day 3 – API Quality ([details](day3-api-quality/README.md))
- [ ] Pagination and filtering on list endpoints (`limit`, `offset`, `type`, `flag`)
- [ ] Consistent error responses and custom exception handlers
- [ ] Settings via `pydantic-settings`; no hard-coded config
- [ ] Structured logging for requests and errors
- [ ] Run the Week 2 tests against both stores

## Day 4 – Linting, Pre-commit & CI ([details](day4-ci/README.md))
- [ ] Add Ruff (lint + format) and a `pre-commit` config
- [ ] Write `.github/workflows/ci.yml`: Ruff, pytest (with a PostgreSQL service container), Docker build
- [ ] Make the workflow run on every PR to `main`
- [ ] Break a test on purpose and confirm the PR shows a failing check

## Day 5 – Comparison & Demo ([details](day5-compare-demo/README.md))
- [ ] Write `week3/notes/mongo-vs-postgres.md`: schema, queries, performance, when to use each
- [ ] Update the README for both stores
- [ ] Raise the PR by end of Friday; demo at the Monday review: same API, two databases, green CI

## Deliverables
- [ ] PostgreSQL schema with Alembic migrations and seed script
- [ ] The 5 Week 2 aggregations rewritten in SQL
- [ ] API able to run on either store, selected by configuration
- [ ] GitHub Actions workflow: lint, test, Docker build
- [ ] Written MongoDB vs PostgreSQL comparison

## Resources
- PostgreSQL tutorial: https://www.postgresql.org/docs/current/tutorial.html
- SQLAlchemy 2.0 tutorial: https://docs.sqlalchemy.org/en/20/tutorial/
- Alembic tutorial: https://alembic.sqlalchemy.org/en/latest/tutorial.html
- GitHub Actions: https://docs.github.com/en/actions
- Ruff: https://docs.astral.sh/ruff/
- pytest: https://docs.pytest.org/
