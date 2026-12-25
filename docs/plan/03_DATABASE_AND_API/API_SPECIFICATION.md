# CertChain API specification (`/api/v1`)

Generated from the endpoint table; every example below was validated against `schemas.py`. Models named here are defined there.

## Rules for all endpoints
- **Auth:** `Authorization: Bearer <Supabase JWT>` or `Bearer cc_live_...` API key. "none" means public.
- **Tenant:** JWT callers send `X-Org-Id` on organisation-scoped routes; membership is checked on every request. API keys carry their organisation and ignore the header.
- **Roles:** viewer < editor < admin < owner. "editor+" means editor or higher. API keys use scopes only.
- **Pagination:** `?limit=50&cursor=...`, response `{items, next_cursor}`.
- **Idempotency:** where required, `Idempotency-Key` (8-200 chars), kept 24 h. Same key + same body replays the response; different body returns 409 `idempotency_mismatch`.
- **Rate limits (starting values):** public verify 30/min/IP; writes 60/min/key; bulk issue 10/min/organisation.
- **Request id:** every response has `X-Request-ID`.
- **Versioning:** additive changes stay in v1; breaking changes go to `/api/v2`.
- **Errors:** see [ERROR_CONVENTIONS.md](ERROR_CONVENTIONS.md).

## Index
| Method | Path | Phase | Permission |
|---|---|---|---|
| GET | `/me` | 3 | any |
| GET | `/organisations` | 3 | member |
| POST | `/organisations` | 3 | signed in |
| PATCH | `/organisations/{org_id}` | 3 | admin+ |
| GET | `/members` | 3 | viewer+ |
| POST | `/invitations` | 3 | admin+ |
| POST | `/invitations/accept` | 3 | invited email |
| PATCH | `/members/{user_id}` | 3 | admin+ (owner for owner role) |
| DELETE | `/members/{user_id}` | 3 | admin+ or self |
| GET | `/api-keys` | 3 | admin+ |
| POST | `/api-keys` | 3 | admin+ |
| DELETE | `/api-keys/{key_id}` | 3 | admin+ |
| GET | `/events` | 5 | viewer+ / events:read |
| POST | `/events` | 5 | editor+ / events:write |
| GET | `/events/{event_id}` | 5 | viewer+ / events:read |
| PATCH | `/events/{event_id}` | 5 | editor+ / events:write |
| POST | `/uploads/template-background` | 5 | editor+ |
| GET | `/templates` | 5 | viewer+ / templates:read |
| POST | `/templates` | 5 | editor+ |
| GET | `/templates/{template_id}` | 5 | viewer+ / templates:read |
| POST | `/templates/{template_id}/versions` | 5 | editor+ |
| GET | `/templates/{template_id}/versions` | 5 | viewer+ / templates:read |
| DELETE | `/templates/{template_id}` | 5 | admin+ |
| POST | `/batches` | 7 | editor+ / batches:write |
| GET | `/batches` | 7 | viewer+ / batches:read |
| GET | `/batches/{batch_id}` | 7 | viewer+ / batches:read |
| POST | `/batches/{batch_id}/participants` | 7 | editor+ / batches:write |
| GET | `/batches/{batch_id}/participants` | 7 | viewer+ / batches:read |
| PATCH | `/participants/{participant_id}` | 7 | editor+ |
| POST | `/batches/{batch_id}/validate` | 7 | editor+ / batches:write |
| PUT | `/batches/{batch_id}/templates` | 7 | editor+ / batches:write |
| POST | `/batches/{batch_id}/approve` | 7 | editor+ |
| POST | `/batches/{batch_id}/generate` | 9 | editor+ / certificates:issue |
| POST | `/certificates/batch` | 9 | editor+ / certificates:issue + batches:write |
| POST | `/certificates` | 9 | editor+ / certificates:issue + batches:write |
| GET | `/certificates` | 9 | viewer+ / certificates:read |
| GET | `/certificates/{certificate_id}` | 9 | viewer+ / certificates:read |
| GET | `/certificates/{certificate_id}/pdf` | 9 | viewer+ / certificates:read |
| POST | `/certificates/{certificate_id}/revoke` | 9 | admin+ / certificates:revoke |
| POST | `/certificates/{certificate_id}/reissue` | 9 | admin+ |
| POST | `/batches/{batch_id}/exports` | 9 | viewer+ / certificates:read |
| GET | `/jobs/{job_id}` | 9 | viewer+ / batches:read |
| POST | `/jobs/{job_id}/retry` | 9 | editor+ / certificates:issue |
| POST | `/jobs/{job_id}/cancel` | 9 | editor+ |
| GET | `/exports/{job_id}` | 9 | viewer+ / certificates:read |
| GET | `/verify/{token}` | 11 | public |
| POST | `/batches/{batch_id}/emails` | 11 | admin+ |
| GET | `/webhooks` | 11 | admin+ / webhooks:manage |
| POST | `/webhooks` | 11 | admin+ / webhooks:manage |
| DELETE | `/webhooks/{webhook_id}` | 11 | admin+ / webhooks:manage |
| GET | `/webhooks/{webhook_id}/deliveries` | 11 | admin+ / webhooks:manage |
| POST | `/batches/{batch_id}/summaries` | 13 | editor+ |
| GET | `/participants/{participant_id}/summary` | 13 | viewer+ |
| POST | `/participants/{participant_id}/summary/review` | 13 | editor+ |
| GET | `/usage` | 11 | admin+ |

