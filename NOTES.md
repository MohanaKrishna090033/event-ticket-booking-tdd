## 2026-12-10

- Stack: FastAPI + SQLAlchemy + PostgreSQL, React + Vite + Tailwind.
  Python is my strongest backend language; Postgres gives real constraints
  and safe concurrent updates.

### Slice 0 (health, config, DB, clock)

- Two Postgres containers: dev on 5432, tests on 5433 (in-memory tmpfs),
  so the test suite can never wipe dev data.
- Tests swap the database by overriding the `get_db` dependency
  (`app.dependency_overrides`), not by editing env vars at runtime.
- `/api/health` runs `SELECT 1`: 200 when the DB answers, 503 when not.
  The 503 path is tested with a fake session that raises, no DB needed.
- `Clock` protocol + `SystemClock` (UTC). Services will take a Clock so
  tests can freeze time for "event already started" rules.
- Alembic reads `DATABASE_URL` from app settings; no URL in alembic.ini.
- Hit a snag: Docker Desktop on Windows 11 Home needed WSL installed first.
- AI: Claude Code wrote the Slice 0 finishing commits (test DB, clock,
  DB health check, Alembic). I reviewed each red test failing before
  the green commit. My first two Slice 0 commits lack the co-author
  trailer; every AI-assisted commit from here on has it.
