# Build prompt: Phase 11 - Verification, webhooks, e-mail and usage API
Copy everything below the line into Claude Code or Antigravity, run from the root of the `certchain` repository.

---

## Project
CertChain is an API-first platform for issuing and verifying event certificates. Parts: FastAPI API and Python worker (`apps/api`), Next.js Studio and Verify (`apps/web`), Supabase Postgres/Auth/Storage (`supabase/`). The plan is in `docs/plan/`.

**Architecture in brief:** the browser never reads tables; the API and worker connect as `app_api` / `app_worker` and set `app.org_id` per transaction; RLS and composite foreign keys enforce tenancy; jobs live in Postgres with leases; PDFs are rendered with Playwright and stored privately; public verification uses a high-entropy token stored only as a hash.

## Your assignment
Phase 11 of 14, owned by Junior 2 (support: Junior 1). Part A (P0): public verification with rate limiting. Part B (P1): signed webhooks, e-mail, usage.

## Before writing code
1. Read these handoffs and confirm each dependency is merged:
- docs/handoffs/PHASE_09.md
2. Read:
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/VERIFICATION_ARCHITECTURE.md`
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/WEBHOOK_ARCHITECTURE.md`
- `docs/plan/03_DATABASE_AND_API/API_SPECIFICATION.md`
- docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md
- docs/plan/06_JUNIOR_2/phases/PHASE_11.md
3. Inspect the current code (`git status`, `git log --oneline -20`, the folders you will touch). Summarise the current state and your plan to the developer before editing. If a dependency is missing or differs from the plan, stop and report it.

## Current state expected
Dependencies complete: Phase 09 Approved (Generation engine and certificate lifecycle, Junior 2). Verify this; do not assume it.

## Files to create or modify
- `apps/api/certchain/modules/verify/router.py`
- `apps/api/certchain/modules/webhooks/{router,service,repo,deliver}.py`
- `apps/api/certchain/providers/email.py`
- `apps/api/certchain/modules/usage/router.py`

## Functional requirements
1. Verify endpoint and limit using the real client address from the trusted proxy only.
2. Ship part A in its own pull request.
3. Outbox insert inside revoke, issue and job-complete transactions.
4. Delivery loop with signature, retries and SSRF checks.
5. E-mail job with server-built content and per-certificate status.
6. Usage endpoint from usage_records.

## Technical requirements and contracts
- Libraries: cryptography (AES-GCM), httpx, e-mail provider SDK
- Request and response models: `apps/api/certchain/schemas.py`. Do not invent endpoints, fields or table columns.
- Errors: the envelope in `docs/plan/03_DATABASE_AND_API/ERROR_CONVENTIONS.md`.
- Endpoints in scope:
- `GET /verify/{token}`: Public verification
- `POST /batches/{batch_id}/emails`: Queue certificate emails
- `GET /webhooks`: List webhooks
- `POST /webhooks`: Register webhook; secret shown once
- `DELETE /webhooks/{webhook_id}`: Remove webhook
- `GET /webhooks/{webhook_id}/deliveries`: Delivery attempts
- `GET /usage`: Issuance counts for a month
- Database / migrations: none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

## Security constraints
- Never expose, print or commit secrets; only `.env.example` with placeholders.
- Never bypass or weaken RLS, grants or tenant checks, and never use the Supabase service key in browser code.
- Never log tokens, API keys, names or e-mail addresses.
- Use synthetic data in tests.
- token enumeration, spoofed X-Forwarded-For, DNS rebinding case.

## Testing
- Unit: signature, backoff schedule, address blocklist
- Integration: revoke then delivery to a local fake receiver (test-only allow flag)
- Run the whole test suite before finishing. Report every failed, skipped or unverified test honestly, with output. List the manual checks (send one real e-mail to yourselves) for the developer; do not claim you did them.

## Acceptance criteria
- [ ] Token not found and malformed give the same 404
- [ ] 31st request in a minute gives 429
- [ ] Receiver sample script validates the signature
- [ ] Private-address webhook is refused

## Working rules
- Inspect before editing. Do not rewrite unrelated modules or duplicate existing functionality.
- Follow the established architecture. Do not silently change a shared contract: propose the change and stop.
- Add tests with the code. Update documentation.
- Explain non-obvious choices: the developer is learning.

## Git
Branch `phase/11-verification-webhooks-e-mail`; small conventional commits; do not push to main or merge. Open or draft a pull request only when asked.

## Finish
Write `docs/handoffs/PHASE_11.md`, then report: Completed / Files changed / Tests run and results / Not verified / Contract or database changes / Known issues and blockers / Handoff notes for Phase 12 (Junior 1); Phase 14 (Junior 1).
**Stop when this phase is complete. Do not start the next phase.**
