# Contributing

## 1. Branch Naming
One branch per task, named `week<N>/<short-task-name>`:

- `week1/python-basics`
- `week1/vessels-crud`
- `week1/aggregations`

Always branch from an up-to-date `main`:

```bash
git checkout main && git pull
git checkout -b week1/vessels-crud
```

## 2. Commit Message Style
Use a type prefix, then a short summary in the imperative mood:

| Prefix  | Use for                          | Example                                  |
|---------|----------------------------------|------------------------------------------|
| `feat:` | New functionality                | `feat: add GET /vessels/{id} endpoint`   |
| `fix:`  | Bug fixes                        | `fix: return 404 for unknown vessel id`  |
| `test:` | Adding or updating tests         | `test: cover vessel create validation`   |
| `docs:` | Documentation only               | `docs: add example requests to README`   |

Keep commits small and focused on one change.

## 3. Pull Request Checklist
Before requesting a review, confirm:

- [ ] Tests pass locally (`pytest`)
- [ ] README updated (setup, run, test, example requests)
- [ ] No secrets, tokens or `.env` files committed
- [ ] PR description covers what changed and how to test it
- [ ] Screenshots added where relevant
- [ ] All review comments addressed

## 4. No Secrets / No Real Company Data
- **Never** commit passwords, API keys, tokens or connection strings. Keep them in `.env`, which is gitignored.
- Add new settings to `.env.example` with **placeholder values only**.
- Use **only synthetic data and public APIs**. Do not copy real company data, customer data, internal code or internal documents into this repo.
- If you commit a secret by mistake, tell your mentor straight away. Removing it in a later commit is not enough.