## Authentication context

### GET `/me`
- **Purpose:** Who am I, my organisations or key scopes
- **Auth:** JWT or API key
- **Permission:** any
- **Request:** no body
- **Response:** 200 `MeOut`
- **Validation:** Upserts profile from verified JWT claims
- **Errors:** 401 `unauthenticated`
Response 200
```json
{"principal": "user", "user_id": "11111111-1111-4111-8111-111111111111", "email": "a@example.com", "organisations": [{"id": "11111111-1111-4111-8111-111111111111", "name": "College Tech Club", "slug": "tech-club", "role": "owner", "verify_show_name": true}]}
```


## Organisations and members

### GET `/organisations`
- **Purpose:** List my organisations
- **Auth:** JWT
- **Permission:** member
- **Request:** no body
- **Response:** 200 `Page[Organisation]`
- **Validation:** -
- **Errors:** 401 `unauthenticated`
Response 200
```json
{"items": [{"id": "11111111-1111-4111-8111-111111111111", "name": "College Tech Club", "slug": "tech-club", "role": "owner", "verify_show_name": true}]}
```


### POST `/organisations`
- **Purpose:** Create organisation; caller becomes owner
- **Auth:** JWT
- **Permission:** signed in
- **Request:** `OrganisationCreate`
- **Response:** 201 `Organisation`
- **Validation:** Slug unique, lowercase
- **Errors:** 401 `unauthenticated`, 409 `conflict`, 422 `validation_failed`
Request
```json
{"name": "College Tech Club", "slug": "tech-club"}
```
Response 201
```json
{"id": "11111111-1111-4111-8111-111111111111", "name": "College Tech Club", "slug": "tech-club", "role": "owner", "verify_show_name": true}
```


### PATCH `/organisations/{org_id}`
- **Purpose:** Update name and disclosure setting
- **Auth:** JWT
- **Permission:** admin+
- **Request:** `OrganisationUpdate`
- **Response:** 200 `Organisation`
- **Validation:** At least one field
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 422 `validation_failed`
Request
```json
{"verify_show_name": false}
```
Response 200
```json
{"id": "11111111-1111-4111-8111-111111111111", "name": "College Tech Club", "slug": "tech-club", "role": "owner", "verify_show_name": false}
```


### GET `/members`
- **Purpose:** List members
- **Auth:** JWT
- **Permission:** viewer+
- **Request:** no body
- **Response:** 200 `Page[Member]`
- **Validation:** -
- **Errors:** 401 `unauthenticated`, 403 `forbidden`
Response 200
```json
{"items": [{"user_id": "11111111-1111-4111-8111-111111111111", "email": "a@example.com", "role": "owner"}]}
```


### POST `/invitations`
- **Purpose:** Invite a member; returns a one-time link
- **Auth:** JWT
- **Permission:** admin+
- **Request:** `InviteCreate`
- **Response:** 201 `InviteOut`
- **Validation:** Cannot invite as owner; replaces an open invite
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 409 `conflict`, 422 `validation_failed`
Request
```json
{"email": "b@example.com", "role": "editor"}
```
Response 201
```json
{"id": "11111111-1111-4111-8111-111111111111", "email": "b@example.com", "role": "editor", "expires_at": "2027-01-15T10:30:00Z", "accept_url": "https://certchain.example/invite?token=..."}
```


### POST `/invitations/accept`
- **Purpose:** Accept an invite
- **Auth:** JWT
- **Permission:** invited email
- **Request:** `InviteAccept`
- **Response:** 200 `Organisation`
- **Validation:** Token unused, unexpired, email matches
- **Errors:** 401 `unauthenticated`, 404 `not_found`, 422 `validation_failed`
Request
```json
{"token": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}
```
Response 200
```json
{"id": "11111111-1111-4111-8111-111111111111", "name": "College Tech Club", "slug": "tech-club", "role": "editor", "verify_show_name": true}
```


