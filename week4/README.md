# Week 4 – React Dashboard & Capstone

**Dates:** Mon 11 – Fri 15 Jan 2027  
**Review & demo:** Mon 18 Jan 2027 (final review)

## Goal
Build a React + TypeScript front end on top of the API and ship the whole stack with one `docker compose up`.

## Day 1 – React Setup & Vessel List ([details](day1-react-setup/README.md))
- [ ] Scaffold Vite + React + TypeScript in `week4/web`
- [ ] Configure CORS in FastAPI and an API base URL via Vite env variables
- [ ] Generate or write TypeScript types that match the API's Pydantic models
- [ ] Vessel list page with loading, empty and error states (TanStack Query)

## Day 2 – Detail Pages & Forms ([details](day2-crud-ui/README.md))
- [ ] Vessel detail page listing its voyages
- [ ] Create and edit vessel forms with client-side validation
- [ ] Show API validation errors (422) next to the right fields
- [ ] Client-side routing between list, detail and form pages

## Day 3 – Dashboard & Charts ([details](day3-dashboard/README.md))
- [ ] Dashboard page using the aggregation endpoints
- [ ] Chart: fuel used per vessel per month
- [ ] Chart: average speed per vessel
- [ ] Table: top 5 longest voyages
- [ ] Filters (vessel type, date range) passed through to the API

## Day 4 – Containerise & Ship ([details](day4-ship-it/README.md))
- [ ] Multi-stage Dockerfile for the front end: build with Node, serve with nginx
- [ ] Add the front end to Compose; whole stack starts with one command
- [ ] Add a front-end build step to the CI workflow
- [ ] Final README: architecture diagram, setup, screenshots

## Day 5 – Final Demo & Retrospective ([details](day5-final-demo/README.md))
- [ ] Fresh-clone test: follow your own README on a clean checkout
- [ ] Final demo at the Monday review (30 min): walkthrough, code tour, one thing you would redo
- [ ] Write `week4/notes/retrospective.md`: what went well, what was hard, what to learn next
- [ ] Self-review: pick your weakest PR and list what you would change

## Deliverables
- [ ] React + TypeScript dashboard: vessels, voyages, charts
- [ ] Front end containerised (multi-stage build, served by nginx)
- [ ] Full stack starts with one `docker compose up`
- [ ] Final README, demo and retrospective

## Resources
- React – Learn: https://react.dev/learn
- Vite guide: https://vite.dev/guide/
- TypeScript handbook: https://www.typescriptlang.org/docs/handbook/intro.html
- TanStack Query: https://tanstack.com/query/latest
- Recharts: https://recharts.org/
- Docker multi-stage builds: https://docs.docker.com/build/building/multi-stage/
