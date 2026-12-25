# Certchain-v2

Issue and verify event certificates. `apps/web` (Next.js), `apps/api` (FastAPI), `supabase` (database).

## Who does what
- **J1, frontend:** `apps/web`. Plan: `docs/plan/05_JUNIOR_1/`
- **J2, backend:** `apps/api`, `supabase`. Plan: `docs/plan/06_JUNIOR_2/`

## Install
| Tool | Get it |
|---|---|
| Git | https://git-scm.com/downloads |
| Node.js 22 LTS | https://nodejs.org |
| pnpm | https://pnpm.io/installation |
| uv (installs Python) | https://docs.astral.sh/uv/getting-started/installation/ |
| Docker Desktop | https://www.docker.com/products/docker-desktop/ |
| Supabase CLI | https://supabase.com/docs/guides/local-development/cli/getting-started |
| Claude Code or Antigravity | https://docs.claude.com/en/docs/claude-code/overview , https://antigravity.google |

## Run it
    supabase start                  # local database, needs Docker
    supabase db reset               # applies supabase/migrations

    cp .env.example apps/api/.env
    cd apps/api && uv sync && uv run uvicorn certchain.main:app --reload    # http://127.0.0.1:8000/healthz

    cd apps/web && cp .env.example .env.local && pnpm install && pnpm dev   # http://localhost:3000

## Already in this repo
- Database tables, security rules, storage buckets and an isolation test
- API with a health check, request/response models, smoke test
- Empty Next.js app with TypeScript and Tailwind
- CI: API tests, database test, web build, secret scan

## Still to do in week 1
- **Both (Phase 00):** run everything above on both laptops, then the three spikes in `docs/plan/06_JUNIOR_2/phases/PHASE_00.md`.
- **J1 (Phase 01):** build the shell, components and `apiFetch`.
- **J2 (Phase 02):** check the migrations on Supabase, then add database connection, error format and request ids.

## Schedule
| Dates | J1 | J2 |
|---|---|---|
| Dec 25-27 | 00 | 00 |
| Dec 28 - Jan 3 | 01 | 02 |
| Jan 4-10 | 04 | 03, 05 |
| Jan 11-17 | 06 | 07 |
| Jan 18-24 | 08, 10 | 09 |
| Jan 25-27 | 12 | 11 |
| Jan 28-31 | 14 | 14 |

J1 builds on fake data while the backend is unfinished, and connects each part once it is approved.
Left out for January: Phase 13 (AI summaries), e-mail, webhooks, reissue, bulk export.

## Rules
Branch per phase, pull request, green CI, one review. Never commit `.env`.
Phase done: write `docs/handoffs/PHASE_XX.md` and post the PR link in the group.
Phase reading links: the "Learn first" section of each phase file, and `docs/plan/09_PROJECT_SETUP/OFFICIAL_RESOURCES.md`.