### PATCH `/members/{user_id}`
- **Purpose:** Change role
- **Auth:** JWT
- **Permission:** admin+ (owner for owner role)
- **Request:** `MemberUpdate`
- **Response:** 200 `Member`
- **Validation:** Organisation keeps one owner
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`
Request
```json
{"role": "admin"}
```
Response 200
```json
{"user_id": "11111111-1111-4111-8111-111111111111", "email": "b@example.com", "role": "admin"}
```


### DELETE `/members/{user_id}`
- **Purpose:** Remove member or leave
- **Auth:** JWT
- **Permission:** admin+ or self
- **Request:** no body
- **Response:** 204 `Empty`
- **Validation:** Organisation keeps one owner
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`
Response 204: empty body.


## API keys

### GET `/api-keys`
- **Purpose:** List keys (never the secret)
- **Auth:** JWT
- **Permission:** admin+
- **Request:** no body
- **Response:** 200 `Page[ApiKeyOut]`
- **Validation:** -
- **Errors:** 401 `unauthenticated`, 403 `forbidden`
Response 200
```json
{"items": [{"id": "11111111-1111-4111-8111-111111111111", "name": "Devfolio sync", "prefix": "cc_live_ab12", "scopes": ["batches:write", "certificates:issue"]}]}
```


### POST `/api-keys`
- **Purpose:** Create key; secret shown once
- **Auth:** JWT
- **Permission:** admin+
- **Request:** `ApiKeyCreate`
- **Response:** 201 `ApiKeyCreated`
- **Validation:** At least one scope; store SHA-256 only
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 422 `validation_failed`
Request
```json
{"name": "Devfolio sync", "scopes": ["batches:write", "certificates:issue"]}
```
Response 201
```json
{"id": "11111111-1111-4111-8111-111111111111", "name": "Devfolio sync", "prefix": "cc_live_ab12", "scopes": ["batches:write", "certificates:issue"], "key": "cc_live_ab12..."}
```


### DELETE `/api-keys/{key_id}`
- **Purpose:** Revoke a key
- **Auth:** JWT
- **Permission:** admin+
- **Request:** no body
- **Response:** 204 `Empty`
- **Validation:** Effective on the next request. Rotate = create, switch, revoke
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`
Response 204: empty body.


## Events

### GET `/events`
- **Purpose:** List events (cursor, status filter)
- **Auth:** JWT or API key
- **Permission:** viewer+ / events:read
- **Request:** no body
- **Response:** 200 `Page[EventOut]`
- **Validation:** limit 1-100
- **Errors:** 401 `unauthenticated`, 403 `forbidden`
Response 200
```json
{"items": [{"name": "HackAmrita", "starts_on": "2027-01-10", "issuer_name": "Dr. Example", "issuer_title": "Faculty Coordinator", "id": "11111111-1111-4111-8111-111111111111", "status": "draft"}]}
```


### POST `/events`
- **Purpose:** Create event
- **Auth:** JWT or API key
- **Permission:** editor+ / events:write
- **Request:** `EventCreate`
- **Response:** 201 `EventOut`
- **Validation:** ends_on >= starts_on
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 422 `validation_failed`
Request
```json
{"name": "HackAmrita", "starts_on": "2027-01-10", "issuer_name": "Dr. Example", "issuer_title": "Faculty Coordinator"}
```
Response 201
```json
{"name": "HackAmrita", "starts_on": "2027-01-10", "issuer_name": "Dr. Example", "issuer_title": "Faculty Coordinator", "id": "11111111-1111-4111-8111-111111111111", "status": "draft"}
```


### GET `/events/{event_id}`
- **Purpose:** Read event
- **Auth:** JWT or API key
- **Permission:** viewer+ / events:read
- **Request:** no body
- **Response:** 200 `EventOut`
- **Validation:** -
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`
Response 200
```json
{"name": "HackAmrita", "starts_on": "2027-01-10", "issuer_name": "Dr. Example", "issuer_title": "Faculty Coordinator", "id": "11111111-1111-4111-8111-111111111111", "status": "draft"}
```


### PATCH `/events/{event_id}`
- **Purpose:** Update or archive event
- **Auth:** JWT or API key
- **Permission:** editor+ / events:write
- **Request:** `EventUpdate`
- **Response:** 200 `EventOut`
- **Validation:** Issued certificates keep their snapshot; there is no delete
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 422 `validation_failed`
Request
```json
{"status": "archived"}
```
Response 200
```json
{"name": "HackAmrita", "starts_on": "2027-01-10", "issuer_name": "Dr. Example", "issuer_title": "Faculty Coordinator", "id": "11111111-1111-4111-8111-111111111111", "status": "archived"}
```


## Templates and versions

### POST `/uploads/template-background`
- **Purpose:** Get a signed upload URL
- **Auth:** JWT
- **Permission:** editor+
- **Request:** `UploadRequest`
- **Response:** 201 `UploadOut`
- **Validation:** PNG/JPEG, <= 10 MB; path is <org_id>/<uuid>
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 413 `too_large`, 422 `validation_failed`
Request
```json
{"content_type": "image/png", "size_bytes": 500000}
```
Response 201
```json
{"upload_url": "https://storage.example/upload", "path": "11111111-1111-4111-8111-111111111111/22222222-2222-4222-8222-222222222222.png"}
```


