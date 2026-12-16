# Week 1, Day 4 – Writing Dockerfiles

Branch: `week1/dockerfile`

## Tasks
- [ ] Build a tiny Express API (`GET /health`, `GET /vessels` reading `week2/day1-python-basics/data/vessels.csv`)
- [ ] Write a Dockerfile for it; add a `.dockerignore`
- [ ] Order instructions for layer caching (copy `package*.json` and install before copying source)
- [ ] Convert to a multi-stage build; run as a non-root user
- [ ] Compare image sizes (`node:22` vs `node:22-slim` vs `node:22-alpine`) and note the results
- [ ] Pass configuration with environment variables, never baked-in secrets

## Resources
- Pro Git book: https://git-scm.com/book/en/v2
- Learn Git Branching (interactive): https://learngitbranching.js.org/
- GitHub pull requests: https://docs.github.com/en/pull-requests
- Docker – Get started: https://docs.docker.com/get-started/
- Dockerfile reference: https://docs.docker.com/reference/dockerfile/
- Docker Compose: https://docs.docker.com/compose/
- The Linux command line: https://linuxcommand.org/lc3_learning_the_shell.php
