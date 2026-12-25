# Phase 07: Ingestion and validation engine

| | |
|---|---|
| Owner | Junior 2 |
| Support | Junior 1 |
| Depends on | Phase 05 Approved (Events, templates and render contract, Junior 2) |
| Duration (estimate) | 1.5 weeks |
| Complexity | Medium |
| Unblocks | Phase 08 (Junior 1); Phase 09 (Junior 2) |

## Objective
Batches, participant import, deterministic validation, duplicate detection, mapping and approval.

## Learn first
**Concepts:** Unicode normalisation, upsert, state machines, row-level errors

**Libraries:** pandas, openpyxl, Pydantic

**Documentation**
- [pandas](https://pandas.pydata.org/docs/)
- [openpyxl](https://openpyxl.readthedocs.io/)
- [Pydantic](https://docs.pydantic.dev/)

**CertChain documents**
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/BACKEND_ARCHITECTURE.md`
- `docs/plan/03_DATABASE_AND_API/API_SPECIFICATION.md`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `apps/api/certchain/ingestion/{normalise,validate,duplicates,parse_file}.py`
- `apps/api/certchain/modules/batches/{router,service,repo}.py`
- `apps/api/tests/fixtures/*.csv, *.xlsx (synthetic names only)`

**Endpoints**
- `POST /batches`: Create batch
- `GET /batches`: List batches (event_id, status filters)
- `GET /batches/{batch_id}`: Batch with counts
- `POST /batches/{batch_id}/participants`: Import rows (upsert by external_id)
- `GET /batches/{batch_id}/participants`: Rows with issues (status filter)
- `PATCH /participants/{participant_id}`: Correct or exclude a row
- `POST /batches/{batch_id}/validate`: Re-run validation and duplicate detection
- `PUT /batches/{batch_id}/templates`: Map categories to template versions
- `POST /batches/{batch_id}/approve`: Human approval of the clean data set

**Migrations:** none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

**Steps**
1. validate_rows(rows, mapping) -> list[RowResult] as a pure function using the table in BACKEND_ARCHITECTURE.md.
2. Upsert by (batch_id, external_id).
3. State machine: draft to review to approved; any edit returns to review.
4. Approve refuses invalid rows or unmapped categories.
5. parse_file for scripts: utf-8-sig, quoted commas, first sheet only, 1000 row and 5 MB caps.

## Deliverables
- Endpoints below
- Fixture files with known expected results

## Acceptance criteria
- [ ] Re-import does not duplicate rows
- [ ] Official values are never auto-changed beyond trim and NFC
- [ ] 1001 rows gives 413 or 422

## Testing
| Kind | What |
|---|---|
| Unit | every rule, Indic names, quoted commas, BOM |
| Integration | import, fix, approve |
| Security | oversized and malformed XLSX; other-org batch id |
| Manual | organiser-style messy spreadsheet |

## Git
- Branch: `phase/07-ingestion-and-validation-engine`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_07.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_07.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for Phase 08 (Junior 1); Phase 09 (Junior 2).
The next owner starts only after the pull request is merged and the tracker says Approved.
