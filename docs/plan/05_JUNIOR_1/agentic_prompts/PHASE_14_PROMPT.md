# Build prompt: Phase 14 - Integration, hardening and pilot release
Copy everything below the line into Claude Code or Antigravity, run from the root of the `certchain` repository.

---

## Project
CertChain is an API-first platform for issuing and verifying event certificates. Parts: FastAPI API and Python worker (`apps/api`), Next.js Studio and Verify (`apps/web`), Supabase Postgres/Auth/Storage (`supabase/`). The plan is in `docs/plan/`.

**Architecture in brief:** the browser never reads tables; the API and worker connect as `app_api` / `app_worker` and set `app.org_id` per transaction; RLS and composite foreign keys enforce tenancy; jobs live in Postgres with leases; PDFs are rendered with Playwright and stored privately; public verification uses a high-entropy token stored only as a hash.

## Your assignment
Phase 14 of 14, owned by Junior 1 (support: Junior 2 (equal share), Senior). End-to-end tests, security checklist, staging deployment, backup rehearsal and a pilot.

## Before writing code
1. Read these handoffs and confirm each dependency is merged:
- docs/handoffs/PHASE_10.md
- docs/handoffs/PHASE_11.md
- docs/handoffs/PHASE_12.md
2. Read:
- `docs/plan/04_MASTER_EXECUTION_PLAN/TESTING_STRATEGY.md`
- `docs/plan/04_MASTER_EXECUTION_PLAN/SECURITY_CHECKLIST.md`
- `docs/plan/04_MASTER_EXECUTION_PLAN/DEFINITION_OF_DONE.md`
- `docs/plan/09_PROJECT_SETUP/ENVIRONMENT_VARIABLES.md`
- docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md
- docs/plan/05_JUNIOR_1/phases/PHASE_14.md
3. Inspect the current code (`git status`, `git log --oneline -20`, the folders you will touch). Summarise the current state and your plan to the developer before editing. If a dependency is missing or differs from the plan, stop and report it.

## Current state expected
Dependencies complete: Phase 10 Approved (Generation dashboard and history, Junior 1), Phase 11 Approved (Verification, webhooks, e-mail and usage API, Junior 2), Phase 12 Approved (Verify frontend and final UI, Junior 1). Verify this; do not assume it.

## Files to create or modify
- `e2e/*.spec.ts`
- `docs/runbook.md`
- `docs/handoffs/PHASE_14.md`
- `deployment configuration files`

## Functional requirements
1. E2E: sign up to verify to revoke; API key bulk path.
2. Walk the security checklist with a senior.
3. Deploy staging; separate keys from production.
4. Restore a database backup into a scratch project.
5. Load test 1,000-recipient batch and verify endpoint.
6. Pilot with one real event using consented data.

## Technical requirements and contracts
- Libraries: Playwright, k6 or a small script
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
- checklist complete.

## Testing
- Unit: regression suite green
- Integration: full journeys
- Run the whole test suite before finishing. Report every failed, skipped or unverified test honestly, with output. List the manual checks (pilot organiser uses it unaided) for the developer; do not claim you did them.

## Acceptance criteria
- [ ] All E2E tests pass on staging
- [ ] No open critical or high issue
- [ ] Restore rehearsal succeeded
- [ ] Senior signs off

## Working rules
- Inspect before editing. Do not rewrite unrelated modules or duplicate existing functionality.
- Follow the established architecture. Do not silently change a shared contract: propose the change and stop.
- Add tests with the code. Update documentation.
- Explain non-obvious choices: the developer is learning.

## Git
Branch `phase/14-integration-hardening-and-pilot`; small conventional commits; do not push to main or merge. Open or draft a pull request only when asked.

## Finish
Write `docs/handoffs/PHASE_14.md`, then report: Completed / Files changed / Tests run and results / Not verified / Contract or database changes / Known issues and blockers / Handoff notes for release.
**Stop when this phase is complete. Do not start the next phase.**
