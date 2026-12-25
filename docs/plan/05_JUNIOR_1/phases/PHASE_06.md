# Phase 06: Event and template editor

| | |
|---|---|
| Owner | Junior 1 |
| Support | Junior 2 |
| Depends on | Phase 04 Approved (Sign-in and organisation UI, Junior 1), Phase 05 Approved (Events, templates and render contract, Junior 2) |
| Duration (estimate) | 2 weeks |
| Complexity | High |
| Unblocks | Phase 08 (Junior 1) |

## Objective
Event screens and a drag-and-resize editor that saves percentage layouts.

## Learn first
**Concepts:** pointer events, percentage coordinates, unsaved changes, font loading

**Libraries:** react-rnd or dnd-kit, TanStack Query

**Documentation**
- [MDN pointer events](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events)
- [Next.js docs](https://nextjs.org/docs)

**CertChain documents**
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/CERTIFICATE_GENERATION.md`
- `docs/plan/03_DATABASE_AND_API/schemas.py`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `apps/web/src/app/(app)/events/{page,[id]/page}.tsx`
- `apps/web/src/app/(app)/templates/[id]/edit/page.tsx`
- `apps/web/src/features/editor/{Canvas,FieldBox,StylePanel}.tsx, geometry.ts`

**Endpoints**
- none in this phase

**Migrations:** none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

**Steps**
1. Event list and form.
2. Upload background with signed URL and progress.
3. Add, move, resize fields; arrow keys nudge 0.1 percent.
4. Style panel: font, max size, weight, colour, alignment.
5. Preview with sample data including a very long name.
6. Save as new version; handle 409 by offering reload.
7. Warn on leaving with unsaved changes.

## Deliverables
- Editor that round-trips all layout fixtures

## Acceptance criteria
- [ ] Reload shows identical positions at any window width
- [ ] Cannot save without recipient_name and qr_code
- [ ] Long sample name shrinks inside its box

## Testing
| Kind | What |
|---|---|
| Unit | geometry px to percent and back, clamping |
| Integration | Playwright: upload, place, save, reload |
| Security | no HTML injection from field values in preview |
| Manual | laptop trackpad and keyboard only |

## Git
- Branch: `phase/06-event-and-template-editor`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_06.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_06.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for Phase 08 (Junior 1).
The next owner starts only after the pull request is merged and the tracker says Approved.
