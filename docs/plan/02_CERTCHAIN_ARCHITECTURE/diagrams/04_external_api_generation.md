# External API generation
```mermaid
sequenceDiagram
  autonumber
  participant C as Integration client
  participant A as API
  participant D as Postgres
  participant W as Worker
  C->>A: POST /certificates/batch (API key, Idempotency-Key)
  A->>D: app.resolve_api_key, check scopes
  A->>A: validate every row
  alt any row invalid
    A-->>C: 422 with row errors, nothing created
  else all valid
    A->>D: batch, participants, job (one transaction)
    A-->>C: 202 job_id
    W->>D: claim and process
    C->>A: GET /jobs/{id}
    A-->>C: status
  end
```
