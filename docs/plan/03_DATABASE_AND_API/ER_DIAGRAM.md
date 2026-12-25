# ER diagram
Every tenant table also carries `org_id`; composite foreign keys `(id, org_id)` stop cross-tenant references.

```mermaid
erDiagram
  profiles ||--o{ memberships : has
  organisations ||--o{ memberships : has
  organisations ||--o{ events : owns
  organisations ||--o{ templates : owns
  templates ||--o{ template_versions : versions
  events ||--o{ batches : has
  batches ||--o{ batch_templates : maps
  template_versions ||--o{ batch_templates : used_by
  batches ||--o{ participants : contains
  participants ||--o| projects : describes
  participants ||--o{ certificates : receives
  template_versions ||--o{ certificates : rendered_with
  batches ||--o{ jobs : runs
  certificates ||--o{ email_deliveries : sent_as
```

```mermaid
erDiagram
  organisations ||--o{ invitations : sends
  organisations ||--o{ api_keys : issues
  organisations ||--o{ webhooks : registers
  webhooks ||--o{ webhook_deliveries : attempts
  organisations ||--o{ idempotency_keys : records
  organisations ||--o{ audit_logs : logs
  organisations ||--o{ usage_records : meters
```
