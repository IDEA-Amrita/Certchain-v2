# Phase 09: Generation engine and certificate lifecycle

| | |
|---|---|
| Owner | Junior 2 |
| Support | Junior 1 |
| Depends on | Phase 07 Approved (Ingestion and validation engine, Junior 2) |
| Duration (estimate) | 2.5 weeks |
| Complexity | High |
| Unblocks | Phase 10 (Junior 1); Phase 11 (Junior 2); Phase 13 (Junior 2) |

## Objective
Worker, job leases, PDF and QR rendering, idempotent bulk issue, history, revoke, then reissue and export.

## Learn first
**Concepts:** idempotency, at-least-once jobs, leases, headless Chromium, signed URLs

**Libraries:** Playwright, Jinja2, qrcode, Pillow

**Documentation**
- [Playwright Python Page.pdf](https://playwright.dev/python/docs/api/class-page)
- [PostgreSQL SELECT ... SKIP LOCKED](https://www.postgresql.org/docs/current/sql-select.html)
- [Jinja](https://jinja.palletsprojects.com/)
- [python qrcode](https://pypi.org/project/qrcode/)

**CertChain documents**
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/CERTIFICATE_GENERATION.md`
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/BACKEND_ARCHITECTURE.md`
- `docs/plan/03_DATABASE_AND_API/EXAMPLE_QUERIES.md`
- `docs/plan/03_DATABASE_AND_API/ERROR_CONVENTIONS.md`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `apps/api/certchain/worker/{main,jobs,generate,export}.py`
- `apps/api/certchain/rendering/{tokens,qr,html,pdf}.py, template.html.j2, fonts/`
- `apps/api/certchain/idempotency.py`
- `apps/api/certchain/modules/certificates/{router,service,repo}.py`

**Endpoints**
- `POST /batches/{batch_id}/generate`: Queue generation for an approved batch
- `POST /certificates/batch`: One-call bulk issue for integrations
- `POST /certificates`: Issue one certificate
- `GET /certificates`: Search history (q, batch_id, event_id, status, category, date range)
- `GET /certificates/{certificate_id}`: Certificate detail
- `GET /certificates/{certificate_id}/pdf`: Short-lived download URL
- `POST /certificates/{certificate_id}/revoke`: Revoke
- `POST /certificates/{certificate_id}/reissue`: Revoke and issue a corrected copy
- `POST /batches/{batch_id}/exports`: Queue ZIP or combined PDF
- `GET /jobs/{job_id}`: Progress (poll every 2 s, back off to 10 s)
- `POST /jobs/{job_id}/retry`: Retry only failed records
- `POST /jobs/{job_id}/cancel`: Cancel; issued certificates stay issued
- `GET /exports/{job_id}`: Signed URL for a finished export

**Migrations:** none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

**Steps**
1. First slice: POST /certificates for one person, end to end.
2. idempotency.py: insert key row first, store response, compare request hash.
3. tokens: HMAC derivation, hash storage.
4. Render with network blocked; raise text_overflow and missing_font.
5. Claim, renew lease every 20 rows, honour cancel, record per-row failure.
6. Bulk endpoints, job status, retry, list and download.
7. Revoke (audit).
8. Last (P1): reissue and ZIP or combined-PDF export, streaming files to disk.
9. Measure 100 certificates: time and peak memory; write it in the handoff.

## Deliverables
- Worker process
- Sample PDF with working QR
- Benchmark numbers

## Acceptance criteria
- [ ] Killing the worker mid-batch then restarting finishes with exactly one certificate per person
- [ ] Same Idempotency-Key twice creates one job
- [ ] One bad row does not fail the batch
- [ ] QR decodes to the expected URL

## Testing
| Kind | What |
|---|---|
| Unit | token derivation, number format, fit failure, HTML escaping |
| Integration | bulk 20 rows; crash and resume; retry failed |
| Security | name containing HTML/script stays text; renderer makes no network call; cross-tenant download |
| Manual | print one PDF and scan it with two phones |

## Git
- Branch: `phase/09-generation-engine-and-certificate`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_09.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_09.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for Phase 10 (Junior 1); Phase 11 (Junior 2); Phase 13 (Junior 2).
The next owner starts only after the pull request is merged and the tracker says Approved.