### GET `/templates`
- **Purpose:** List templates
- **Auth:** JWT or API key
- **Permission:** viewer+ / templates:read
- **Request:** no body
- **Response:** 200 `Page[TemplateOut]`
- **Validation:** -
- **Errors:** 401 `unauthenticated`, 403 `forbidden`
Response 200
```json
{"items": [{"id": "11111111-1111-4111-8111-111111111111", "name": "Winner", "current_version": 1}]}
```


### POST `/templates`
- **Purpose:** Create template shell
- **Auth:** JWT
- **Permission:** editor+
- **Request:** `TemplateCreate`
- **Response:** 201 `TemplateOut`
- **Validation:** event_id in same organisation
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 422 `validation_failed`
Request
```json
{"name": "Winner"}
```
Response 201
```json
{"id": "11111111-1111-4111-8111-111111111111", "name": "Winner", "current_version": 0}
```


### GET `/templates/{template_id}`
- **Purpose:** Template with latest version
- **Auth:** JWT or API key
- **Permission:** viewer+ / templates:read
- **Request:** no body
- **Response:** 200 `TemplateOut`
- **Validation:** -
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`
Response 200
```json
{"id": "11111111-1111-4111-8111-111111111111", "name": "Winner", "current_version": 1, "latest": {"id": "22222222-2222-4222-8222-222222222222", "version": 1, "width_px": 3508, "height_px": 2480, "layout": {"schema_version": 1, "fields": [{"key": "recipient_name", "x": 15, "y": 40, "width": 70, "height": 10, "font_size": 6}, {"key": "qr_code", "x": 84, "y": 78, "width": 9, "height": 13}]}, "background_url": "https://storage.example/signed"}}
```


### POST `/templates/{template_id}/versions`
- **Purpose:** Save layout as a new immutable version
- **Auth:** JWT
- **Permission:** editor+
- **Request:** `VersionCreate`
- **Response:** 201 `VersionOut`
- **Validation:** Server reads real image size; path must start with org id
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`, 422 `validation_failed`
Request
```json
{"background_path": "11111111-1111-4111-8111-111111111111/22222222-2222-4222-8222-222222222222.png", "layout": {"schema_version": 1, "fields": [{"key": "recipient_name", "x": 15, "y": 40, "width": 70, "height": 10, "font_size": 6}, {"key": "qr_code", "x": 84, "y": 78, "width": 9, "height": 13}]}, "base_version": 0}
```
Response 201
```json
{"id": "22222222-2222-4222-8222-222222222222", "version": 1, "width_px": 3508, "height_px": 2480, "layout": {"schema_version": 1, "fields": [{"key": "recipient_name", "x": 15, "y": 40, "width": 70, "height": 10, "font_size": 6}, {"key": "qr_code", "x": 84, "y": 78, "width": 9, "height": 13}]}, "background_url": "https://storage.example/signed"}
```


### GET `/templates/{template_id}/versions`
- **Purpose:** Version history
- **Auth:** JWT or API key
- **Permission:** viewer+ / templates:read
- **Request:** no body
- **Response:** 200 `Page[VersionOut]`
- **Validation:** -
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`
Response 200
```json
{"items": [{"id": "22222222-2222-4222-8222-222222222222", "version": 1, "width_px": 3508, "height_px": 2480, "layout": {"schema_version": 1, "fields": [{"key": "recipient_name", "x": 15, "y": 40, "width": 70, "height": 10, "font_size": 6}, {"key": "qr_code", "x": 84, "y": 78, "width": 9, "height": 13}]}, "background_url": "https://storage.example/signed"}]}
```


### DELETE `/templates/{template_id}`
- **Purpose:** Archive template
- **Auth:** JWT
- **Permission:** admin+
- **Request:** no body
- **Response:** 204 `Empty`
- **Validation:** Sets archived_at; versions remain
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`
Response 204: empty body.


## Batches, participant import and validation

