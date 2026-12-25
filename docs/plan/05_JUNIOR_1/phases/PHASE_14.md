# Phase 14: Integration, hardening and pilot release

| | |
|---|---|
| Owner | Junior 1 |
| Support | Junior 2 (equal share), Senior |
| Depends on | Phase 10 Approved (Generation dashboard and history, Junior 1), Phase 11 Approved (Verification, webhooks, e-mail and usage API, Junior 2), Phase 12 Approved (Verify frontend and final UI, Junior 1) |
| Duration (estimate) | 1 week |
| Complexity | High |
| Unblocks | release |

## Objective
End-to-end tests, security checklist, staging deployment, backup rehearsal and a pilot.

## Learn first
**Concepts:** E2E testing, deployment, monitoring, incident basics

**Libraries:** Playwright, k6 or a small script

**Documentation**
- [Playwright tests](https://playwright.dev/docs/intro)
- [Vercel docs](https://vercel.com/docs)
- [Render docs](https://render.com/docs)
- [Railway docs](https://docs.railway.com/)

**CertChain documents**
- `docs/plan/04_MASTER_EXECUTION_PLAN/TESTING_STRATEGY.md`
- `docs/plan/04_MASTER_EXECUTION_PLAN/SECURITY_CHECKLIST.md`
- `docs/plan/04_MASTER_EXECUTION_PLAN/DEFINITION_OF_DONE.md`
- `docs/plan/09_PROJECT_SETUP/ENVIRONMENT_VARIABLES.md`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `e2e/*.spec.ts`
- `docs/runbook.md`
- `docs/handoffs/PHASE_14.md`
- `deployment configuration files`

**Endpoints**
- none in this phase

**Migrations:** none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

**Steps**
1. E2E: sign up to verify to revoke; API key bulk path.
2. Walk the security checklist with a senior.
3. Deploy staging; separate keys from production.
4. Restore a database backup into a scratch project.
5. Load test 1,000-recipient batch and verify endpoint.
6. Pilot with one real event using consented data.

## Deliverables
- Staging URL
- Runbook
- Pilot feedback

## Acceptance criteria
- [ ] All E2E tests pass on staging
- [ ] No open critical or high issue
- [ ] Restore rehearsal succeeded
- [ ] Senior signs off

## Testing
| Kind | What |
|---|---|
| Unit | regression suite green |
| Integration | full journeys |
| Security | checklist complete |
| Manual | pilot organiser uses it unaided |

## Git
- Branch: `phase/14-integration-hardening-and-pilot`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_14.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_14.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for release.
The next owner starts only after the pull request is merged and the tracker says Approved.
