# Build prompt: Phase 13 - AI project summaries (optional)
Copy everything below the line into Claude Code or Antigravity, run from the root of the `certchain` repository.

---

## Project
CertChain is an API-first platform for issuing and verifying event certificates. Parts: FastAPI API and Python worker (`apps/api`), Next.js Studio and Verify (`apps/web`), Supabase Postgres/Auth/Storage (`supabase/`). The plan is in `docs/plan/`.

**Architecture in brief:** the browser never reads tables; the API and worker connect as `app_api` / `app_worker` and set `app.org_id` per transaction; RLS and composite foreign keys enforce tenancy; jobs live in Postgres with leases; PDFs are rendered with Playwright and stored privately; public verification uses a high-entropy token stored only as a hash.

## Your assignment
Phase 13 of 14, owned by Junior 2 (support: Junior 1). Grounded summary drafts with mandatory human approval, behind a feature flag.

## Before writing code
1. Read these handoffs and confirm each dependency is merged:
- docs/handoffs/PHASE_09.md
- docs/handoffs/PHASE_12.md
2. Read:
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/AI_PROJECT_INTELLIGENCE.md`
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/diagrams/06_ai_summary_approval.md`
- docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md
- docs/plan/06_JUNIOR_2/phases/PHASE_13.md
3. Inspect the current code (`git status`, `git log --oneline -20`, the folders you will touch). Summarise the current state and your plan to the developer before editing. If a dependency is missing or differs from the plan, stop and report it.

## Current state expected
Dependencies complete: Phase 09 Approved (Generation engine and certificate lifecycle, Junior 2), Phase 12 Approved (Verify frontend and final UI, Junior 1). Verify this; do not assume it.

## Files to create or modify
- `apps/api/certchain/providers/llm.py (SummaryProvider, Gemini, Fake)`
- `apps/api/certchain/modules/summaries/{router,service,grounding}.py`
- `apps/api/certchain/worker/summarise.py`
- `apps/web/src/features/summaries/ReviewQueue.tsx`
- `apps/api/evals/summaries.jsonl`

## Functional requirements
1. Fake provider first; tests never call the real model.
2. Grounding checks as pure functions.
3. Review queue: source fields beside the draft, edit, approve, reject.
4. Snapshot includes summary only if approved and input hash unchanged.
5. Run the 30-case evaluation and record results.

## Technical requirements and contracts
- Libraries: google-genai (or OpenAI SDK), Pydantic
- Request and response models: `apps/api/certchain/schemas.py`. Do not invent endpoints, fields or table columns.
- Errors: the envelope in `docs/plan/03_DATABASE_AND_API/ERROR_CONVENTIONS.md`.
- Endpoints in scope:
- `POST /batches/{batch_id}/summaries`: Queue summary drafts
- `GET /participants/{participant_id}/summary`: Read draft and state
- `POST /participants/{participant_id}/summary/review`: Approve (optionally edited) or reject
- Database / migrations: none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

## Security constraints
- Never expose, print or commit secrets; only `.env.example` with placeholders.
- Never bypass or weaken RLS, grants or tenant checks, and never use the Supabase service key in browser code.
- Never log tokens, API keys, names or e-mail addresses.
- Use synthetic data in tests.
- injection text in description; output with markup rejected.

## Testing
- Unit: grounding checks, hash reset
- Integration: draft, edit, approve, generate
- Run the whole test suite before finishing. Report every failed, skipped or unverified test honestly, with output. List the manual checks (review 30 outputs for unsupported claims) for the developer; do not claim you did them.

## Acceptance criteria
- [ ] No unapproved text can reach a certificate
- [ ] Provider outage does not block generation
- [ ] Name and e-mail are never sent to the provider

## Working rules
- Inspect before editing. Do not rewrite unrelated modules or duplicate existing functionality.
- Follow the established architecture. Do not silently change a shared contract: propose the change and stop.
- Add tests with the code. Update documentation.
- Explain non-obvious choices: the developer is learning.

## Git
Branch `phase/13-ai-project-summaries-optional`; small conventional commits; do not push to main or merge. Open or draft a pull request only when asked.

## Finish
Write `docs/handoffs/PHASE_13.md`, then report: Completed / Files changed / Tests run and results / Not verified / Contract or database changes / Known issues and blockers / Handoff notes for release.
**Stop when this phase is complete. Do not start the next phase.**
