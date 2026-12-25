# API examples

Placeholders (ids, tokens, URLs) are illustrative. Base URL `http://localhost:8000/api/v1`.

## GET /me
```bash
curl -X GET "$API/me" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## GET /organisations
```bash
curl -X GET "$API/organisations" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## POST /organisations
```bash
curl -X POST "$API/organisations" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"name": "College Tech Club", "slug": "tech-club"}'
```

## PATCH /organisations/{org_id}
```bash
curl -X PATCH "$API/organisations/{org_id}" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"verify_show_name": false}'
```

## GET /members
```bash
curl -X GET "$API/members" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## POST /invitations
```bash
curl -X POST "$API/invitations" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"email": "b@example.com", "role": "editor"}'
```

## POST /invitations/accept
```bash
curl -X POST "$API/invitations/accept" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"token": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"}'
```

## PATCH /members/{user_id}
```bash
curl -X PATCH "$API/members/{user_id}" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"role": "admin"}'
```

## DELETE /members/{user_id}
```bash
curl -X DELETE "$API/members/{user_id}" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## GET /api-keys
```bash
curl -X GET "$API/api-keys" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## POST /api-keys
```bash
curl -X POST "$API/api-keys" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"name": "Devfolio sync", "scopes": ["batches:write", "certificates:issue"]}'
```

## DELETE /api-keys/{key_id}
```bash
curl -X DELETE "$API/api-keys/{key_id}" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## GET /events
```bash
curl -X GET "$API/events" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## POST /events
```bash
curl -X POST "$API/events" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"name": "HackAmrita", "starts_on": "2027-01-10", "issuer_name": "Dr. Example", "issuer_title": "Faculty Coordinator"}'
```

## GET /events/{event_id}
```bash
curl -X GET "$API/events/{event_id}" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## PATCH /events/{event_id}
```bash
curl -X PATCH "$API/events/{event_id}" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"status": "archived"}'
```

## POST /uploads/template-background
```bash
curl -X POST "$API/uploads/template-background" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"content_type": "image/png", "size_bytes": 500000}'
```

## GET /templates
```bash
curl -X GET "$API/templates" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## POST /templates
```bash
curl -X POST "$API/templates" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"name": "Winner"}'
```

## GET /templates/{template_id}
```bash
curl -X GET "$API/templates/{template_id}" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## POST /templates/{template_id}/versions
```bash
curl -X POST "$API/templates/{template_id}/versions" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"background_path": "11111111-1111-4111-8111-111111111111/22222222-2222-4222-8222-222222222222.png", "layout": {"schema_version": 1, "fields": [{"key": "recipient_name", "x": 15, "y": 40, "width": 70, "height": 10, "font_size": 6}, {"key": "qr_code", "x": 84, "y": 78, "width": 9, "height": 13}]}, "base_version": 0}'
```

## GET /templates/{template_id}/versions
```bash
curl -X GET "$API/templates/{template_id}/versions" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## DELETE /templates/{template_id}
```bash
curl -X DELETE "$API/templates/{template_id}" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## POST /batches
```bash
curl -X POST "$API/batches" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"event_id": "22222222-2222-4222-8222-222222222222", "name": "Winners"}'
```

## GET /batches
```bash
curl -X GET "$API/batches" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## GET /batches/{batch_id}
```bash
curl -X GET "$API/batches/{batch_id}" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## POST /batches/{batch_id}/participants
```bash
curl -X POST "$API/batches/{batch_id}/participants" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"participants": [{"external_id": "participant_001", "name": "Student A", "email": "a@example.com", "category": "winner", "rank": "1"}]}'
```

## GET /batches/{batch_id}/participants
```bash
curl -X GET "$API/batches/{batch_id}/participants" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## PATCH /participants/{participant_id}
```bash
curl -X PATCH "$API/participants/{participant_id}" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"name": "Student A"}'
```

## POST /batches/{batch_id}/validate
```bash
curl -X POST "$API/batches/{batch_id}/validate" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## PUT /batches/{batch_id}/templates
```bash
curl -X PUT "$API/batches/{batch_id}/templates" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"mapping": {"winner": "22222222-2222-4222-8222-222222222222"}}'
```

