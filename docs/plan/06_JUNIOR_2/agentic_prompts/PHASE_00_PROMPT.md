# Build prompt: Phase 00 - Setup and contracts

> **Starter repo:** the repo layout, supabase init, schemas.py, .env.example, .gitignore and CI already exist. Verify them, then do the spikes and the handoff.
Copy everything below the line into Claude Code or Antigravity, run from the root of the `certchain` repository.

---

## Project
CertChain is an API-first platform for issuing and verifying event certificates. Parts: FastAPI API and Python worker (`apps/api`), Next.js Studio and Verify (`apps/web`), Supabase Postgres/Auth/Storage (`supabase/`). The plan is in `docs/plan/`.

**Architecture in brief:** the browser never reads tables; the API and worker connect as `app_api` / `app_worker` and set `app.org_id` per transaction; RLS and composite foreign keys enforce tenancy; jobs live in Postgres with leases; PDFs are rendered with Playwright and stored privately; public verification uses a high-entropy token stored only as a hash.

## Your assignment
Phase 00 of 14, owned by Junior 2 (support: Junior 1 (co-works every step), Senior). Create the certchain repository, local environment, CI skeleton and copy the agreed contracts in, so later phases never guess.

## Before writing code
1. Read these handoffs and confirm each dependency is merged:
- none (first phase)
2. Read:
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/SYSTEM_ARCHITECTURE.md`
- `docs/plan/09_PROJECT_SETUP/INITIAL_SETUP.md`
- `docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md`
- docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md
- docs/plan/06_JUNIOR_2/phases/PHASE_00.md
3. Inspect the current code (`git status`, `git log --oneline -20`, the folders you will touch). Summarise the current state and your plan to the developer before editing. If a dependency is missing or differs from the plan, stop and report it.

## Current state expected
Empty repository.

## Files to create or modify
- `apps/api/pyproject.toml`
- `apps/api/certchain/__init__.py`
- `apps/api/certchain/schemas.py (copy of docs/plan/03_DATABASE_AND_API/schemas.py)`
- `apps/web/ (empty Next.js app is created in Phase 1)`
- `supabase/config.toml`
- `.github/workflows/api.yml`
- `.env.example`
- `.gitignore`
- `docs/plan/ (this package)`
- `docs/handoffs/`

## Functional requirements
1. Create the repository; protect main (PR + 1 review + CI).
2. Copy this plan into docs/plan/.
3. Run supabase init and supabase start; record versions in README.
4. Add schemas.py and a test that imports it and validates the Layout example.
5. Add CI: ruff, pytest, gitleaks.
6. Spike 1: on a real Supabase dev project create a throwaway login role and connect through the transaction pooler with asyncpg (statement_cache_size=0); confirm set_config(..., true) is visible inside one transaction and gone after it. Delete the role afterwards.
7. Spike 2: confirm the project uses asymmetric JWT signing keys and fetch its JWKS.
8. Spike 3: render a one-page PDF with Playwright in the intended container image; record memory use.
9. Senior walks through the decision log and marks each row decided.

## Technical requirements and contracts
- Libraries: uv, pnpm, Supabase CLI, ruff, pytest, GitHub Actions
- Request and response models: `apps/api/certchain/schemas.py`. Do not invent endpoints, fields or table columns.
- Errors: the envelope in `docs/plan/03_DATABASE_AND_API/ERROR_CONVENTIONS.md`.
- Endpoints in scope:
- none
- Database / migrations: none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

## Security constraints
- Never expose, print or commit secrets; only `.env.example` with placeholders.
- Never bypass or weaken RLS, grants or tenant checks, and never use the Supabase service key in browser code.
- Never log tokens, API keys, names or e-mail addresses.
- Use synthetic data in tests.
- gitleaks in CI.

## Testing
- Unit: schemas import and Layout validation
- Integration: supabase start works on both laptops
- Run the whole test suite before finishing. Report every failed, skipped or unverified test honestly, with output. List the manual checks (other junior sets up from README only) for the developer; do not claim you did them.

## Acceptance criteria
- [ ] A fresh clone follows README and runs tests
- [ ] All three spikes have a written yes/no result
- [ ] No secret in git history (gitleaks passes)

## Working rules
- Inspect before editing. Do not rewrite unrelated modules or duplicate existing functionality.
- Follow the established architecture. Do not silently change a shared contract: propose the change and stop.
- Add tests with the code. Update documentation.
- Explain non-obvious choices: the developer is learning.

## Git
Branch `phase/00-setup-and-contracts`; small conventional commits; do not push to main or merge. Open or draft a pull request only when asked.

## Finish
Write `docs/handoffs/PHASE_00.md`, then report: Completed / Files changed / Tests run and results / Not verified / Contract or database changes / Known issues and blockers / Handoff notes for Phase 01 (Junior 1); Phase 02 (Junior 2).
**Stop when this phase is complete. Do not start the next phase.**
