# Database architecture
SQL is authoritative: [DATABASE_SCHEMA.sql](../03_DATABASE_AND_API/DATABASE_SCHEMA.sql), [RLS_POLICIES.sql](../03_DATABASE_AND_API/RLS_POLICIES.sql). Columns, types, keys, checks and indexes are defined there. All ids are UUID unless noted; "org" means `org_id`, which scopes every tenant row.

| Table | Purpose | Key relationships and uniqueness | Access rule |
|---|---|---|---|
| profiles | user display data | = `auth.users.id` | self and fellow members, read only |
| organisations | tenant | unique slug | own org |
| memberships | user to org with role | PK (org, user); keeps one owner | org |
| invitations | pending members | unique token hash; one open invite per e-mail | org |
| api_keys | machine access | unique key hash | org |
| events | event and issuer | unique (id, org) | org |
| templates | named design | optional event | org |
| template_versions | immutable layout + background | unique (template, version) | org, insert only |
| batches | one issuing run | event | org |
| batch_templates | category to version | PK (batch, category) | org |
| participants | imported rows | unique (batch, external_id) | org |
| projects | project and summary | one per participant | org |
| certificates | issued record with snapshot | unique token hash; one live per (batch, participant) | org; no delete |
| jobs | queue | one active per (batch, kind) | org; claimed by function |
| webhooks, webhook_deliveries | notifications | unique (webhook, event) | org |
| email_deliveries | mail state | one open per certificate | org |
| idempotency_keys | safe retries | PK (org, key) | org |
| audit_logs | who did what | append only | org |
| usage_records | metering | unique (metric, ref) | org |

**Certificate snapshot keys:** `organisation, event_name, event_date, issuer_name, issuer_title, recipient_name, category, rank, institution, project{title,summary,tech_stack,url}`. Verification reads the snapshot, so later edits never alter what was issued.
