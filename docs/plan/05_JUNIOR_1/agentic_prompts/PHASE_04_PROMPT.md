# Build prompt: Phase 04 - Sign-in and organisation UI
Copy everything below the line into Claude Code or Antigravity, run from the root of the `certchain` repository.

---

## Project
CertChain is an API-first platform for issuing and verifying event certificates. Parts: FastAPI API and Python worker (`apps/api`), Next.js Studio and Verify (`apps/web`), Supabase Postgres/Auth/Storage (`supabase/`). The plan is in `docs/plan/`.

**Architecture in brief:** the browser never reads tables; the API and worker connect as `app_api` / `app_worker` and set `app.org_id` per transaction; RLS and composite foreign keys enforce tenancy; jobs live in Postgres with leases; PDFs are rendered with Playwright and stored privately; public verification uses a high-entropy token stored only as a hash.

## Your assignment
Phase 04 of 14, owned by Junior 1 (support: Junior 2). Sign up, sign in, onboarding, organisation switcher, members, invitations and API keys on the real API.

## Before writing code
1. Read these handoffs and confirm each dependency is merged:
- docs/handoffs/PHASE_01.md
- docs/handoffs/PHASE_03.md
2. Read:
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/FRONTEND_ARCHITECTURE.md`
- `docs/plan/03_DATABASE_AND_API/API_SPECIFICATION.md`
- docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md
- docs/plan/05_JUNIOR_1/phases/PHASE_04.md
3. Inspect the current code (`git status`, `git log --oneline -20`, the folders you will touch). Summarise the current state and your plan to the developer before editing. If a dependency is missing or differs from the plan, stop and report it.

## Current state expected
Dependencies complete: Phase 01 Approved (Frontend foundation, Junior 1), Phase 03 Approved (Auth API and tenant security, Junior 2). Verify this; do not assume it.

## Files to create or modify
- `apps/web/src/app/{login,signup,reset-password,onboarding,invite}/page.tsx`
- `apps/web/src/app/(app)/settings/{organisation,members,api-keys}/page.tsx`
- `apps/web/src/features/auth/, features/org/`
- `apps/web/src/middleware.ts (session refresh)`

## Functional requirements
1. Generate types from openapi.json; remove matching mocks.
2. Sign-up, sign-in, reset with Supabase Auth.
3. Onboarding creates the first organisation.
4. Organisation switcher sets X-Org-Id.
5. Key creation dialog shows the key once with copy and a warning.
6. Hide actions the role cannot use; still handle 403.

## Technical requirements and contracts
- Libraries: @supabase/ssr, TanStack Query, zod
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
- token not written to logs or URLs; key not kept in client cache after closing.

## Testing
- Unit: role-based visibility, form validation
- Integration: Playwright: sign up, create org, invite, accept
- Run the whole test suite before finishing. Report every failed, skipped or unverified test honestly, with output. List the manual checks (expired session redirects to login) for the developer; do not claim you did them.

## Acceptance criteria
- [ ] New user reaches an empty events page
- [ ] Invited user joins with the given role
- [ ] Viewer sees no write buttons and a forced call shows a clean 403

## Working rules
- Inspect before editing. Do not rewrite unrelated modules or duplicate existing functionality.
- Follow the established architecture. Do not silently change a shared contract: propose the change and stop.
- Add tests with the code. Update documentation.
- Explain non-obvious choices: the developer is learning.

## Git
Branch `phase/04-sign-in-and-organisation`; small conventional commits; do not push to main or merge. Open or draft a pull request only when asked.

## Finish
Write `docs/handoffs/PHASE_04.md`, then report: Completed / Files changed / Tests run and results / Not verified / Contract or database changes / Known issues and blockers / Handoff notes for Phase 06 (Junior 1).
**Stop when this phase is complete. Do not start the next phase.**
