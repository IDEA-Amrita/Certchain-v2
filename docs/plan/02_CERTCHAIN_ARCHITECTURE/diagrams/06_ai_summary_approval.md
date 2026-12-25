# AI summary approval
```mermaid
sequenceDiagram
  autonumber
  actor O as Organiser
  participant A as API
  participant W as Worker
  participant M as LLM (Gemini)
  participant D as Postgres
  O->>A: POST /batches/{id}/summaries
  A->>D: summarise job
  W->>M: project fields only, no name or e-mail
  M-->>W: JSON draft
  W->>W: grounding checks
  W->>D: draft, pending_review
  O->>A: GET /participants/{id}/summary
  A-->>O: draft
  O->>A: POST summary/review (approve or edit)
  A->>D: approved, who and when
```
