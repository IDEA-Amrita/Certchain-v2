# Build prompt: Phase 03 - Auth API and tenant security
Copy everything below the line into Claude Code or Antigravity, run from the root of the `certchain` repository.

---

## Project
CertChain is an API-first platform for issuing and verifying event certificates. Parts: FastAPI API and Python worker (`apps/api`), Next.js Studio and Verify (`apps/web`), Supabase Postgres/Auth/Storage (`supabase/`). The plan is in `docs/plan/`.

**Architecture in brief:** the browser never reads tables; the API and worker connect as `app_api` / `app_worker` and set `app.org_id` per transaction; RLS and composite foreign keys enforce tenancy; jobs live in Postgres with leases; PDFs are rendered with Playwright and stored privately; public verification uses a high-entropy token stored only as a hash.

## Your assignment
Phase 03 of 14, owned by Junior 2 (support: Junior 1). JWT and API key authentication, roles and scopes, organisations, members, invitations, keys, audit log.

## Before writing code
1. Read these handoffs and confirm each dependency is merged:
- docs/handoffs/PHASE_02.md
2. Read:
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/AUTHENTICATION_AND_RLS.md`
- `docs/plan/03_DATABASE_AND_API/API_SPECIFICATION.md`
- docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md
- docs/plan/06_JUNIOR_2/phases/PHASE_03.md
3. Inspect the current code (`git status`, `git log --oneline -20`, the folders you will touch). Summarise the current state and your plan to the developer before editing. If a dependency is missing or differs from the plan, stop and report it.

## Current state expected
Dependencies complete: Phase 02 Approved (Database and backend foundation, Junior 2). Verify this; do not assume it.

## Files to create or modify
- `apps/api/certchain/auth.py (verify_jwt, verify_api_key, Principal, require_role, require_scope)`
- `apps/api/certchain/modules/orgs/{router,service,repo}.py`
- `apps/api/certchain/modules/keys/{router,service,repo}.py`
- `apps/api/certchain/audit.py (record())`
- `apps/api/tests/test_authz_matrix.py`

## Functional requirements
1. Verify JWT against JWKS with issuer, audience and expiry; cache keys and refetch on unknown kid.
2. Resolve API keys with app.resolve_api_key(sha256(key)).
3. Principal{kind,user_id,org_id,role,scopes}; X-Org-Id checked with app.membership_role.
4. Implement the endpoints below.
5. Write audit rows for member, key and organisation changes.
6. Table-driven test: every route x every role x other organisation.

## Technical requirements and contracts
- Libraries: PyJWT (with crypto), slowapi or a small limiter, pytest
- Request and response models: `apps/api/certchain/schemas.py`. Do not invent endpoints, fields or table columns.
- Errors: the envelope in `docs/plan/03_DATABASE_AND_API/ERROR_CONVENTIONS.md`.
- Endpoints in scope:
- `GET /me`: Who am I, my organisations or key scopes
- `GET /organisations`: List my organisations
- `POST /organisations`: Create organisation; caller becomes owner
- `PATCH /organisations/{org_id}`: Update name and disclosure setting
- `GET /members`: List members
- `POST /invitations`: Invite a member; returns a one-time link
- `POST /invitations/accept`: Accept an invite
- `PATCH /members/{user_id}`: Change role
- `DELETE /members/{user_id}`: Remove member or leave
- `GET /api-keys`: List keys (never the secret)
- `POST /api-keys`: Create key; secret shown once
- `DELETE /api-keys/{key_id}`: Revoke a key
- Database / migrations: none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

## Security constraints
- Never expose, print or commit secrets; only `.env.example` with placeholders.
- Never bypass or weaken RLS, grants or tenant checks, and never use the Supabase service key in browser code.
- Never log tokens, API keys, names or e-mail addresses.
- Use synthetic data in tests.
- expired, wrong-audience, wrong-signature and alg=none tokens rejected; authz matrix.

## Testing
- Unit: role ordering, scope checks, key generation
- Integration: invite and accept; key lifecycle
- Run the whole test suite before finishing. Report every failed, skipped or unverified test honestly, with output. List the manual checks (curl with a revoked key) for the developer; do not claim you did them.

## Acceptance criteria
- [ ] wrong org id gives 403 or 404 without leaking existence
- [ ] revoked or expired key gives 401
- [ ] key secret appears once and is never stored or logged
- [ ] last owner cannot be removed

## Working rules
- Inspect before editing. Do not rewrite unrelated modules or duplicate existing functionality.
- Follow the established architecture. Do not silently change a shared contract: propose the change and stop.
- Add tests with the code. Update documentation.
- Explain non-obvious choices: the developer is learning.

## Git
Branch `phase/03-auth-api-and-tenant`; small conventional commits; do not push to main or merge. Open or draft a pull request only when asked.

## Finish
Write `docs/handoffs/PHASE_03.md`, then report: Completed / Files changed / Tests run and results / Not verified / Contract or database changes / Known issues and blockers / Handoff notes for Phase 04 (Junior 1); Phase 05 (Junior 2).
**Stop when this phase is complete. Do not start the next phase.**
