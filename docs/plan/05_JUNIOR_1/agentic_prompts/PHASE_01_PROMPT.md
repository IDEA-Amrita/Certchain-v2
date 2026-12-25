# Build prompt: Phase 01 - Frontend foundation

> **Starter repo:** apps/web already has an empty Next.js app. Do not create it again.
Copy everything below the line into Claude Code or Antigravity, run from the root of the `certchain` repository.

---

## Project
CertChain is an API-first platform for issuing and verifying event certificates. Parts: FastAPI API and Python worker (`apps/api`), Next.js Studio and Verify (`apps/web`), Supabase Postgres/Auth/Storage (`supabase/`). The plan is in `docs/plan/`.

**Architecture in brief:** the browser never reads tables; the API and worker connect as `app_api` / `app_worker` and set `app.org_id` per transaction; RLS and composite foreign keys enforce tenancy; jobs live in Postgres with leases; PDFs are rendered with Playwright and stored privately; public verification uses a high-entropy token stored only as a hash.

## Your assignment
Phase 01 of 14, owned by Junior 1 (support: Junior 2). A Next.js app with design tokens, layout, auth client wiring and a typed API client against a mock.

## Before writing code
1. Read these handoffs and confirm each dependency is merged:
- docs/handoffs/PHASE_00.md
2. Read:
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/FRONTEND_ARCHITECTURE.md`
- `docs/plan/03_DATABASE_AND_API/API_SPECIFICATION.md`
- docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md
- docs/plan/05_JUNIOR_1/phases/PHASE_01.md
3. Inspect the current code (`git status`, `git log --oneline -20`, the folders you will touch). Summarise the current state and your plan to the developer before editing. If a dependency is missing or differs from the plan, stop and report it.

## Current state expected
Dependencies complete: Phase 00 Approved (Setup and contracts, Junior 2). Verify this; do not assume it.

## Files to create or modify
- `apps/web/src/app/layout.tsx`
- `apps/web/src/app/(app)/layout.tsx`
- `apps/web/src/components/ui/{button,input,table,dialog,empty-state,error-state}.tsx`
- `apps/web/src/lib/api/client.ts`
- `apps/web/src/lib/supabase/{client,server}.ts`
- `apps/web/src/lib/env.ts`
- `.github/workflows/web.yml`

## Functional requirements
1. Create the app with TypeScript strict mode and Tailwind.
2. Define tokens: ivory background, charcoal text, one navy accent.
3. Build the shell (sidebar, header, organisation switcher placeholder).
4. Write apiFetch(): base URL, bearer token, X-Org-Id, X-Request-ID, parses the error envelope into ApiError {code,message,details}.
5. Mock API responses from API_EXAMPLES with MSW; no real backend needed.
6. Add web CI: typecheck, lint, test, build.

## Technical requirements and contracts
- Libraries: Next.js, TypeScript, Tailwind, @supabase/ssr, TanStack Query, openapi-typescript, Vitest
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
- no secret in any NEXT_PUBLIC_ variable.

## Testing
- Unit: apiFetch success, error envelope, network failure
- Integration: shell renders with mocked /me
- Run the whole test suite before finishing. Report every failed, skipped or unverified test honestly, with output. List the manual checks (keyboard-only navigation; 360 px width) for the developer; do not claim you did them.

## Acceptance criteria
- [ ] npm run build passes
- [ ] Every base component has a visible focus state
- [ ] Error envelope renders as a readable message

## Working rules
- Inspect before editing. Do not rewrite unrelated modules or duplicate existing functionality.
- Follow the established architecture. Do not silently change a shared contract: propose the change and stop.
- Add tests with the code. Update documentation.
- Explain non-obvious choices: the developer is learning.

## Git
Branch `phase/01-frontend-foundation`; small conventional commits; do not push to main or merge. Open or draft a pull request only when asked.

## Finish
Write `docs/handoffs/PHASE_01.md`, then report: Completed / Files changed / Tests run and results / Not verified / Contract or database changes / Known issues and blockers / Handoff notes for Phase 04 (Junior 1).
**Stop when this phase is complete. Do not start the next phase.**
