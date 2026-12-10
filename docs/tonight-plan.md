# Tonight (Thu 10 Dec): repo setup + Slice 0

## Context
Incubyte TDD kata: full-stack Event Ticket Booking System (FastAPI + Postgres + React/Tailwind), due Sun 13 Dec 10 PM (aim 4 PM). Your plan PDF already fixes the stack, data model, API and the 19 slices. What scores: visible Red-Green-Refactor commits, real tests, clean layers, honest AI usage (co-author trailers + unedited `prompts/`). Tonight's goal is the foundation, so Friday can be pure backend TDD.

Machine check: git 2.53, Python 3.13.5, Node 24 are installed. **Docker and GitHub CLI are missing.**

## Steps

### 1. Tools you install (you click, I can't approve installers for you)
```powershell
winget install -e --id Docker.DockerDesktop
```
```powershell
winget install -e --id GitHub.cli
```
Then: start Docker Desktop (may need a restart, enable WSL2 if asked), and run `gh auth login` yourself in a terminal (browser login — you enter your credentials, not me).

### 2. Repo + move this session there
- Create `D:\Projects\event-ticket-booking-tdd`, `git init`, move this Claude session into it (`change_directory`) so the work and history line up.
- First commit tonight (dated after you got the brief): `.gitignore` (Python, Node, `.env`), `README.md` stub, `NOTES.md` (decision log for the "My AI Usage" section), empty `prompts/`.
- `gh repo create event-ticket-booking-tdd --public --source . --push`.

### 3. Slice 0 — backend skeleton, test-first
Files:
- `docker-compose.yml` — Postgres 16, two DBs: `tickets` (dev) and `tickets_test`.
- `backend/pyproject.toml` / `requirements.txt` — fastapi, uvicorn, sqlalchemy 2, psycopg[binary], alembic, pydantic-settings, pyjwt, bcrypt (use `bcrypt` directly — passlib is unmaintained and breaks with bcrypt 4.x), pytest, pytest-cov, httpx.
- `backend/.env.example`, `backend/app/{main.py,config.py,db.py,clock.py}`.
- `backend/tests/integration/test_health.py`.

Commits (this is the pattern for every slice after):
1. `chore: scaffold backend project and docker postgres`
2. `test: health endpoint returns 200` — **red**, run pytest and see it fail
3. `feat: add GET /api/health` — **green**
4. `chore: add alembic and db connection check` (health test also checks DB reachable)

Every commit where I helped ends with two blank lines +
`Co-authored-by: Claude <noreply@anthropic.com>`.

### 4. Before bed
- Push. Add one line to `NOTES.md` on what you decided and why.
- Skim every file I wrote; ask me about any line you can't explain (the live interview extends this code).

## Things you do, not me
- Approve installers, `gh auth login`, any GitHub password/2FA.
- Install Incubyte's "Bee" plugin if you still want it (your plan mentions it).
- Later: export this session's `.jsonl` unedited into `prompts/` (it includes the earlier "are all MCPs here" exchange — that's fine, don't edit it; only redact secrets/paths).

## Verification
- `docker compose up -d` → Postgres healthy.
- `cd backend; pytest --cov=app` → health test green, coverage report prints.
- `uvicorn app.main:app --reload` → `http://localhost:8000/api/health` returns `{"status":"ok"}`, `/docs` loads.
- `git log --oneline` shows the red commit before the green one; GitHub repo is public and pushed.

## Next (Fri): slices 1–14 backend, one red/green/refactor loop each, per your plan PDF.
