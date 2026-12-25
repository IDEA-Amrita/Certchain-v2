# Build prompt: Phase 07 - Ingestion and validation engine
Copy everything below the line into Claude Code or Antigravity, run from the root of the `certchain` repository.

---

## Project
CertChain is an API-first platform for issuing and verifying event certificates. Parts: FastAPI API and Python worker (`apps/api`), Next.js Studio and Verify (`apps/web`), Supabase Postgres/Auth/Storage (`supabase/`). The plan is in `docs/plan/`.

**Architecture in brief:** the browser never reads tables; the API and worker connect as `app_api` / `app_worker` and set `app.org_id` per transaction; RLS and composite foreign keys enforce tenancy; jobs live in Postgres with leases; PDFs are rendered with Playwright and stored privately; public verification uses a high-entropy token stored only as a hash.

## Your assignment
Phase 07 of 14, owned by Junior 2 (support: Junior 1). Batches, participant import, deterministic validation, duplicate detection, mapping and approval.

## Before writing code
1. Read these handoffs and confirm each dependency is merged:
- docs/handoffs/PHASE_05.md
2. Read:
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/BACKEND_ARCHITECTURE.md`
- `docs/plan/03_DATABASE_AND_API/API_SPECIFICATION.md`
- docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md
- docs/plan/06_JUNIOR_2/phases/PHASE_07.md
3. Inspect the current code (`git status`, `git log --oneline -20`, the folders you will touch). Summarise the current state and your plan to the developer before editing. If a dependency is missing or differs from the plan, stop and report it.

## Current state expected
Dependencies complete: Phase 05 Approved (Events, templates and render contract, Junior 2). Verify this; do not assume it.

## Files to create or modify
- `apps/api/certchain/ingestion/{normalise,validate,duplicates,parse_file}.py`
- `apps/api/certchain/modules/batches/{router,service,repo}.py`
- `apps/api/tests/fixtures/*.csv, *.xlsx (synthetic names only)`

## Functional requirements
1. validate_rows(rows, mapping) -> list[RowResult] as a pure function using the table in BACKEND_ARCHITECTURE.md.
2. Upsert by (batch_id, external_id).
3. State machine: draft to review to approved; any edit returns to review.
4. Approve refuses invalid rows or unmapped categories.
5. parse_file for scripts: utf-8-sig, quoted commas, first sheet only, 1000 row and 5 MB caps.

## Technical requirements and contracts
- Libraries: pandas, openpyxl, Pydantic
- Request and response models: `apps/api/certchain/schemas.py`. Do not invent endpoints, fields or table columns.
- Errors: the envelope in `docs/plan/03_DATABASE_AND_API/ERROR_CONVENTIONS.md`.
- Endpoints in scope:
- `POST /batches`: Create batch
- `GET /batches`: List batches (event_id, status filters)
- `GET /batches/{batch_id}`: Batch with counts
- `POST /batches/{batch_id}/participants`: Import rows (upsert by external_id)
- `GET /batches/{batch_id}/participants`: Rows with issues (status filter)
- `PATCH /participants/{participant_id}`: Correct or exclude a row
- `POST /batches/{batch_id}/validate`: Re-run validation and duplicate detection
- `PUT /batches/{batch_id}/templates`: Map categories to template versions
- `POST /batches/{batch_id}/approve`: Human approval of the clean data set
- Database / migrations: none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

## Security constraints
- Never expose, print or commit secrets; only `.env.example` with placeholders.
- Never bypass or weaken RLS, grants or tenant checks, and never use the Supabase service key in browser code.
- Never log tokens, API keys, names or e-mail addresses.
- Use synthetic data in tests.
- oversized and malformed XLSX; other-org batch id.

## Testing
- Unit: every rule, Indic names, quoted commas, BOM
- Integration: import, fix, approve
- Run the whole test suite before finishing. Report every failed, skipped or unverified test honestly, with output. List the manual checks (organiser-style messy spreadsheet) for the developer; do not claim you did them.

## Acceptance criteria
- [ ] Re-import does not duplicate rows
- [ ] Official values are never auto-changed beyond trim and NFC
- [ ] 1001 rows gives 413 or 422

## Working rules
- Inspect before editing. Do not rewrite unrelated modules or duplicate existing functionality.
- Follow the established architecture. Do not silently change a shared contract: propose the change and stop.
- Add tests with the code. Update documentation.
- Explain non-obvious choices: the developer is learning.

## Git
Branch `phase/07-ingestion-and-validation-engine`; small conventional commits; do not push to main or merge. Open or draft a pull request only when asked.

## Finish
Write `docs/handoffs/PHASE_07.md`, then report: Completed / Files changed / Tests run and results / Not verified / Contract or database changes / Known issues and blockers / Handoff notes for Phase 08 (Junior 1); Phase 09 (Junior 2).
**Stop when this phase is complete. Do not start the next phase.**
