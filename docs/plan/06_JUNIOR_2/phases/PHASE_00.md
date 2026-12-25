# Phase 00: Setup and contracts

> **Starter repo:** the repo layout, supabase init, schemas.py, .env.example, .gitignore and CI already exist. Verify them, then do the spikes and the handoff.

| | |
|---|---|
| Owner | Junior 2 |
| Support | Junior 1 (co-works every step), Senior |
| Depends on | none |
| Duration (estimate) | 0.5 week |
| Complexity | Low |
| Unblocks | Phase 01 (Junior 1); Phase 02 (Junior 2) |

## Objective
Create the certchain repository, local environment, CI skeleton and copy the agreed contracts in, so later phases never guess.

## Learn first
**Concepts:** monorepo, environment variables, CI, pull requests, local Supabase

**Libraries:** uv, pnpm, Supabase CLI, ruff, pytest, GitHub Actions

**Documentation**
- [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
- [Supabase local development](https://supabase.com/docs/guides/local-development)
- [uv](https://docs.astral.sh/uv/)

**CertChain documents**
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/SYSTEM_ARCHITECTURE.md`
- `docs/plan/09_PROJECT_SETUP/INITIAL_SETUP.md`
- `docs/plan/04_MASTER_EXECUTION_PLAN/INTEGRATION_CONTRACTS.md`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `apps/api/pyproject.toml`
- `apps/api/certchain/__init__.py`
- `apps/api/certchain/schemas.py (copy of docs/plan/03_DATABASE_AND_API/schemas.py)`
- `apps/web/ (empty Next.js app is created in Phase 1)`
- `supabase/config.toml`
- `.github/workflows/api.yml`
- `.env.example`
- `.gitignore`
- `docs/plan/ (this package)`
- `docs/handoffs/`

**Endpoints**
- none in this phase

**Migrations:** none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

**Steps**
1. Create the repository; protect main (PR + 1 review + CI).
2. Copy this plan into docs/plan/.
3. Run supabase init and supabase start; record versions in README.
4. Add schemas.py and a test that imports it and validates the Layout example.
5. Add CI: ruff, pytest, gitleaks.
6. Spike 1: on a real Supabase dev project create a throwaway login role and connect through the transaction pooler with asyncpg (statement_cache_size=0); confirm set_config(..., true) is visible inside one transaction and gone after it. Delete the role afterwards.
7. Spike 2: confirm the project uses asymmetric JWT signing keys and fetch its JWKS.
8. Spike 3: render a one-page PDF with Playwright in the intended container image; record memory use.
9. Senior walks through the decision log and marks each row decided.

## Deliverables
- Repository with CI green
- docs/handoffs/PHASE_00.md with spike results

## Acceptance criteria
- [ ] A fresh clone follows README and runs tests
- [ ] All three spikes have a written yes/no result
- [ ] No secret in git history (gitleaks passes)

## Testing
| Kind | What |
|---|---|
| Unit | schemas import and Layout validation |
| Integration | supabase start works on both laptops |
| Security | gitleaks in CI |
| Manual | other junior sets up from README only |

## Git
- Branch: `phase/00-setup-and-contracts`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_00.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_00.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for Phase 01 (Junior 1); Phase 02 (Junior 2).
The next owner starts only after the pull request is merged and the tracker says Approved.
