# Dashboard generation
```mermaid
sequenceDiagram
  autonumber
  actor O as Organiser
  participant S as Studio (Next.js)
  participant A as API (FastAPI)
  participant D as Postgres
  participant W as Worker
  O->>S: Approve batch, Generate
  S->>A: POST /batches/{id}/generate + Idempotency-Key
  A->>D: check role and state, insert job
  A-->>S: 202 job_id
  W->>D: app.claim_job (lease)
  W->>D: insert certificates (pending)
  W->>W: render PDF, upload
  W->>D: mark issued, update counters
  S->>A: GET /jobs/{id} (poll)
  A-->>S: progress
```
