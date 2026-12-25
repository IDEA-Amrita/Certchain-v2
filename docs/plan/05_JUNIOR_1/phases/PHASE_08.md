# Phase 08: Import and approval UI

| | |
|---|---|
| Owner | Junior 1 |
| Support | Junior 2 |
| Depends on | Phase 06 Approved (Event and template editor, Junior 1), Phase 07 Approved (Ingestion and validation engine, Junior 2) |
| Duration (estimate) | 1 week |
| Complexity | Medium |
| Unblocks | Phase 10 (Junior 1) |

## Objective
File upload, column mapping, error table, inline fixes, category mapping and approval.

## Learn first
**Concepts:** client file parsing for preview, large tables, pagination

**Libraries:** PapaParse, read-excel-file, TanStack Table

**Documentation**
- [PapaParse](https://www.papaparse.com/docs)
- [Next.js docs](https://nextjs.org/docs)

**CertChain documents**
- `docs/plan/03_DATABASE_AND_API/API_SPECIFICATION.md`
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/diagrams/05_participant_import.md`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `apps/web/src/app/(app)/batches/{page,[id]/page}.tsx`
- `apps/web/src/features/import/{FileDrop,ColumnMapper,RowTable,MappingStep,ApproveStep}.tsx`

**Endpoints**
- none in this phase

**Migrations:** none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

**Steps**
1. Parse CSV/XLSX in the browser; never split on commas by hand.
2. Auto-detect columns, let the user override; generate external_id from a chosen column or a stable hash of e-mail+name+category.
3. Send JSON; show counts and filterable issues.
4. Inline edit and exclude.
5. Map categories to template versions; approve with a summary dialog.

## Deliverables
- Four-step wizard

## Acceptance criteria
- [ ] Errors point to the spreadsheet row number
- [ ] Approve is disabled while invalid rows remain
- [ ] Refresh keeps progress (server state)

## Testing
| Kind | What |
|---|---|
| Unit | column detection, external_id stability |
| Integration | Playwright: import fixture, fix, approve |
| Security | cell content rendered as text only |
| Manual | 500-row file stays responsive |

## Git
- Branch: `phase/08-import-and-approval-ui`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_08.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_08.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for Phase 10 (Junior 1).
The next owner starts only after the pull request is merged and the tracker says Approved.
