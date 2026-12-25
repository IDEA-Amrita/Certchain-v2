# Build prompt: Phase 05 - Events, templates and render contract
Copy everything below the line into Claude Code or Antigravity, run from the root of the `certchain` repository.

---

## Project
CertChain is an API-first platform for issuing and verifying event certificates. Parts: FastAPI API and Python worker (`apps/api`), Next.js Studio and Verify (`apps/web`), Supabase Postgres/Auth/Storage (`supabase/`). The plan is in `docs/plan/`.

**Architecture in brief:** the browser never reads tables; the API and worker connect as `app_api` / `app_worker` and set `app.org_id` per transaction; RLS and composite foreign keys enforce tenancy; jobs live in Postgres with leases; PDFs are rendered with Playwright and stored privately; public verification uses a high-entropy token stored only as a hash.

## Your assignment
Phase 05 of 14, owned by Junior 2 (support: Junior 1). Event and template APIs, private storage uploads, immutable versions, and the shared layout contract.

## Before writing code
1. Read these handoffs and confirm each dependency is merged:
- docs/handoffs/PHASE_03.md
2. Read:
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/CERTIFICATE_GENERATION.md`
- `docs/plan/03_DATABASE_AND_API/schemas.py`
- docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md
- docs/plan/06_JUNIOR_2/phases/PHASE_05.md
3. Inspect the current code (`git status`, `git log --oneline -20`, the folders you will touch). Summarise the current state and your plan to the developer before editing. If a dependency is missing or differs from the plan, stop and report it.

## Current state expected
Dependencies complete: Phase 03 Approved (Auth API and tenant security, Junior 2). Verify this; do not assume it.

## Files to create or modify
- `supabase/migrations/0007_storage.sql`
- `apps/api/certchain/modules/{events,templates}/{router,service,repo}.py`
- `apps/api/certchain/providers/storage.py (Storage interface + SupabaseStorage + FakeStorage)`
- `packages/api-client/layout.fixtures.json`

## Functional requirements
1. Create private buckets.
2. Upload URL restricted to <org_id>/<uuid>.
3. On version save: download header, verify real type and size, store width and height, require base_version = current_version else 409.
4. Publish 3 layout fixtures for the editor and renderer.

## Technical requirements and contracts
- Libraries: Supabase Storage (supabase-py or HTTP), Pillow (image size check)
- Request and response models: `apps/api/certchain/schemas.py`. Do not invent endpoints, fields or table columns.
- Errors: the envelope in `docs/plan/03_DATABASE_AND_API/ERROR_CONVENTIONS.md`.
- Endpoints in scope:
- `GET /events`: List events (cursor, status filter)
- `POST /events`: Create event
- `GET /events/{event_id}`: Read event
- `PATCH /events/{event_id}`: Update or archive event
- `POST /uploads/template-background`: Get a signed upload URL
- `GET /templates`: List templates
- `POST /templates`: Create template shell
- `GET /templates/{template_id}`: Template with latest version
- `POST /templates/{template_id}/versions`: Save layout as a new immutable version
- `GET /templates/{template_id}/versions`: Version history
- `DELETE /templates/{template_id}`: Archive template
- Database / migrations: 0007_storage.sql

## Security constraints
- Never expose, print or commit secrets; only `.env.example` with placeholders.
- Never bypass or weaken RLS, grants or tenant checks, and never use the Supabase service key in browser code.
- Never log tokens, API keys, names or e-mail addresses.
- Use synthetic data in tests.
- cross-tenant template and storage path attempts.

## Testing
- Unit: Layout validation: out of page, duplicate key, missing qr_code
- Integration: upload, save v1, save v2, stale base_version 409
- Run the whole test suite before finishing. Report every failed, skipped or unverified test honestly, with output. List the manual checks (bucket object is not reachable without a signed URL) for the developer; do not claim you did them.

## Acceptance criteria
- [ ] A version can never be updated
- [ ] Path of another organisation is rejected
- [ ] A renamed non-image is rejected

## Working rules
- Inspect before editing. Do not rewrite unrelated modules or duplicate existing functionality.
- Follow the established architecture. Do not silently change a shared contract: propose the change and stop.
- Add tests with the code. Update documentation.
- Explain non-obvious choices: the developer is learning.

## Git
Branch `phase/05-events-templates-and-render`; small conventional commits; do not push to main or merge. Open or draft a pull request only when asked.

## Finish
Write `docs/handoffs/PHASE_05.md`, then report: Completed / Files changed / Tests run and results / Not verified / Contract or database changes / Known issues and blockers / Handoff notes for Phase 06 (Junior 1); Phase 07 (Junior 2).
**Stop when this phase is complete. Do not start the next phase.**
