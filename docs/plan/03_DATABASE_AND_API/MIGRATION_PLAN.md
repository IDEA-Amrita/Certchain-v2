# Migration plan
Migrations live in `supabase/migrations/` and are forward-only. Split `DATABASE_SCHEMA.sql` and `RLS_POLICIES.sql` in this order; a table's RLS ships in the same pull request as the table.

| # | File | Contents | Phase |
|---|---|---|---|
| 1 | `0001_foundation.sql` | extensions, schema `app`, enums, roles, `app.current_org` | 2 |
| 2 | `0002_identity.sql` | profiles, organisations, memberships, invitations, api_keys, owner guard, policies | 2 |
| 3 | `0003_catalogue.sql` | events, templates, template_versions, immutability trigger, policies | 2 |
| 4 | `0004_issuance.sql` | batches, batch_templates, participants, projects, certificates, jobs, policies | 2 |
| 5 | `0005_delivery_ops.sql` | webhooks, deliveries, emails, idempotency, audit, usage, policies | 2 |
| 6 | `0006_functions.sql` | security-definer functions and grants | 2 |
| 7 | `0007_storage.sql` | private buckets `templates`, `certificates`, `exports`; no policies for anon/authenticated (only the server's storage key reads or writes) | 5 |

Login roles are **not** created in migrations. Per environment, a senior runs `alter role app_api login password '...'` (same for `app_worker`) and stores the URL as a secret.

**Spike in Phase 0:** confirm on the chosen Supabase plan that custom login roles work through the pooler in transaction mode. `set_config(..., true)` is transaction-local, so it is safe there if every request uses one transaction.

**Also in Phase 2:** remove `public` from the Data API's exposed schemas. The revoke in `RLS_POLICIES.sql` is a second lock, not a replacement.

**Rollback:** write a new forward migration. Before production migrations take a backup and rehearse on staging.
