# Build prompt: Phase 06 - Event and template editor
Copy everything below the line into Claude Code or Antigravity, run from the root of the `certchain` repository.

---

## Project
CertChain is an API-first platform for issuing and verifying event certificates. Parts: FastAPI API and Python worker (`apps/api`), Next.js Studio and Verify (`apps/web`), Supabase Postgres/Auth/Storage (`supabase/`). The plan is in `docs/plan/`.

**Architecture in brief:** the browser never reads tables; the API and worker connect as `app_api` / `app_worker` and set `app.org_id` per transaction; RLS and composite foreign keys enforce tenancy; jobs live in Postgres with leases; PDFs are rendered with Playwright and stored privately; public verification uses a high-entropy token stored only as a hash.

## Your assignment
Phase 06 of 14, owned by Junior 1 (support: Junior 2). Event screens and a drag-and-resize editor that saves percentage layouts.

## Before writing code
1. Read these handoffs and confirm each dependency is merged:
- docs/handoffs/PHASE_04.md
- docs/handoffs/PHASE_05.md
2. Read:
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/CERTIFICATE_GENERATION.md`
- `docs/plan/03_DATABASE_AND_API/schemas.py`
- docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md
- docs/plan/05_JUNIOR_1/phases/PHASE_06.md
3. Inspect the current code (`git status`, `git log --oneline -20`, the folders you will touch). Summarise the current state and your plan to the developer before editing. If a dependency is missing or differs from the plan, stop and report it.

## Current state expected
Dependencies complete: Phase 04 Approved (Sign-in and organisation UI, Junior 1), Phase 05 Approved (Events, templates and render contract, Junior 2). Verify this; do not assume it.

## Files to create or modify
- `apps/web/src/app/(app)/events/{page,[id]/page}.tsx`
- `apps/web/src/app/(app)/templates/[id]/edit/page.tsx`
- `apps/web/src/features/editor/{Canvas,FieldBox,StylePanel}.tsx, geometry.ts`

## Functional requirements
1. Event list and form.
2. Upload background with signed URL and progress.
3. Add, move, resize fields; arrow keys nudge 0.1 percent.
4. Style panel: font, max size, weight, colour, alignment.
5. Preview with sample data including a very long name.
6. Save as new version; handle 409 by offering reload.
7. Warn on leaving with unsaved changes.

## Technical requirements and contracts
- Libraries: react-rnd or dnd-kit, TanStack Query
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
- no HTML injection from field values in preview.

## Testing
- Unit: geometry px to percent and back, clamping
- Integration: Playwright: upload, place, save, reload
- Run the whole test suite before finishing. Report every failed, skipped or unverified test honestly, with output. List the manual checks (laptop trackpad and keyboard only) for the developer; do not claim you did them.

## Acceptance criteria
- [ ] Reload shows identical positions at any window width
- [ ] Cannot save without recipient_name and qr_code
- [ ] Long sample name shrinks inside its box

## Working rules
- Inspect before editing. Do not rewrite unrelated modules or duplicate existing functionality.
- Follow the established architecture. Do not silently change a shared contract: propose the change and stop.
- Add tests with the code. Update documentation.
- Explain non-obvious choices: the developer is learning.

## Git
Branch `phase/06-event-and-template-editor`; small conventional commits; do not push to main or merge. Open or draft a pull request only when asked.

## Finish
Write `docs/handoffs/PHASE_06.md`, then report: Completed / Files changed / Tests run and results / Not verified / Contract or database changes / Known issues and blockers / Handoff notes for Phase 08 (Junior 1).
**Stop when this phase is complete. Do not start the next phase.**