## POST /batches/{batch_id}/approve
```bash
curl -X POST "$API/batches/{batch_id}/approve" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## POST /batches/{batch_id}/generate
```bash
curl -X POST "$API/batches/{batch_id}/generate" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H "Idempotency-Key: event-batch-001"
```

## POST /certificates/batch
```bash
curl -X POST "$API/certificates/batch" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H "Idempotency-Key: event-batch-001" -H 'Content-Type: application/json' -d '{"event_id": "22222222-2222-4222-8222-222222222222", "name": "API batch", "mapping": {"winner": "22222222-2222-4222-8222-222222222222"}, "recipients": [{"external_id": "participant_001", "name": "Student A", "email": "a@example.com", "category": "winner", "rank": "1"}]}'
```

## POST /certificates
```bash
curl -X POST "$API/certificates" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H "Idempotency-Key: event-batch-001" -H 'Content-Type: application/json' -d '{"event_id": "22222222-2222-4222-8222-222222222222", "template_version_id": "22222222-2222-4222-8222-222222222222", "recipient": {"external_id": "participant_001", "name": "Student A", "email": "a@example.com", "category": "winner", "rank": "1"}}'
```

## GET /certificates
```bash
curl -X GET "$API/certificates" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## GET /certificates/{certificate_id}
```bash
curl -X GET "$API/certificates/{certificate_id}" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## GET /certificates/{certificate_id}/pdf
```bash
curl -X GET "$API/certificates/{certificate_id}/pdf" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## POST /certificates/{certificate_id}/revoke
```bash
curl -X POST "$API/certificates/{certificate_id}/revoke" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"reason": "Wrong rank"}'
```

## POST /certificates/{certificate_id}/reissue
```bash
curl -X POST "$API/certificates/{certificate_id}/reissue" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H "Idempotency-Key: event-batch-001" -H 'Content-Type: application/json' -d '{"reason": "Name spelling", "name": "Student A."}'
```

## POST /batches/{batch_id}/exports
```bash
curl -X POST "$API/batches/{batch_id}/exports" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"format": "pdf_zip"}'
```

## GET /jobs/{job_id}
```bash
curl -X GET "$API/jobs/{job_id}" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## POST /jobs/{job_id}/retry
```bash
curl -X POST "$API/jobs/{job_id}/retry" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H "Idempotency-Key: event-batch-001"
```

## POST /jobs/{job_id}/cancel
```bash
curl -X POST "$API/jobs/{job_id}/cancel" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## GET /exports/{job_id}
```bash
curl -X GET "$API/exports/{job_id}" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## GET /verify/{token}
```bash
curl -X GET "$API/verify/{token}"
```

## POST /batches/{batch_id}/emails
```bash
curl -X POST "$API/batches/{batch_id}/emails" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H "Idempotency-Key: event-batch-001" -H 'Content-Type: application/json' -d '{}'
```

## GET /webhooks
```bash
curl -X GET "$API/webhooks" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## POST /webhooks
```bash
curl -X POST "$API/webhooks" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"url": "https://organiser.example/hooks", "events": ["job.completed"]}'
```

## DELETE /webhooks/{webhook_id}
```bash
curl -X DELETE "$API/webhooks/{webhook_id}" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## GET /webhooks/{webhook_id}/deliveries
```bash
curl -X GET "$API/webhooks/{webhook_id}/deliveries" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## POST /batches/{batch_id}/summaries
```bash
curl -X POST "$API/batches/{batch_id}/summaries" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H "Idempotency-Key: event-batch-001" -H 'Content-Type: application/json' -d '{"participant_ids": ["11111111-1111-4111-8111-111111111111"]}'
```

## GET /participants/{participant_id}/summary
```bash
curl -X GET "$API/participants/{participant_id}/summary" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```

## POST /participants/{participant_id}/summary/review
```bash
curl -X POST "$API/participants/{participant_id}/summary/review" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG" -H 'Content-Type: application/json' -d '{"decision": "approve"}'
```

## GET /usage
```bash
curl -X GET "$API/usage" -H "Authorization: Bearer $TOKEN" -H "X-Org-Id: $ORG"
```