### POST `/batches`
- **Purpose:** Create batch
- **Auth:** JWT or API key
- **Permission:** editor+ / batches:write
- **Request:** `BatchCreate`
- **Response:** 201 `BatchOut`
- **Validation:** Event not archived
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`, 422 `validation_failed`
Request
```json
{"event_id": "22222222-2222-4222-8222-222222222222", "name": "Winners"}
```
Response 201
```json
{"id": "11111111-1111-4111-8111-111111111111", "event_id": "22222222-2222-4222-8222-222222222222", "name": "Winners", "status": "draft", "counts": {"valid": 0}, "mapping": {}}
```


### GET `/batches`
- **Purpose:** List batches (event_id, status filters)
- **Auth:** JWT or API key
- **Permission:** viewer+ / batches:read
- **Request:** no body
- **Response:** 200 `Page[BatchOut]`
- **Validation:** -
- **Errors:** 401 `unauthenticated`, 403 `forbidden`
Response 200
```json
{"items": [{"id": "11111111-1111-4111-8111-111111111111", "event_id": "22222222-2222-4222-8222-222222222222", "name": "Winners", "status": "draft", "counts": {"valid": 0}, "mapping": {}}]}
```


### GET `/batches/{batch_id}`
- **Purpose:** Batch with counts
- **Auth:** JWT or API key
- **Permission:** viewer+ / batches:read
- **Request:** no body
- **Response:** 200 `BatchOut`
- **Validation:** -
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`
Response 200
```json
{"id": "11111111-1111-4111-8111-111111111111", "event_id": "22222222-2222-4222-8222-222222222222", "name": "Winners", "status": "draft", "counts": {"valid": 0}, "mapping": {}}
```


### POST `/batches/{batch_id}/participants`
- **Purpose:** Import rows (upsert by external_id)
- **Auth:** JWT or API key
- **Permission:** editor+ / batches:write
- **Request:** `ParticipantImport`
- **Response:** 200 `ImportOut`
- **Validation:** <= 1000 rows; batch in draft or review; bad rows are stored as invalid, not rejected
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`, 413 `too_large`, 422 `validation_failed`
Request
```json
{"participants": [{"external_id": "participant_001", "name": "Student A", "email": "a@example.com", "category": "winner", "rank": "1"}]}
```
Response 200
```json
{"received": 1, "created": 1, "updated": 0, "counts": {"valid": 1}}
```


### GET `/batches/{batch_id}/participants`
- **Purpose:** Rows with issues (status filter)
- **Auth:** JWT or API key
- **Permission:** viewer+ / batches:read
- **Request:** no body
- **Response:** 200 `Page[ParticipantOut]`
- **Validation:** This is also the row-error report
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`
Response 200
```json
{"items": [{"id": "11111111-1111-4111-8111-111111111111", "external_id": "participant_001", "name": "Student A", "email": "a@example.com", "category": "winner", "rank": "1", "status": "valid", "issues": []}]}
```


### PATCH `/participants/{participant_id}`
- **Purpose:** Correct or exclude a row
- **Auth:** JWT
- **Permission:** editor+
- **Request:** `ParticipantUpdate`
- **Response:** 200 `ParticipantOut`
- **Validation:** Re-validates the batch; returns batch to review
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`, 422 `validation_failed`
Request
```json
{"name": "Student A"}
```
Response 200
```json
{"id": "11111111-1111-4111-8111-111111111111", "external_id": "participant_001", "name": "Student A", "email": "a@example.com", "category": "winner", "rank": "1", "status": "valid", "issues": []}
```


### POST `/batches/{batch_id}/validate`
- **Purpose:** Re-run validation and duplicate detection
- **Auth:** JWT or API key
- **Permission:** editor+ / batches:write
- **Request:** no body
- **Response:** 200 `ImportOut`
- **Validation:** Never edits official values
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`
Response 200
```json
{"received": 1, "created": 0, "updated": 0, "counts": {"valid": 1}}
```


### PUT `/batches/{batch_id}/templates`
- **Purpose:** Map categories to template versions
- **Auth:** JWT or API key
- **Permission:** editor+ / batches:write
- **Request:** `TemplateMapping`
- **Response:** 200 `BatchOut`
- **Validation:** Versions in same organisation
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`, 422 `validation_failed`
Request
```json
{"mapping": {"winner": "22222222-2222-4222-8222-222222222222"}}
```
Response 200
```json
{"id": "11111111-1111-4111-8111-111111111111", "event_id": "22222222-2222-4222-8222-222222222222", "name": "Winners", "status": "draft", "counts": {"valid": 0}, "mapping": {"winner": "22222222-2222-4222-8222-222222222222"}}
```


### POST `/batches/{batch_id}/approve`
- **Purpose:** Human approval of the clean data set
- **Auth:** JWT
- **Permission:** editor+
- **Request:** no body
- **Response:** 200 `BatchOut`
- **Validation:** No invalid rows left; every category mapped
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`
Response 200
```json
{"id": "11111111-1111-4111-8111-111111111111", "event_id": "22222222-2222-4222-8222-222222222222", "name": "Winners", "status": "approved", "counts": {"valid": 0}, "mapping": {"winner": "22222222-2222-4222-8222-222222222222"}}
```


## Certificates and bulk generation

