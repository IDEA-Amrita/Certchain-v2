# Phase 12: Verify frontend and final UI

| | |
|---|---|
| Owner | Junior 1 |
| Support | Junior 2 |
| Depends on | Phase 10 Approved (Generation dashboard and history, Junior 1), Phase 11 Approved (Verification, webhooks, e-mail and usage API, Junior 2) |
| Duration (estimate) | 1 week |
| Complexity | Medium |
| Unblocks | Phase 13 (Junior 2); Phase 14 (Junior 1) |

## Objective
Public verification page, webhook and usage screens, accessibility and polish.

## Learn first
**Concepts:** public pages, privacy headers, accessibility, responsive design

**Libraries:** Next.js, axe

**Documentation**
- [WCAG 2.2 quick reference](https://www.w3.org/WAI/WCAG22/quickref/)
- [Next.js docs](https://nextjs.org/docs)

**CertChain documents**
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/VERIFICATION_ARCHITECTURE.md`
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/FRONTEND_ARCHITECTURE.md`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `apps/web/src/app/verify/[token]/page.tsx`
- `apps/web/src/app/(app)/settings/{webhooks,usage}/page.tsx`
- `apps/web/src/app/{privacy,terms}/page.tsx (text supplied by seniors)`

**Endpoints**
- none in this phase

**Migrations:** none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

**Steps**
1. States: valid, revoked, not found, rate limited, offline.
2. Set noindex and no-referrer; no third-party scripts.
3. Tell the reader to compare details with the document.
4. Accessibility pass on all screens.

## Deliverables
- Verify page
- Settings screens

## Acceptance criteria
- [ ] Phone scan shows the result without sign-in
- [ ] Status is conveyed by text and icon, not colour alone
- [ ] axe reports no serious issues

## Testing
| Kind | What |
|---|---|
| Unit | state rendering |
| Integration | Playwright: valid, revoked, unknown |
| Security | headers checked; no e-mail or ids in page data |
| Manual | Android and iOS phones |

## Git
- Branch: `phase/12-verify-frontend-and-final`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_12.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_12.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for Phase 13 (Junior 2); Phase 14 (Junior 1).
The next owner starts only after the pull request is merged and the tracker says Approved.
