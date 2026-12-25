# Build prompt: Phase 10 - Generation dashboard and history
Copy everything below the line into Claude Code or Antigravity, run from the root of the `certchain` repository.

---

## Project
CertChain is an API-first platform for issuing and verifying event certificates. Parts: FastAPI API and Python worker (`apps/api`), Next.js Studio and Verify (`apps/web`), Supabase Postgres/Auth/Storage (`supabase/`). The plan is in `docs/plan/`.

**Architecture in brief:** the browser never reads tables; the API and worker connect as `app_api` / `app_worker` and set `app.org_id` per transaction; RLS and composite foreign keys enforce tenancy; jobs live in Postgres with leases; PDFs are rendered with Playwright and stored privately; public verification uses a high-entropy token stored only as a hash.

## Your assignment
Phase 10 of 14, owned by Junior 1 (support: Junior 2). Generate, watch progress, retry, search history, download, revoke and reissue.

## Before writing code
1. Read these handoffs and confirm each dependency is merged:
- docs/handoffs/PHASE_08.md
- docs/handoffs/PHASE_09.md
2. Read:
- `docs/plan/03_DATABASE_AND_API/API_SPECIFICATION.md`
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/diagrams/03_dashboard_generation.md`
- docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md
- docs/plan/05_JUNIOR_1/phases/PHASE_10.md
3. Inspect the current code (`git status`, `git log --oneline -20`, the folders you will touch). Summarise the current state and your plan to the developer before editing. If a dependency is missing or differs from the plan, stop and report it.

## Current state expected
Dependencies complete: Phase 08 Approved (Import and approval UI, Junior 1), Phase 09 Approved (Generation engine and certificate lifecycle, Junior 2). Verify this; do not assume it.

## Files to create or modify
- `apps/web/src/features/generation/{GenerateButton,JobProgress}.tsx`
- `apps/web/src/app/(app)/certificates/{page,[id]/page}.tsx`
- `apps/web/src/features/certificates/{Filters,Table,RevokeDialog,ReissueDialog}.tsx`

## Functional requirements
1. Generate with a fresh Idempotency-Key kept until the response arrives.
2. Poll jobs: 2 s backing off to 10 s; stop at a final state.
3. Show failures with codes and a retry button.
4. Filters in the URL (no personal data in the query beyond the search term).
5. Revoke requires typing a reason and confirming.

## Technical requirements and contracts
- Libraries: TanStack Query, TanStack Table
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
- signed URLs not persisted.

## Testing
- Unit: backoff and final-state logic
- Integration: Playwright: generate 5, download, revoke
- Run the whole test suite before finishing. Report every failed, skipped or unverified test honestly, with output. List the manual checks (slow network) for the developer; do not claim you did them.

## Acceptance criteria
- [ ] Reload during a job resumes progress
- [ ] Double click creates one job
- [ ] Revoked rows are clearly marked

## Working rules
- Inspect before editing. Do not rewrite unrelated modules or duplicate existing functionality.
- Follow the established architecture. Do not silently change a shared contract: propose the change and stop.
- Add tests with the code. Update documentation.
- Explain non-obvious choices: the developer is learning.

## Git
Branch `phase/10-generation-dashboard-and-history`; small conventional commits; do not push to main or merge. Open or draft a pull request only when asked.

## Finish
Write `docs/handoffs/PHASE_10.md`, then report: Completed / Files changed / Tests run and results / Not verified / Contract or database changes / Known issues and blockers / Handoff notes for Phase 12 (Junior 1); Phase 14 (Junior 1).
**Stop when this phase is complete. Do not start the next phase.**
