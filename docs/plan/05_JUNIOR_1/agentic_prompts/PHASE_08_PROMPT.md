# Build prompt: Phase 08 - Import and approval UI
Copy everything below the line into Claude Code or Antigravity, run from the root of the `certchain` repository.

---

## Project
CertChain is an API-first platform for issuing and verifying event certificates. Parts: FastAPI API and Python worker (`apps/api`), Next.js Studio and Verify (`apps/web`), Supabase Postgres/Auth/Storage (`supabase/`). The plan is in `docs/plan/`.

**Architecture in brief:** the browser never reads tables; the API and worker connect as `app_api` / `app_worker` and set `app.org_id` per transaction; RLS and composite foreign keys enforce tenancy; jobs live in Postgres with leases; PDFs are rendered with Playwright and stored privately; public verification uses a high-entropy token stored only as a hash.

## Your assignment
Phase 08 of 14, owned by Junior 1 (support: Junior 2). File upload, column mapping, error table, inline fixes, category mapping and approval.

## Before writing code
1. Read these handoffs and confirm each dependency is merged:
- docs/handoffs/PHASE_06.md
- docs/handoffs/PHASE_07.md
2. Read:
- `docs/plan/03_DATABASE_AND_API/API_SPECIFICATION.md`
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/diagrams/05_participant_import.md`
- docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md
- docs/plan/05_JUNIOR_1/phases/PHASE_08.md
3. Inspect the current code (`git status`, `git log --oneline -20`, the folders you will touch). Summarise the current state and your plan to the developer before editing. If a dependency is missing or differs from the plan, stop and report it.

## Current state expected
Dependencies complete: Phase 06 Approved (Event and template editor, Junior 1), Phase 07 Approved (Ingestion and validation engine, Junior 2). Verify this; do not assume it.

## Files to create or modify
- `apps/web/src/app/(app)/batches/{page,[id]/page}.tsx`
- `apps/web/src/features/import/{FileDrop,ColumnMapper,RowTable,MappingStep,ApproveStep}.tsx`

## Functional requirements
1. Parse CSV/XLSX in the browser; never split on commas by hand.
2. Auto-detect columns, let the user override; generate external_id from a chosen column or a stable hash of e-mail+name+category.
3. Send JSON; show counts and filterable issues.
4. Inline edit and exclude.
5. Map categories to template versions; approve with a summary dialog.

## Technical requirements and contracts
- Libraries: PapaParse, read-excel-file, TanStack Table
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
- cell content rendered as text only.

## Testing
- Unit: column detection, external_id stability
- Integration: Playwright: import fixture, fix, approve
- Run the whole test suite before finishing. Report every failed, skipped or unverified test honestly, with output. List the manual checks (500-row file stays responsive) for the developer; do not claim you did them.

## Acceptance criteria
- [ ] Errors point to the spreadsheet row number
- [ ] Approve is disabled while invalid rows remain
- [ ] Refresh keeps progress (server state)

## Working rules
- Inspect before editing. Do not rewrite unrelated modules or duplicate existing functionality.
- Follow the established architecture. Do not silently change a shared contract: propose the change and stop.
- Add tests with the code. Update documentation.
- Explain non-obvious choices: the developer is learning.

## Git
Branch `phase/08-import-and-approval-ui`; small conventional commits; do not push to main or merge. Open or draft a pull request only when asked.

## Finish
Write `docs/handoffs/PHASE_08.md`, then report: Completed / Files changed / Tests run and results / Not verified / Contract or database changes / Known issues and blockers / Handoff notes for Phase 10 (Junior 1).
**Stop when this phase is complete. Do not start the next phase.**
