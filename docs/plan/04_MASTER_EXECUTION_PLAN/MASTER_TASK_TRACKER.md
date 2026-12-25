# Master task tracker
Statuses: Not Started, In Progress, Blocked, Under Review, Approved, Completed. "Approved" = reviewed and merged, so the next phase may start. "Completed" = also verified on staging.

**Now:** Phase 00, Junior 2 (with Junior 1). **Next:** Phase 01, Junior 1.
Update these two lines with every status change.

| Phase | Owner | Status | Dependencies | Deliverable | Acceptance (first criterion) |
|---|---|---|---|---|---|
| [00 Setup and contracts](../06_JUNIOR_2/phases/PHASE_00.md) | Junior 2 | Not Started | - | Repository with CI green | A fresh clone follows README and runs tests |
| [01 Frontend foundation](../05_JUNIOR_1/phases/PHASE_01.md) | Junior 1 | Not Started | 00 | Running app shell | npm run build passes |
| [02 Database and backend foundation](../06_JUNIOR_2/phases/PHASE_02.md) | Junior 2 | Not Started | 00 | Migrations apply from empty | supabase db reset succeeds |
| [03 Auth API and tenant security](../06_JUNIOR_2/phases/PHASE_03.md) | Junior 2 | Not Started | 02 | Auth dependency reused by all later routes | wrong org id gives 403 or 404 without leaking existence |
| [04 Sign-in and organisation UI](../05_JUNIOR_1/phases/PHASE_04.md) | Junior 1 | Not Started | 01, 03 | Working account and organisation flows on the dev stack | New user reaches an empty events page |
| [05 Events, templates and render contract](../06_JUNIOR_2/phases/PHASE_05.md) | Junior 2 | Not Started | 03 | Endpoints below | A version can never be updated |
| [06 Event and template editor](../05_JUNIOR_1/phases/PHASE_06.md) | Junior 1 | Not Started | 04, 05 | Editor that round-trips all layout fixtures | Reload shows identical positions at any window width |
| [07 Ingestion and validation engine](../06_JUNIOR_2/phases/PHASE_07.md) | Junior 2 | Not Started | 05 | Endpoints below | Re-import does not duplicate rows |
| [08 Import and approval UI](../05_JUNIOR_1/phases/PHASE_08.md) | Junior 1 | Not Started | 06, 07 | Four-step wizard | Errors point to the spreadsheet row number |
| [09 Generation engine and certificate lifecycle](../06_JUNIOR_2/phases/PHASE_09.md) | Junior 2 | Not Started | 07 | Worker process | Killing the worker mid-batch then restarting finishes with exactly one certificate per person |
| [10 Generation dashboard and history](../05_JUNIOR_1/phases/PHASE_10.md) | Junior 1 | Not Started | 08, 09 | Dashboard and history | Reload during a job resumes progress |
| [11 Verification, webhooks, e-mail and usage API](../06_JUNIOR_2/phases/PHASE_11.md) | Junior 2 | Not Started | 09 | Verify API | Token not found and malformed give the same 404 |
| [12 Verify frontend and final UI](../05_JUNIOR_1/phases/PHASE_12.md) | Junior 1 | Not Started | 10, 11 | Verify page | Phone scan shows the result without sign-in |
| [13 AI project summaries (optional)](../06_JUNIOR_2/phases/PHASE_13.md) | Junior 2 | Not Started | 09, 12 | Feature-flagged summaries | No unapproved text can reach a certificate |
| [14 Integration, hardening and pilot release](../05_JUNIOR_1/phases/PHASE_14.md) | Junior 1 | Not Started | 10, 11, 12 | Staging URL | All E2E tests pass on staging |

## Decision log
| ID | Decision (proposed) | Status |
|---|---|---|
| D1 | New repository | Needs senior approval |
| D2 | Server-only database access with custom login roles | Needs approval + Phase 00 spike |
| D3 | Postgres job table instead of Redis | Needs approval |
| D4 | No application-level encryption of recipient data | Needs approval |
| D5 | Verify token = HMAC of certificate id; only hash stored | Needs approval |
| D6 | Recipient name shown on verify by default; organisation can turn it off | Needs approval (privacy) |
| D7 | Gemini as first AI provider; summaries optional | Needs approval |
| D8 | E-mail provider and sending domain | Open |
| D9 | Hosting: Railway or Render for API and worker; budget | Open |
| D10 | Retention period and deletion process for personal data; students under 18 at events | Open, before pilot |
| D11 | Final product name ("CertChain" suggests blockchain) | Open |

## Known issues (design limits accepted for release 1)
- No endpoint to delete an organisation or a participant's data; handle requests manually until D10 is decided.
- Rate limiting is per API instance.
- A downloaded PDF cannot be recalled after revocation.

## Dependency tracker
| External | Needed by | Owner |
|---|---|---|
| Supabase dev and staging projects | Phase 00, 14 | Senior |
| API/worker hosting account | Phase 14 | Senior |
| E-mail provider and domain | Phase 11 | Senior |
| AI provider key | Phase 13 | Senior |
| Pilot event and consent | Phase 14 | Senior |

## Integration checklist
- [ ] OpenAPI export matches API_SPECIFICATION.md (after 03, 05, 07, 09, 11)
- [ ] Web types regenerated with no errors (04, 06, 08, 10, 12)
- [ ] Layout fixtures render the same in editor and PDF (06, 09)
- [ ] One certificate issued from imported data (09)
- [ ] QR from that PDF verifies (11)
