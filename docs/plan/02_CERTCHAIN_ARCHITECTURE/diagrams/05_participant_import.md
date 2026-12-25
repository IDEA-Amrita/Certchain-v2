# Participant import and validation
```mermaid
sequenceDiagram
  autonumber
  actor O as Organiser
  participant S as Studio
  participant A as API
  participant D as Postgres
  O->>S: Choose CSV or XLSX, map columns
  S->>A: POST /batches/{id}/participants (rows)
  A->>A: normalise, validate, find duplicates
  A->>D: upsert by external_id
  A-->>S: counts
  S->>A: GET participants?status=invalid
  A-->>S: rows with issues
  O->>S: Correct a row
  S->>A: PATCH /participants/{id}
  O->>S: Approve
  S->>A: POST /batches/{id}/approve
  A->>D: status approved
```
