# Week 1 – Git, Docker & the Command Line

**Dates:** Mon 21 – Fri 25 Dec 2026  
**Review & demo:** Mon 28 Dec 2026

## Goal
Be comfortable with the daily engineering workflow: the shell, Git branching and pull requests, Docker images and containers, and Docker Compose. Every later week builds on this.

## Day 1 – Shell & Git Fundamentals ([details](day1-shell-git-basics/README.md))
- [ ] Shell basics: `cd`, `ls`, `cat`, `grep`, `find`, pipes, redirection, environment variables
- [ ] Configure Git: name, email, default branch `main`, editor
- [ ] Practise the core loop: `status`, `add`, `commit`, `log`, `diff`, `show`
- [ ] Undo safely: `restore`, `revert`, `reset --soft`, `stash`
- [ ] Understand `.gitignore` (read this repo's) and why `.env` must never be committed
- [ ] Write `week1/notes/git.md`: a cheat sheet in your own words

## Day 2 – Git Collaboration & Pull Requests ([details](day2-git-collaboration/README.md))
- [ ] Branches: create, switch, list, delete; naming `week<N>/<task>`
- [ ] Merge vs rebase: try both on a throwaway branch and explain the difference in your notes
- [ ] Create a merge conflict on purpose and resolve it
- [ ] Interactive rebase to squash and reword commits before a PR
- [ ] Open a PR using the template; respond to review comments with new commits
- [ ] Complete levels 1–8 of *Learn Git Branching* (Main tab)

## Day 3 – Docker Basics ([details](day3-docker-basics/README.md))
- [ ] Concepts: image vs container, registry, layers, tags
- [ ] Everyday commands: `run`, `ps`, `logs`, `exec`, `stop`, `rm`, `images`, `pull`
- [ ] Ports (`-p`), environment variables (`-e`), named volumes vs bind mounts
- [ ] Run `mongo:7` and `postgres:16`; connect with `mongosh` and `psql` from inside the containers
- [ ] Prove data survives a container restart when using a named volume (and not without one)
- [ ] Clean up: `docker system df`, `docker system prune` (understand what it deletes first)

## Day 4 – Writing Dockerfiles ([details](day4-dockerfile/README.md))
- [ ] Build a tiny Express API (`GET /health`, `GET /vessels` reading `week2/day1-python-basics/data/vessels.csv`)
- [ ] Write a Dockerfile for it; add a `.dockerignore`
- [ ] Order instructions for layer caching (copy `package*.json` and install before copying source)
- [ ] Convert to a multi-stage build; run as a non-root user
- [ ] Compare image sizes (`node:22` vs `node:22-slim` vs `node:22-alpine`) and note the results
- [ ] Pass configuration with environment variables, never baked-in secrets

## Day 5 – Docker Compose & Demo ([details](day5-compose-demo/README.md))
- [ ] Write `week1/compose.yml` with the Express API, MongoDB and PostgreSQL
- [ ] Use a user-defined network and call services by name (`mongo`, `postgres`)
- [ ] Add health checks and `depends_on: condition: service_healthy`
- [ ] Use `env_file` with a `.env` copied from `.env.example`
- [ ] Practise `compose up -d`, `logs -f`, `exec`, `down` vs `down -v`
- [ ] Raise the PR by end of Friday; demo at the Monday review: clone → `docker compose up` → working API in under 2 minutes

## Deliverables
- [ ] Git cheat sheet in your own words (`week1/notes/git.md`)
- [ ] A containerised Express API with a production-style Dockerfile
- [ ] A Compose stack: API + MongoDB + PostgreSQL, with health checks and named volumes
- [ ] At least 3 merged PRs, including one with a resolved merge conflict

## Resources
- Pro Git book: https://git-scm.com/book/en/v2
- Learn Git Branching (interactive): https://learngitbranching.js.org/
- GitHub pull requests: https://docs.github.com/en/pull-requests
- Docker – Get started: https://docs.docker.com/get-started/
- Dockerfile reference: https://docs.docker.com/reference/dockerfile/
- Docker Compose: https://docs.docker.com/compose/
- The Linux command line: https://linuxcommand.org/lc3_learning_the_shell.php
