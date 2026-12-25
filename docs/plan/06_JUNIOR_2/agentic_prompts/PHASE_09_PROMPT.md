# Build prompt: Phase 09 - Generation engine and certificate lifecycle
Copy everything below the line into Claude Code or Antigravity, run from the root of the `certchain` repository.

---

## Project
CertChain is an API-first platform for issuing and verifying event certificates. Parts: FastAPI API and Python worker (`apps/api`), Next.js Studio and Verify (`apps/web`), Supabase Postgres/Auth/Storage (`supabase/`). The plan is in `docs/plan/`.

**Architecture in brief:** the browser never reads tables; the API and worker connect as `app_api` / `app_worker` and set `app.org_id` per transaction; RLS and composite foreign keys enforce tenancy; jobs live in Postgres with leases; PDFs are rendered with Playwright and stored privately; public verification uses a high-entropy token stored only as a hash.

## Your assignment
Phase 09 of 14, owned by Junior 2 (support: Junior 1). Worker, job leases, PDF and QR rendering, idempotent bulk issue, history, revoke, then reissue and export.

## Before writing code
1. Read these handoffs and confirm each dependency is merged:
- docs/handoffs/PHASE_07.md
2. Read:
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/CERTIFICATE_GENERATION.md`
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/BACKEND_ARCHITECTURE.md`
- `docs/plan/03_DATABASE_AND_API/EXAMPLE_QUERIES.md`
- `docs/plan/03_DATABASE_AND_API/ERROR_CONVENTIONS.md`
- docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md
- docs/plan/06_JUNIOR_2/phases/PHASE_09.md
3. Inspect the current code (`git status`, `git log --oneline -20`, the folders you will touch). Summarise the current state and your plan to the developer before editing. If a dependency is missing or differs from the plan, stop and report it.

## Current state expected
Dependencies complete: Phase 07 Approved (Ingestion and validation engine, Junior 2). Verify this; do not assume it.

## Files to create or modify
- `apps/api/certchain/worker/{main,jobs,generate,export}.py`
- `apps/api/certchain/rendering/{tokens,qr,html,pdf}.py, template.html.j2, fonts/`
- `apps/api/certchain/idempotency.py`
- `apps/api/certchain/modules/certificates/{router,service,repo}.py`

## Functional requirements
1. First slice: POST /certificates for one person, end to end.
2. idempotency.py: insert key row first, store response, compare request hash.
3. tokens: HMAC derivation, hash storage.
4. Render with network blocked; raise text_overflow and missing_font.
5. Claim, renew lease every 20 rows, honour cancel, record per-row failure.
6. Bulk endpoints, job status, retry, list and download.
7. Revoke (audit).
8. Last (P1): reissue and ZIP or combined-PDF export, streaming files to disk.
9. Measure 100 certificates: time and peak memory; write it in the handoff.

## Technical requirements and contracts
- Libraries: Playwright, Jinja2, qrcode, Pillow
- Request and response models: `apps/api/certchain/schemas.py`. Do not invent endpoints, fields or table columns.
- Errors: the envelope in `docs/plan/03_DATABASE_AND_API/ERROR_CONVENTIONS.md`.
- Endpoints in scope:
- `POST /batches/{batch_id}/generate`: Queue generation for an approved batch
- `POST /certificates/batch`: One-call bulk issue for integrations
- `POST /certificates`: Issue one certificate
- `GET /certificates`: Search history (q, batch_id, event_id, status, category, date range)
- `GET /certificates/{certificate_id}`: Certificate detail
- `GET /certificates/{certificate_id}/pdf`: Short-lived download URL
- `POST /certificates/{certificate_id}/revoke`: Revoke
- `POST /certificates/{certificate_id}/reissue`: Revoke and issue a corrected copy
- `POST /batches/{batch_id}/exports`: Queue ZIP or combined PDF
- `GET /jobs/{job_id}`: Progress (poll every 2 s, back off to 10 s)
- `POST /jobs/{job_id}/retry`: Retry only failed records
- `POST /jobs/{job_id}/cancel`: Cancel; issued certificates stay issued
- `GET /exports/{job_id}`: Signed URL for a finished export
- Database / migrations: none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

## Security constraints
- Never expose, print or commit secrets; only `.env.example` with placeholders.
- Never bypass or weaken RLS, grants or tenant checks, and never use the Supabase service key in browser code.
- Never log tokens, API keys, names or e-mail addresses.
- Use synthetic data in tests.
- name containing HTML/script stays text; renderer makes no network call; cross-tenant download.

## Testing
- Unit: token derivation, number format, fit failure, HTML escaping
- Integration: bulk 20 rows; crash and resume; retry failed
- Run the whole test suite before finishing. Report every failed, skipped or unverified test honestly, with output. List the manual checks (print one PDF and scan it with two phones) for the developer; do not claim you did them.

## Acceptance criteria
- [ ] Killing the worker mid-batch then restarting finishes with exactly one certificate per person
- [ ] Same Idempotency-Key twice creates one job
- [ ] One bad row does not fail the batch
- [ ] QR decodes to the expected URL

## Working rules
- Inspect before editing. Do not rewrite unrelated modules or duplicate existing functionality.
- Follow the established architecture. Do not silently change a shared contract: propose the change and stop.
- Add tests with the code. Update documentation.
- Explain non-obvious choices: the developer is learning.

## Git
Branch `phase/09-generation-engine-and-certificate`; small conventional commits; do not push to main or merge. Open or draft a pull request only when asked.

## Finish
Write `docs/handoffs/PHASE_09.md`, then report: Completed / Files changed / Tests run and results / Not verified / Contract or database changes / Known issues and blockers / Handoff notes for Phase 10 (Junior 1); Phase 11 (Junior 2); Phase 13 (Junior 2).
**Stop when this phase is complete. Do not start the next phase.**