### POST `/batches/{batch_id}/generate`
- **Purpose:** Queue generation for an approved batch
- **Auth:** JWT or API key
- **Permission:** editor+ / certificates:issue
- **Request:** no body
- **Response:** 202 `JobAccepted`
- **Validation:** Requires Idempotency-Key header. Batch approved, or retrying failed rows
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`, 429 `rate_limited`
Response 202
```json
{"job_id": "11111111-1111-4111-8111-111111111111", "batch_id": "22222222-2222-4222-8222-222222222222", "status": "queued", "total": 1, "status_url": "/api/v1/jobs/11111111-1111-4111-8111-111111111111"}
```


### POST `/certificates/batch`
- **Purpose:** One-call bulk issue for integrations
- **Auth:** JWT or API key
- **Permission:** editor+ / certificates:issue + batches:write
- **Request:** `BulkIssue`
- **Response:** 202 `JobAccepted`
- **Validation:** Requires Idempotency-Key header. Any invalid row rejects the whole request with row errors
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`, 413 `too_large`, 422 `validation_failed`, 429 `rate_limited`
Request
```json
{"event_id": "22222222-2222-4222-8222-222222222222", "name": "API batch", "mapping": {"winner": "22222222-2222-4222-8222-222222222222"}, "recipients": [{"external_id": "participant_001", "name": "Student A", "email": "a@example.com", "category": "winner", "rank": "1"}]}
```
Response 202
```json
{"job_id": "11111111-1111-4111-8111-111111111111", "batch_id": "22222222-2222-4222-8222-222222222222", "status": "queued", "total": 1, "status_url": "/api/v1/jobs/11111111-1111-4111-8111-111111111111"}
```


### POST `/certificates`
- **Purpose:** Issue one certificate
- **Auth:** JWT or API key
- **Permission:** editor+ / certificates:issue + batches:write
- **Request:** `SingleIssue`
- **Response:** 202 `JobAccepted`
- **Validation:** Requires Idempotency-Key header. Same pipeline as bulk
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`, 422 `validation_failed`, 429 `rate_limited`
Request
```json
{"event_id": "22222222-2222-4222-8222-222222222222", "template_version_id": "22222222-2222-4222-8222-222222222222", "recipient": {"external_id": "participant_001", "name": "Student A", "email": "a@example.com", "category": "winner", "rank": "1"}}
```
Response 202
```json
{"job_id": "11111111-1111-4111-8111-111111111111", "batch_id": "22222222-2222-4222-8222-222222222222", "status": "queued", "total": 1, "status_url": "/api/v1/jobs/11111111-1111-4111-8111-111111111111"}
```


### GET `/certificates`
- **Purpose:** Search history (q, batch_id, event_id, status, category, date range)
- **Auth:** JWT or API key
- **Permission:** viewer+ / certificates:read
- **Request:** no body
- **Response:** 200 `Page[CertificateOut]`
- **Validation:** q >= 2 characters; limit 1-100
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 422 `validation_failed`
Response 200
```json
{"items": [{"id": "11111111-1111-4111-8111-111111111111", "number": "CC-7F3K-9Q2M", "batch_id": "22222222-2222-4222-8222-222222222222", "recipient_name": "Student A", "category": "winner", "status": "issued", "issued_at": "2027-01-15T10:30:00Z", "verification_url": "https://certchain.example/verify/TOKEN"}]}
```


### GET `/certificates/{certificate_id}`
- **Purpose:** Certificate detail
- **Auth:** JWT or API key
- **Permission:** viewer+ / certificates:read
- **Request:** no body
- **Response:** 200 `CertificateOut`
- **Validation:** -
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`
Response 200
```json
{"id": "11111111-1111-4111-8111-111111111111", "number": "CC-7F3K-9Q2M", "batch_id": "22222222-2222-4222-8222-222222222222", "recipient_name": "Student A", "category": "winner", "status": "issued", "issued_at": "2027-01-15T10:30:00Z", "verification_url": "https://certchain.example/verify/TOKEN"}
```


### GET `/certificates/{certificate_id}/pdf`
- **Purpose:** Short-lived download URL
- **Auth:** JWT or API key
- **Permission:** viewer+ / certificates:read
- **Request:** no body
- **Response:** 200 `DownloadOut`
- **Validation:** Issued or revoked only; TTL 5 minutes
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`
Response 200
```json
{"url": "https://storage.example/signed", "expires_at": "2027-01-15T10:30:00Z"}
```


### POST `/certificates/{certificate_id}/revoke`
- **Purpose:** Revoke
- **Auth:** JWT or API key
- **Permission:** admin+ / certificates:revoke
- **Request:** `RevokeIn`
- **Response:** 200 `CertificateOut`
- **Validation:** Irreversible; already revoked returns 409
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`, 422 `validation_failed`
Request
```json
{"reason": "Wrong rank"}
```
Response 200
```json
{"id": "11111111-1111-4111-8111-111111111111", "number": "CC-7F3K-9Q2M", "batch_id": "22222222-2222-4222-8222-222222222222", "recipient_name": "Student A", "category": "winner", "status": "revoked", "issued_at": "2027-01-15T10:30:00Z", "verification_url": "https://certchain.example/verify/TOKEN", "revoked_at": "2027-01-15T10:30:00Z"}
```


