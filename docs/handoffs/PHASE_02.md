# Phase 02 handoff: database and backend foundation

Branch: `phase/02-database-and-backend-foundation`

## Completed
- The 3 starter migrations apply from empty locally and are pushed to `certchain-v2`.
- Tenant isolation test passes locally, with extra cases.
- API skeleton: settings, database pool, tenant transaction, standard error format, request IDs, redacted access log.
- `/healthz` and `/readyz` work locally.
- Dockerfile builds, and the container answers `/healthz`.

## Files changed
- `apps/api/certchain/{main,config,db,errors,logging}.py`
- `apps/api/tests/`
- `apps/api/Dockerfile`
- `apps/api/.dockerignore`
- `supabase/tests/tenant_isolation.sql`
- `docs/handoffs/PHASE_02.md`

## Decisions
- Kept the starter repo's 3 migrations instead of splitting them, as the Phase 02 file instructs.
- The API connects as the limited `app_api` role.

## API contracts
- `GET /healthz`: the server is running.
- `GET /readyz`: the server can reach the database.
- Errors use the standard envelope in `ERROR_CONVENTIONS.md`.

## Database changes
Pushed to `certchain-v2` on 2027-01-01:
- `20261225000001_schema.sql`
- `20261225000002_security.sql`
- `20261225000003_storage.sql`

`supabase migration list` shows all 3 under both Local and Remote.

## Tests run and results
- Run in `apps/api` on 2027-01-01:
  - `uv run python -m pytest -q`: 26 passed, 0 skipped, 1 warning.
  - `uv run ruff check .`: all checks passed.
- Tenant isolation SQL test: passed (local).

## Not verified
- Safety test and anon/authenticated access against the online database.
- `/readyz` against the online database.
- CI checks on GitHub.
- Senior review of the `security definer` functions.
- Concurrent demotion testing and coverage of the remaining tables.

## Known limitations and issues
- `public` is not yet removed from the online Data API exposed schemas. My account lacks permission, so an admin needs to do it.
- Locally, run the isolation test as `supabase_admin`, because `postgres` cannot switch to `app_api`.
- Outside development, `config.py` still accepts a database URL with no password or with `localdev`.
- Unhandled errors are logged with full details, which could include names or e-mails.
- `/readyz` checks the database only. The architecture document also mentions storage.

## Instructions for Phase 03 (Junior 2)
- Start only after this pull request is merged and the tracker says Approved.
- Run database queries for a club through `tenant_tx(principal)`.
- Change tables only through new migration files.