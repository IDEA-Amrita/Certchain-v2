-- Tenant isolation. The browser never reads tables: only FastAPI and the worker do,
-- as restricted roles, with a transaction-local tenant context:
--   select set_config('app.org_id', $1, true), set_config('app.user_id', $2, true);
do $$ begin
  if not exists (select 1 from pg_roles where rolname = 'app_api') then create role app_api nologin; end if;
  if not exists (select 1 from pg_roles where rolname = 'app_worker') then create role app_worker nologin; end if;
end $$;

create function app.current_org() returns uuid language sql stable set search_path = '' as
$$ select nullif(current_setting('app.org_id', true), '')::uuid $$;
create function app.current_user_id() returns uuid language sql stable set search_path = '' as
$$ select nullif(current_setting('app.user_id', true), '')::uuid $$;

revoke all on all tables in schema public from anon, authenticated;
alter default privileges in schema public revoke all on tables from anon, authenticated;
grant usage on schema public, app, extensions to app_api, app_worker;
grant select, insert, update, delete on all tables in schema public to app_api, app_worker;
revoke update, delete on public.audit_logs, public.template_versions from app_api, app_worker;
revoke delete on public.certificates from app_api, app_worker;

do $$ declare t text; begin
  foreach t in array array['memberships','invitations','api_keys','events','templates','template_versions','batches',
    'batch_templates','participants','projects','certificates','jobs','webhooks','webhook_deliveries',
    'email_deliveries','idempotency_keys','audit_logs','usage_records'] loop
    execute format('alter table public.%I enable row level security', t);
    execute format('create policy tenant on public.%I to app_api, app_worker using (org_id = app.current_org()) with check (org_id = app.current_org())', t);
  end loop;
end $$;

alter table public.organisations enable row level security;
create policy tenant on public.organisations to app_api, app_worker
  using (id = app.current_org()) with check (id = app.current_org());
alter table public.profiles enable row level security;
create policy visible on public.profiles for select to app_api, app_worker
  using (id = app.current_user_id()
         or exists (select 1 from public.memberships m where m.user_id = profiles.id and m.org_id = app.current_org()));

-- Narrow, audited doors for the few lookups that happen before a tenant is known.
create function app.upsert_profile(p_id uuid, p_email text, p_name text) returns void
language sql security definer set search_path = '' as $$
  insert into public.profiles(id, email, full_name) values (p_id, p_email, p_name)
  on conflict (id) do update set email = excluded.email $$;

create function app.my_organisations(p_user uuid)
returns table(id uuid, name text, slug text, role public.member_role)
language sql stable security definer set search_path = '' as $$
  select o.id, o.name, o.slug, m.role from public.memberships m
  join public.organisations o on o.id = m.org_id where m.user_id = p_user order by o.name $$;

create function app.membership_role(p_user uuid, p_org uuid) returns public.member_role
language sql stable security definer set search_path = '' as $$
  select role from public.memberships where user_id = p_user and org_id = p_org $$;

create function app.create_organisation(p_user uuid, p_name text, p_slug text) returns uuid
language plpgsql security definer set search_path = '' as $$
declare v uuid;
begin
  insert into public.organisations(name, slug) values (p_name, p_slug) returning id into v;
  insert into public.memberships(org_id, user_id, role) values (v, p_user, 'owner');
  return v;
end $$;

create function app.accept_invitation(p_user uuid, p_token_hash bytea) returns uuid
language plpgsql security definer set search_path = '' as $$
declare i public.invitations;
begin
  select * into i from public.invitations
   where token_hash = p_token_hash and accepted_at is null and expires_at > now() for update;
  if not found then return null; end if;
  if not exists (select 1 from public.profiles p where p.id = p_user and lower(p.email::text) = lower(i.email::text)) then
    return null;
  end if;
  insert into public.memberships(org_id, user_id, role) values (i.org_id, p_user, i.role) on conflict do nothing;
  update public.invitations set accepted_at = now() where id = i.id;
  return i.org_id;
end $$;

create function app.resolve_api_key(p_hash bytea) returns table(key_id uuid, org_id uuid, scopes text[])
language sql security definer set search_path = '' as $$
  update public.api_keys k set last_used_at = now()
  where k.key_hash = p_hash and k.revoked_at is null and (k.expires_at is null or k.expires_at > now())
  returning k.id, k.org_id, k.scopes $$;

create function app.verify_certificate(p_hash bytea)
returns table(status public.cert_status, number text, organisation text, event_name text, issuer_name text,
              issuer_title text, event_date date, issued_at timestamptz, revoked_at timestamptz,
              recipient_name text, category text, rank text, project jsonb)
language sql stable security definer set search_path = '' as $$
  select c.status, c.number,
         c.snapshot->>'organisation', c.snapshot->>'event_name', c.snapshot->>'issuer_name',
         c.snapshot->>'issuer_title', (c.snapshot->>'event_date')::date, c.issued_at, c.revoked_at,
         case when o.verify_show_name then c.snapshot->>'recipient_name' end,
         c.snapshot->>'category', c.snapshot->>'rank',
         case when o.verify_show_name then c.snapshot->'project' end
  from public.certificates c join public.organisations o on o.id = c.org_id
  where c.token_hash = p_hash and c.status in ('issued','revoked') $$;

create function app.claim_job(p_worker text, p_lease_seconds integer) returns setof public.jobs
language plpgsql security definer set search_path = '' as $$
begin
  update public.jobs set status = 'failed', error = 'lease expired too many times', finished_at = now()
   where status = 'running' and lease_expires_at < now() and attempts >= max_attempts;
  return query
  update public.jobs j set status = 'running', attempts = j.attempts + 1, lease_owner = p_worker,
         lease_expires_at = now() + make_interval(secs => p_lease_seconds)
   where j.id = (select q.id from public.jobs q
                 where (q.status = 'queued' and q.run_after <= now())
                    or (q.status = 'running' and q.lease_expires_at < now() and q.attempts < q.max_attempts)
                 order by q.run_after for update skip locked limit 1)
  returning j.*;
end $$;

create function app.claim_webhook_delivery(p_lease_seconds integer) returns setof public.webhook_deliveries
language sql security definer set search_path = '' as $$
  update public.webhook_deliveries d set status = 'sending', attempts = d.attempts + 1,
         lease_expires_at = now() + make_interval(secs => p_lease_seconds)
   where d.id = (select q.id from public.webhook_deliveries q
                 where (q.status = 'pending' and q.next_attempt_at <= now())
                    or (q.status = 'sending' and q.lease_expires_at < now())
                 order by q.next_attempt_at for update skip locked limit 1)
  returning d.* $$;

revoke execute on all functions in schema app from public;
grant execute on function app.current_org(), app.current_user_id() to app_api, app_worker;
grant execute on function app.upsert_profile(uuid,text,text), app.my_organisations(uuid), app.membership_role(uuid,uuid),
  app.create_organisation(uuid,text,text), app.accept_invitation(uuid,bytea), app.resolve_api_key(bytea),
  app.verify_certificate(bytea) to app_api;
grant execute on function app.claim_job(text,integer), app.claim_webhook_delivery(integer) to app_worker;
