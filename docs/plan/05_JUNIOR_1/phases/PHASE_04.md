# Phase 04: Sign-in and organisation UI

| | |
|---|---|
| Owner | Junior 1 |
| Support | Junior 2 |
| Depends on | Phase 01 Approved (Frontend foundation, Junior 1), Phase 03 Approved (Auth API and tenant security, Junior 2) |
| Duration (estimate) | 1 week |
| Complexity | Medium |
| Unblocks | Phase 06 (Junior 1) |

## Objective
Sign up, sign in, onboarding, organisation switcher, members, invitations and API keys on the real API.

## Learn first
**Concepts:** sessions, protected routes, forms, showing a secret once

**Libraries:** @supabase/ssr, TanStack Query, zod

**Documentation**
- [Supabase server-side auth](https://supabase.com/docs/guides/auth/server-side)
- [Next.js docs](https://nextjs.org/docs)

**CertChain documents**
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/FRONTEND_ARCHITECTURE.md`
- `docs/plan/03_DATABASE_AND_API/API_SPECIFICATION.md`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `apps/web/src/app/{login,signup,reset-password,onboarding,invite}/page.tsx`
- `apps/web/src/app/(app)/settings/{organisation,members,api-keys}/page.tsx`
- `apps/web/src/features/auth/, features/org/`
- `apps/web/src/middleware.ts (session refresh)`

**Endpoints**
- none in this phase

**Migrations:** none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

**Steps**
1. Generate types from openapi.json; remove matching mocks.
2. Sign-up, sign-in, reset with Supabase Auth.
3. Onboarding creates the first organisation.
4. Organisation switcher sets X-Org-Id.
5. Key creation dialog shows the key once with copy and a warning.
6. Hide actions the role cannot use; still handle 403.

## Deliverables
- Working account and organisation flows on the dev stack

## Acceptance criteria
- [ ] New user reaches an empty events page
- [ ] Invited user joins with the given role
- [ ] Viewer sees no write buttons and a forced call shows a clean 403

## Testing
| Kind | What |
|---|---|
| Unit | role-based visibility, form validation |
| Integration | Playwright: sign up, create org, invite, accept |
| Security | token not written to logs or URLs; key not kept in client cache after closing |
| Manual | expired session redirects to login |

## Git
- Branch: `phase/04-sign-in-and-organisation`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_04.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_04.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for Phase 06 (Junior 1).
The next owner starts only after the pull request is merged and the tracker says Approved.
