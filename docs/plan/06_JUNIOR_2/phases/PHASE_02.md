# Phase 02: Database and backend foundation

> **Starter repo:** supabase/migrations already holds the schema, security and storage SQL (3 files instead of 7), and the isolation test. Do not split or recreate them; verify on Supabase and build the API parts.

| | |
|---|---|
| Owner | Junior 2 |
| Support | Junior 1 |
| Depends on | Phase 00 Approved (Setup and contracts, Junior 2) |
| Duration (estimate) | 1.5 weeks |
| Complexity | High |
| Unblocks | Phase 03 (Junior 2) |

## Objective
Migrations, RLS, SQL tests and a FastAPI skeleton with tenant transaction, error envelope and request ids.

## Learn first
**Concepts:** Postgres roles, RLS, security definer, transactions, composite foreign keys

**Libraries:** FastAPI, asyncpg, pydantic-settings, pytest, Supabase CLI

**Documentation**
- [Supabase row level security](https://supabase.com/docs/guides/database/postgres/row-level-security)
- [PostgreSQL row security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)
- [FastAPI](https://fastapi.tiangolo.com/)
- [PostgreSQL CREATE FUNCTION (security definer)](https://www.postgresql.org/docs/current/sql-createfunction.html)

**CertChain documents**
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/DATABASE_ARCHITECTURE.md`
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/AUTHENTICATION_AND_RLS.md`
- `docs/plan/03_DATABASE_AND_API/MIGRATION_PLAN.md`
- `docs/plan/03_DATABASE_AND_API/DATABASE_SCHEMA.sql`
- `docs/plan/03_DATABASE_AND_API/RLS_POLICIES.sql`
- `docs/plan/03_DATABASE_AND_API/DATABASE_TESTING.md`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `supabase/migrations/0001..0006 (split as MIGRATION_PLAN says, with timestamps)`
- `supabase/tests/tenant_isolation.sql`
- `apps/api/certchain/{main,config,db,errors,logging}.py`
- `apps/api/tests/test_health.py`
- `apps/api/Dockerfile`

**Endpoints**
- none in this phase

**Migrations:** 0001 to 0006 (see MIGRATION_PLAN.md)

**Steps**
1. Split the two SQL files into the six migrations; do not change definitions without a senior.
2. Port tests/tenant_isolation.sql and extend per DATABASE_TESTING.md.
3. db.py: pool with statement_cache_size=0 and tenant_tx(principal) as in BACKEND_ARCHITECTURE.md.
4. errors.py: ApiError and handlers producing the ERROR_CONVENTIONS envelope.
5. Middleware: request id, access log with /verify/{token} redacted.
6. config.py refuses to start outside development with default secrets.
7. GET /healthz and /readyz.
8. Remove public from Data API exposed schemas.

## Deliverables
- Migrations apply from empty
- SQL tests in CI
- API skeleton container

## Acceptance criteria
- [ ] supabase db reset succeeds
- [ ] all SQL tests pass
- [ ] app_api with no tenant context sees zero rows
- [ ] anon and authenticated cannot select any table

## Testing
| Kind | What |
|---|---|
| Unit | error envelope for validation, ApiError, unhandled |
| Integration | tenant_tx isolation across two orgs with a real database |
| Security | cross-tenant insert rejected; immutable tables reject update |
| Manual | senior reviews every security definer function |

## Git
- Branch: `phase/02-database-and-backend-foundation`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_02.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_02.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for Phase 03 (Junior 2).
The next owner starts only after the pull request is merged and the tracker says Approved.
