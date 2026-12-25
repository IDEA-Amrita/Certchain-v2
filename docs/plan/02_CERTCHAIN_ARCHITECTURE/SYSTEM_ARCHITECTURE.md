# System architecture
A modular monolith: one Next.js app (Studio and Verify), one FastAPI codebase run as two processes (API, worker), Supabase for Postgres, Auth and Storage. Diagrams are in [diagrams/](diagrams/01_overall_system.md).

| Choice | Verdict | Why / trade-off |
|---|---|---|
| Next.js + React + TS + Tailwind | keep | familiar, good hosting; do not put business logic in Next route handlers |
| FastAPI | keep | typed contracts, automatic OpenAPI |
| Supabase Postgres/Auth/Storage | keep | little to operate; verify plan limits and login-role support in Phase 0 |
| RLS | keep, as second line | API connects as a restricted role with tenant context; browsers get no table access |
| Edge Functions | not used | heavy work belongs in the Python worker |
| Queue | Postgres `jobs` table with `SKIP LOCKED` leases | no Redis to run; fine at this scale; move to a broker if job volume hurts the database |
| Playwright PDF | keep | one renderer, real text; needs a container with Chromium and enough memory |
| qrcode, pandas, openpyxl, Pydantic | keep | standard |
| Gemini or OpenAI | Gemini first behind a `SummaryProvider` interface | swap without touching callers; choose the model at Phase 13 |
| Vercel + Railway/Render | keep | the worker needs an always-on service; check free-tier sleep and memory limits |

## Code layout (new repository)
```
apps/api/certchain/   main.py config.py db.py auth.py errors.py schemas.py
  modules/{orgs,keys,events,templates,batches,certificates,verify,webhooks,summaries}/{router,service,repo}.py
  ingestion/ rendering/ worker/ providers/{storage,email,llm}.py
apps/web/src/         app/ components/ features/<module>/ lib/api/
supabase/migrations/  packages/api-client/ (generated)   docs/handoffs/
```
Rules: routers do HTTP only; services hold rules; repos hold SQL. The worker calls services, not routers.
