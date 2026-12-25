# Phase 01: Frontend foundation

> **Starter repo:** apps/web already has an empty Next.js app. Do not create it again.

| | |
|---|---|
| Owner | Junior 1 |
| Support | Junior 2 |
| Depends on | Phase 00 Approved (Setup and contracts, Junior 2) |
| Duration (estimate) | 1 week |
| Complexity | Medium |
| Unblocks | Phase 04 (Junior 1) |

## Objective
A Next.js app with design tokens, layout, auth client wiring and a typed API client against a mock.

## Learn first
**Concepts:** App Router, server vs client components, design tokens, loading/empty/error states

**Libraries:** Next.js, TypeScript, Tailwind, @supabase/ssr, TanStack Query, openapi-typescript, Vitest

**Documentation**
- [Next.js docs](https://nextjs.org/docs)
- [Tailwind CSS docs](https://tailwindcss.com/docs)
- [Supabase server-side auth](https://supabase.com/docs/guides/auth/server-side)

**CertChain documents**
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/FRONTEND_ARCHITECTURE.md`
- `docs/plan/03_DATABASE_AND_API/API_SPECIFICATION.md`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `apps/web/src/app/layout.tsx`
- `apps/web/src/app/(app)/layout.tsx`
- `apps/web/src/components/ui/{button,input,table,dialog,empty-state,error-state}.tsx`
- `apps/web/src/lib/api/client.ts`
- `apps/web/src/lib/supabase/{client,server}.ts`
- `apps/web/src/lib/env.ts`
- `.github/workflows/web.yml`

**Endpoints**
- none in this phase

**Migrations:** none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

**Steps**
1. Create the app with TypeScript strict mode and Tailwind.
2. Define tokens: ivory background, charcoal text, one navy accent.
3. Build the shell (sidebar, header, organisation switcher placeholder).
4. Write apiFetch(): base URL, bearer token, X-Org-Id, X-Request-ID, parses the error envelope into ApiError {code,message,details}.
5. Mock API responses from API_EXAMPLES with MSW; no real backend needed.
6. Add web CI: typecheck, lint, test, build.

## Deliverables
- Running app shell
- apiFetch with tests

## Acceptance criteria
- [ ] npm run build passes
- [ ] Every base component has a visible focus state
- [ ] Error envelope renders as a readable message

## Testing
| Kind | What |
|---|---|
| Unit | apiFetch success, error envelope, network failure |
| Integration | shell renders with mocked /me |
| Security | no secret in any NEXT_PUBLIC_ variable |
| Manual | keyboard-only navigation; 360 px width |

## Git
- Branch: `phase/01-frontend-foundation`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_01.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_01.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for Phase 04 (Junior 1).
The next owner starts only after the pull request is merged and the tracker says Approved.
