# Database testing requirements
`tests/tenant_isolation.sql` is the starting suite. It passed on a local PostgreSQL 16 with stand-ins for Supabase's `auth` schema and roles; it has **not** been run on a real Supabase project.

Every migration must keep it green and extend it:
- each new tenant table: cross-tenant select, insert and update tests;
- `anon` and `authenticated` cannot read any table;
- composite foreign keys reject cross-organisation references;
- audit log and template versions reject updates;
- last owner cannot be removed (also test two concurrent demotions);
- job claim: one winner, reclaim after expiry, `failed` after max attempts;
- verification: pending hidden, revoked reported, name hidden when disabled.

CI: start Supabase locally, apply migrations, run the SQL tests with `psql -v ON_ERROR_STOP=1`.
