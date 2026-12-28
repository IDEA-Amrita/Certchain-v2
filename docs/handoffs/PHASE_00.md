# Phase 00 handoff (Junior 2)

## Done
- Ran the website, server and local Supabase on Windows 11.
- Added a Layout validation test (`apps/api/tests/test_layout.py`).
- Added tested versions to the README.

## Experiments
| Experiment | Result | Evidence |
|---|---|---|
| Database login through the transaction pooler | Yes | Logged in as a temporary role. `set_config` value was visible inside the transaction and empty after it. |
| Sign-in check | Yes | ES256 token verified with JWKS. Tampered token rejected. |
| PDF in Docker | Yes | Usual peak 144-148 MiB; one run reported 641 MiB right after Docker started (cause not confirmed). |

The temporary role and fake user were deleted afterwards.

## Tests run
- `pytest`: 6 passed, 1 library deprecation warning.
- `ruff check`: passed.

## How to rerun
From the repo root:

```
uv run --with asyncpg python experiments/db/login_test.py
uv run --with "pyjwt[crypto]" --with httpx python experiments/auth/signin_test.py
```

The database test needs a temporary `spike_test` role. The sign-in test needs a temporary user `spike@example.com`. Delete both afterwards.

## Notes
- Local Node is 24.16.0; CI uses 22.
- Windows blocked `uvicorn.exe`; `python -m uvicorn` works.
- pnpm 9 failed on the workspace file; pnpm 10 works.

## Junior 1 — Local Verification

- Verified the latest dev branch on Windows 11.
- Started Supabase and applied database migrations.
- Verified the backend health check at `/healthz`.
- Verified the frontend at `localhost:3000`.
- No blocking issues encountered.

## Decisions
The decision log (`docs/plan/04_MASTER_EXECUTION_PLAN/MASTER_TASK_TRACKER.md`) is still waiting for senior review.
The database login experiment, needed for D2, passed.

## API contracts
`apps/api/certchain/schemas.py` is unchanged.

## Database changes
None. No migration was added or edited.

## Known limitations
- One PDF run peaked at 641 MiB (usual 144-148 MiB). Measure again before choosing the server size.

## Instructions for the next phases
- Phase 01 (Junior 1): take the latest `dev`, follow the README, and confirm it runs on your laptop.
- Phase 02 (Junior 2): branch from the latest `dev`. Ask the senior before `supabase db push`.

