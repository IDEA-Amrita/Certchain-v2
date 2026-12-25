# Phase 05: Events, templates and render contract

| | |
|---|---|
| Owner | Junior 2 |
| Support | Junior 1 |
| Depends on | Phase 03 Approved (Auth API and tenant security, Junior 2) |
| Duration (estimate) | 1 week |
| Complexity | Medium |
| Unblocks | Phase 06 (Junior 1); Phase 07 (Junior 2) |

## Objective
Event and template APIs, private storage uploads, immutable versions, and the shared layout contract.

## Learn first
**Concepts:** signed upload URLs, immutable versioning, optimistic concurrency, coordinate systems

**Libraries:** Supabase Storage (supabase-py or HTTP), Pillow (image size check)

**Documentation**
- [Supabase Storage](https://supabase.com/docs/guides/storage)
- [OWASP file upload cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)

**CertChain documents**
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/CERTIFICATE_GENERATION.md`
- `docs/plan/03_DATABASE_AND_API/schemas.py`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `supabase/migrations/0007_storage.sql`
- `apps/api/certchain/modules/{events,templates}/{router,service,repo}.py`
- `apps/api/certchain/providers/storage.py (Storage interface + SupabaseStorage + FakeStorage)`
- `packages/api-client/layout.fixtures.json`

**Endpoints**
- `GET /events`: List events (cursor, status filter)
- `POST /events`: Create event
- `GET /events/{event_id}`: Read event
- `PATCH /events/{event_id}`: Update or archive event
- `POST /uploads/template-background`: Get a signed upload URL
- `GET /templates`: List templates
- `POST /templates`: Create template shell
- `GET /templates/{template_id}`: Template with latest version
- `POST /templates/{template_id}/versions`: Save layout as a new immutable version
- `GET /templates/{template_id}/versions`: Version history
- `DELETE /templates/{template_id}`: Archive template

**Migrations:** 0007_storage.sql

**Steps**
1. Create private buckets.
2. Upload URL restricted to <org_id>/<uuid>.
3. On version save: download header, verify real type and size, store width and height, require base_version = current_version else 409.
4. Publish 3 layout fixtures for the editor and renderer.

## Deliverables
- Endpoints below
- Layout fixtures

## Acceptance criteria
- [ ] A version can never be updated
- [ ] Path of another organisation is rejected
- [ ] A renamed non-image is rejected

## Testing
| Kind | What |
|---|---|
| Unit | Layout validation: out of page, duplicate key, missing qr_code |
| Integration | upload, save v1, save v2, stale base_version 409 |
| Security | cross-tenant template and storage path attempts |
| Manual | bucket object is not reachable without a signed URL |

## Git
- Branch: `phase/05-events-templates-and-render`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_05.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_05.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for Phase 06 (Junior 1); Phase 07 (Junior 2).
The next owner starts only after the pull request is merged and the tracker says Approved.
