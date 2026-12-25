# Initial setup (Phase 00)
The commands below are the intended setup; they have not been run for a CertChain repository, which does not exist yet.

**Install:** Git, Node.js LTS, pnpm, Python 3.12, uv, Docker, Supabase CLI.

```bash
git clone <new certchain repo> && cd certchain
mkdir -p docs/plan docs/handoffs      # copy CERTCHAIN_COMPLETE_PLAN/* into docs/plan
supabase init && supabase start
uv init apps/api && (cd apps/api && uv add fastapi "uvicorn[standard]" asyncpg pydantic-settings && uv add --dev pytest ruff)
pnpm create next-app@latest apps/web   # Phase 01
cp .env.example .env                   # never commit .env
```
Run (from Phase 02): `uv run uvicorn certchain.main:app --reload`; `uv run python -m certchain.worker.main` (Phase 09); `pnpm --dir apps/web dev`.