### POST `/certificates/{certificate_id}/reissue`
- **Purpose:** Revoke and issue a corrected copy
- **Auth:** JWT
- **Permission:** admin+
- **Request:** `ReissueIn`
- **Response:** 202 `JobAccepted`
- **Validation:** Requires Idempotency-Key header. New certificate has replaces_id
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`, 422 `validation_failed`
Request
```json
{"reason": "Name spelling", "name": "Student A."}
```
Response 202
```json
{"job_id": "11111111-1111-4111-8111-111111111111", "batch_id": "22222222-2222-4222-8222-222222222222", "status": "queued", "total": 1, "status_url": "/api/v1/jobs/11111111-1111-4111-8111-111111111111"}
```


### POST `/batches/{batch_id}/exports`
- **Purpose:** Queue ZIP or combined PDF
- **Auth:** JWT or API key
- **Permission:** viewer+ / certificates:read
- **Request:** `ExportIn`
- **Response:** 202 `JobAccepted`
- **Validation:** Revoked certificates excluded
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`
Request
```json
{"format": "pdf_zip"}
```
Response 202
```json
{"job_id": "11111111-1111-4111-8111-111111111111", "batch_id": "22222222-2222-4222-8222-222222222222", "status": "queued", "total": 1, "status_url": "/api/v1/jobs/11111111-1111-4111-8111-111111111111"}
```


## Generation jobs

### GET `/jobs/{job_id}`
- **Purpose:** Progress (poll every 2 s, back off to 10 s)
- **Auth:** JWT or API key
- **Permission:** viewer+ / batches:read
- **Request:** no body
- **Response:** 200 `JobOut`
- **Validation:** -
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`
Response 200
```json
{"id": "11111111-1111-4111-8111-111111111111", "kind": "generate", "status": "running", "total": 100, "succeeded": 70, "failed": 2}
```


### POST `/jobs/{job_id}/retry`
- **Purpose:** Retry only failed records
- **Auth:** JWT or API key
- **Permission:** editor+ / certificates:issue
- **Request:** no body
- **Response:** 202 `JobAccepted`
- **Validation:** Requires Idempotency-Key header. Job failed or partially_completed
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`
Response 202
```json
{"job_id": "11111111-1111-4111-8111-111111111111", "batch_id": "22222222-2222-4222-8222-222222222222", "status": "queued", "total": 1, "status_url": "/api/v1/jobs/11111111-1111-4111-8111-111111111111"}
```


### POST `/jobs/{job_id}/cancel`
- **Purpose:** Cancel; issued certificates stay issued
- **Auth:** JWT
- **Permission:** editor+
- **Request:** no body
- **Response:** 200 `JobOut`
- **Validation:** Checked between certificates
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`
Response 200
```json
{"id": "11111111-1111-4111-8111-111111111111", "kind": "generate", "status": "cancelled", "total": 100, "succeeded": 10, "failed": 0}
```


### GET `/exports/{job_id}`
- **Purpose:** Signed URL for a finished export
- **Auth:** JWT or API key
- **Permission:** viewer+ / certificates:read
- **Request:** no body
- **Response:** 200 `DownloadOut`
- **Validation:** Job completed
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`
Response 200
```json
{"url": "https://storage.example/signed", "expires_at": "2027-01-15T10:30:00Z"}
```


## Verification, email and webhooks

### GET `/verify/{token}`
- **Purpose:** Public verification
- **Auth:** none
- **Permission:** public
- **Request:** no body
- **Response:** 200 `VerifyOut`
- **Validation:** 30/min/IP; unknown or malformed token gives 404; Cache-Control: no-store
- **Errors:** 404 `not_found`, 429 `rate_limited`
Response 200
```json
{"status": "valid", "certificate_number": "CC-7F3K-9Q2M", "organisation": "College Tech Club", "event_name": "HackAmrita", "issuer_name": "Dr. Example", "event_date": "2027-01-10", "issued_at": "2027-01-15T10:30:00Z", "recipient_name": "Student A", "category": "winner", "rank": "1"}
```


