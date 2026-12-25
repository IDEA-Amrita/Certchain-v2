# Testing strategy
| Level | Tool | Gate |
|---|---|---|
| SQL isolation | psql scripts | every migration PR |
| API unit and integration | pytest + real Postgres, fake providers | every PR |
| Web unit | Vitest | every PR |
| Contract | OpenAPI export diff; typecheck of generated client | every PR |
| End to end | Playwright | from Phase 04, full in 14 |
| Load | script: 1,000-recipient batch; verify endpoint burst | Phase 09 (100), 14 (1,000) |
| Manual | checklist in each phase | before Approved |

Do not mock the database in authorisation tests. Never use real participant data in tests. A skipped test is listed in the handoff with its reason.
