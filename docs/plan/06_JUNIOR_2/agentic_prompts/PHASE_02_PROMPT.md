# Build prompt: Phase 02 - Database and backend foundation

> **Starter repo:** supabase/migrations already holds the schema, security and storage SQL (3 files instead of 7), and the isolation test. Do not split or recreate them; verify on Supabase and build the API parts.
Copy everything below the line into Claude Code or Antigravity, run from the root of the `certchain` repository.

---

## Project
CertChain is an API-first platform for issuing and verifying event certificates. Parts: FastAPI API and Python worker (`apps/api`), Next.js Studio and Verify (`apps/web`), Supabase Postgres/Auth/Storage (`supabase/`). The plan is in `docs/plan/`.

**Architecture in brief:** the browser never reads tables; the API and worker connect as `app_api` / `app_worker` and set `app.org_id` per transaction; RLS and composite foreign keys enforce tenancy; jobs live in Postgres with leases; PDFs are rendered with Playwright and stored privately; public verification uses a high-entropy token stored only as a hash.

## Your assignment
Phase 02 of 14, owned by Junior 2 (support: Junior 1). Migrations, RLS, SQL tests and a FastAPI skeleton with tenant transaction, error envelope and request ids.

## Before writing code
1. Read these handoffs and confirm each dependency is merged:
- docs/handoffs/PHASE_00.md
2. Read:
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/DATABASE_ARCHITECTURE.md`
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/AUTHENTICATION_AND_RLS.md`
- `docs/plan/03_DATABASE_AND_API/MIGRATION_PLAN.md`
- `docs/plan/03_DATABASE_AND_API/DATABASE_SCHEMA.sql`
- `docs/plan/03_DATABASE_AND_API/RLS_POLICIES.sql`
- `docs/plan/03_DATABASE_AND_API/DATABASE_TESTING.md`
- docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md
- docs/plan/06_JUNIOR_2/phases/PHASE_02.md
3. Inspect the current code (`git status`, `git log --oneline -20`, the folders you will touch). Summarise the current state and your plan to the developer before editing. If a dependency is missing or differs from the plan, stop and report it.

## Current state expected
Dependencies complete: Phase 00 Approved (Setup and contracts, Junior 2). Verify this; do not assume it.

## Files to create or modify
- `supabase/migrations/0001..0006 (split as MIGRATION_PLAN says, with timestamps)`
- `supabase/tests/tenant_isolation.sql`
- `apps/api/certchain/{main,config,db,errors,logging}.py`
- `apps/api/tests/test_health.py`
- `apps/api/Dockerfile`

## Functional requirements
1. Split the two SQL files into the six migrations; do not change definitions without a senior.
2. Port tests/tenant_isolation.sql and extend per DATABASE_TESTING.md.
3. db.py: pool with statement_cache_size=0 and tenant_tx(principal) as in BACKEND_ARCHITECTURE.md.
4. errors.py: ApiError and handlers producing the ERROR_CONVENTIONS envelope.
5. Middleware: request id, access log with /verify/{token} redacted.
6. config.py refuses to start outside development with default secrets.
7. GET /healthz and /readyz.
8. Remove public from Data API exposed schemas.

## Technical requirements and contracts
- Libraries: FastAPI, asyncpg, pydantic-settings, pytest, Supabase CLI
- Request and response models: `apps/api/certchain/schemas.py`. Do not invent endpoints, fields or table columns.
- Errors: the envelope in `docs/plan/03_DATABASE_AND_API/ERROR_CONVENTIONS.md`.
- Endpoints in scope:
- none
- Database / migrations: 0001 to 0006 (see MIGRATION_PLAN.md)

## Security constraints
- Never expose, print or commit secrets; only `.env.example` with placeholders.
- Never bypass or weaken RLS, grants or tenant checks, and never use the Supabase service key in browser code.
- Never log tokens, API keys, names or e-mail addresses.
- Use synthetic data in tests.
- cross-tenant insert rejected; immutable tables reject update.

## Testing
- Unit: error envelope for validation, ApiError, unhandled
- Integration: tenant_tx isolation across two orgs with a real database
- Run the whole test suite before finishing. Report every failed, skipped or unverified test honestly, with output. List the manual checks (senior reviews every security definer function) for the developer; do not claim you did them.

## Acceptance criteria
- [ ] supabase db reset succeeds
- [ ] all SQL tests pass
- [ ] app_api with no tenant context sees zero rows
- [ ] anon and authenticated cannot select any table

## Working rules
- Inspect before editing. Do not rewrite unrelated modules or duplicate existing functionality.
- Follow the established architecture. Do not silently change a shared contract: propose the change and stop.
- Add tests with the code. Update documentation.
- Explain non-obvious choices: the developer is learning.

## Git
Branch `phase/02-database-and-backend-foundation`; small conventional commits; do not push to main or merge. Open or draft a pull request only when asked.

## Finish
Write `docs/handoffs/PHASE_02.md`, then report: Completed / Files changed / Tests run and results / Not verified / Contract or database changes / Known issues and blockers / Handoff notes for Phase 03 (Junior 2).
**Stop when this phase is complete. Do not start the next phase.**
