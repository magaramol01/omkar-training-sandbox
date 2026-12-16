# Week 3, Day 1 – PostgreSQL & SQL

Branch: `week3/postgres-schema`

## Tasks
- [ ] Add `postgres:16` to the Compose stack with a named volume and health check
- [ ] Design tables for `vessels` and `voyages` (keys, foreign key, constraints, sensible types)
- [ ] Load the same synthetic data as Week 2
- [ ] Rewrite the 5 Week 2 aggregations in SQL (`GROUP BY`, `JOIN`, `date_trunc`, window functions)
- [ ] Use `EXPLAIN ANALYZE`; add indexes and compare

## Resources
- PostgreSQL tutorial: https://www.postgresql.org/docs/current/tutorial.html
- SQLAlchemy 2.0 tutorial: https://docs.sqlalchemy.org/en/20/tutorial/
- Alembic tutorial: https://alembic.sqlalchemy.org/en/latest/tutorial.html
- GitHub Actions: https://docs.github.com/en/actions
- Ruff: https://docs.astral.sh/ruff/
- pytest: https://docs.pytest.org/
