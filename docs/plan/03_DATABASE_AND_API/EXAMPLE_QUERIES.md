# Example queries
All run inside one transaction after `select set_config('app.org_id', :org, true), set_config('app.user_id', :user, true)`.

```sql
-- Certificate search, keyset pagination
select c.id, c.number, c.snapshot->>'recipient_name' as name, c.status, c.issued_at
from public.certificates c
where (c.created_at, c.id) < (:cursor_time, :cursor_id)
  and c.snapshot->>'recipient_name' ilike '%' || :escaped_q || '%'
order by c.created_at desc, c.id desc limit :limit;

-- Possible duplicates in a batch (same email)
select email, array_agg(external_id) from public.participants
where batch_id = :batch and email is not null and status <> 'excluded'
group by email having count(*) > 1;

-- Batch progress
select status, count(*) from public.certificates where batch_id = :batch group by status;

-- Idempotent certificate creation: a retried job changes nothing
insert into public.certificates (id, org_id, batch_id, participant_id, template_version_id, number, token_hash, snapshot)
values (:id, :org, :batch, :participant, :version, :number, :token_hash, :snapshot)
on conflict (batch_id, participant_id) where status <> 'revoked' do nothing;

-- Public verification (no tenant context needed)
select * from app.verify_certificate(:sha256_of_token);
```
The name search is unindexed. Add a `pg_trgm` GIN index on the expression once an organisation passes about 50,000 certificates.