### POST `/batches/{batch_id}/emails`
- **Purpose:** Queue certificate emails
- **Auth:** JWT
- **Permission:** admin+
- **Request:** `EmailIn`
- **Response:** 202 `JobAccepted`
- **Validation:** Requires Idempotency-Key header. Issued certificates with an email, this batch only; content is server-built
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`, 429 `rate_limited`
Request
```json
{}
```
Response 202
```json
{"job_id": "11111111-1111-4111-8111-111111111111", "batch_id": "22222222-2222-4222-8222-222222222222", "status": "queued", "total": 1, "status_url": "/api/v1/jobs/11111111-1111-4111-8111-111111111111"}
```


### GET `/webhooks`
- **Purpose:** List webhooks
- **Auth:** JWT or API key
- **Permission:** admin+ / webhooks:manage
- **Request:** no body
- **Response:** 200 `Page[WebhookOut]`
- **Validation:** -
- **Errors:** 401 `unauthenticated`, 403 `forbidden`
Response 200
```json
{"items": [{"id": "11111111-1111-4111-8111-111111111111", "url": "https://organiser.example/hooks", "events": ["job.completed"], "active": true}]}
```


### POST `/webhooks`
- **Purpose:** Register webhook; secret shown once
- **Auth:** JWT or API key
- **Permission:** admin+ / webhooks:manage
- **Request:** `WebhookCreate`
- **Response:** 201 `WebhookCreated`
- **Validation:** https only; public IP only
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 422 `validation_failed`
Request
```json
{"url": "https://organiser.example/hooks", "events": ["job.completed"]}
```
Response 201
```json
{"id": "11111111-1111-4111-8111-111111111111", "url": "https://organiser.example/hooks", "events": ["job.completed"], "active": true, "secret": "whsec_..."}
```


### DELETE `/webhooks/{webhook_id}`
- **Purpose:** Remove webhook
- **Auth:** JWT or API key
- **Permission:** admin+ / webhooks:manage
- **Request:** no body
- **Response:** 204 `Empty`
- **Validation:** -
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`
Response 204: empty body.


### GET `/webhooks/{webhook_id}/deliveries`
- **Purpose:** Delivery attempts
- **Auth:** JWT or API key
- **Permission:** admin+ / webhooks:manage
- **Request:** no body
- **Response:** 200 `Page[DeliveryOut]`
- **Validation:** -
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`
Response 200
```json
{"items": [{"id": "11111111-1111-4111-8111-111111111111", "event_type": "job.completed", "status": "delivered", "attempts": 1, "response_code": 200}]}
```


## Project summaries (optional, P1)

### POST `/batches/{batch_id}/summaries`
- **Purpose:** Queue summary drafts
- **Auth:** JWT
- **Permission:** editor+
- **Request:** `SummaryRequest`
- **Response:** 202 `JobAccepted`
- **Validation:** Requires Idempotency-Key header. Only rows with project data
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`, 429 `rate_limited`, 503 `dependency_unavailable`
Request
```json
{"participant_ids": ["11111111-1111-4111-8111-111111111111"]}
```
Response 202
```json
{"job_id": "11111111-1111-4111-8111-111111111111", "batch_id": "22222222-2222-4222-8222-222222222222", "status": "queued", "total": 1, "status_url": "/api/v1/jobs/11111111-1111-4111-8111-111111111111"}
```


### GET `/participants/{participant_id}/summary`
- **Purpose:** Read draft and state
- **Auth:** JWT
- **Permission:** viewer+
- **Request:** no body
- **Response:** 200 `SummaryOut`
- **Validation:** -
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`
Response 200
```json
{"participant_id": "11111111-1111-4111-8111-111111111111", "summary": "An image analysis app.", "status": "pending_review"}
```


### POST `/participants/{participant_id}/summary/review`
- **Purpose:** Approve (optionally edited) or reject
- **Auth:** JWT
- **Permission:** editor+
- **Request:** `SummaryReview`
- **Response:** 200 `SummaryOut`
- **Validation:** Only approved text is ever printed
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 404 `not_found`, 409 `conflict`, 422 `validation_failed`
Request
```json
{"decision": "approve"}
```
Response 200
```json
{"participant_id": "11111111-1111-4111-8111-111111111111", "summary": "An image analysis app.", "status": "approved"}
```


## Usage

### GET `/usage`
- **Purpose:** Issuance counts for a month
- **Auth:** JWT or API key
- **Permission:** admin+
- **Request:** no body
- **Response:** 200 `UsageOut`
- **Validation:** period=YYYY-MM
- **Errors:** 401 `unauthenticated`, 403 `forbidden`, 422 `validation_failed`
Response 200
```json
{"period": "2027-01", "certificates_issued": 120, "certificates_revoked": 1, "by_category": {"winner": 3}}
```


## Webhook signature and retries
Headers: `X-CertChain-Event-Id`, `X-CertChain-Timestamp` (unix seconds), `X-CertChain-Signature: v1=<hex HMAC-SHA256(secret, timestamp + "." + raw_body)>`. Receivers reject timestamps older than 5 minutes and deduplicate by event id. Delivery: 5 s timeout, no redirects, 2xx = delivered; retry after 1 min, 5 min, 30 min, 2 h, 12 h, then `failed`. Payloads carry ids and URLs, never names or emails.
```json
{"event":"job.completed","event_id":"...","created_at":"2027-01-15T10:30:00Z","data":{"job_id":"...","batch_id":"...","succeeded":99,"failed":1}}
```
