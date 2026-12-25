# Phase 10: Generation dashboard and history

| | |
|---|---|
| Owner | Junior 1 |
| Support | Junior 2 |
| Depends on | Phase 08 Approved (Import and approval UI, Junior 1), Phase 09 Approved (Generation engine and certificate lifecycle, Junior 2) |
| Duration (estimate) | 1.5 weeks |
| Complexity | Medium |
| Unblocks | Phase 12 (Junior 1); Phase 14 (Junior 1) |

## Objective
Generate, watch progress, retry, search history, download, revoke and reissue.

## Learn first
**Concepts:** polling with backoff, optimistic vs confirmed actions, destructive-action dialogs

**Libraries:** TanStack Query, TanStack Table

**Documentation**
- [TanStack Query](https://tanstack.com/query/latest)
- [Next.js docs](https://nextjs.org/docs)

**CertChain documents**
- `docs/plan/03_DATABASE_AND_API/API_SPECIFICATION.md`
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/diagrams/03_dashboard_generation.md`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `apps/web/src/features/generation/{GenerateButton,JobProgress}.tsx`
- `apps/web/src/app/(app)/certificates/{page,[id]/page}.tsx`
- `apps/web/src/features/certificates/{Filters,Table,RevokeDialog,ReissueDialog}.tsx`

**Endpoints**
- none in this phase

**Migrations:** none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

**Steps**
1. Generate with a fresh Idempotency-Key kept until the response arrives.
2. Poll jobs: 2 s backing off to 10 s; stop at a final state.
3. Show failures with codes and a retry button.
4. Filters in the URL (no personal data in the query beyond the search term).
5. Revoke requires typing a reason and confirming.

## Deliverables
- Dashboard and history

## Acceptance criteria
- [ ] Reload during a job resumes progress
- [ ] Double click creates one job
- [ ] Revoked rows are clearly marked

## Testing
| Kind | What |
|---|---|
| Unit | backoff and final-state logic |
| Integration | Playwright: generate 5, download, revoke |
| Security | signed URLs not persisted |
| Manual | slow network |

## Git
- Branch: `phase/10-generation-dashboard-and-history`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_10.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_10.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for Phase 12 (Junior 1); Phase 14 (Junior 1).
The next owner starts only after the pull request is merged and the tracker says Approved.
