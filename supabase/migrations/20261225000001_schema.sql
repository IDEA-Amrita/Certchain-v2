-- CertChain schema (PostgreSQL 15+ / Supabase). Apply this first, then RLS_POLICIES.sql.
create schema if not exists extensions;
create extension if not exists citext with schema extensions;
create schema if not exists app;

create type public.member_role    as enum ('owner','admin','editor','viewer');
create type public.event_status   as enum ('draft','active','archived');
create type public.batch_status   as enum ('draft','review','approved','generating','completed','partially_completed','failed','cancelled');
create type public.row_status     as enum ('valid','warning','invalid','excluded');
create type public.summary_status as enum ('none','pending_review','approved','rejected');
create type public.cert_status    as enum ('pending','issued','failed','revoked');
create type public.job_kind       as enum ('generate','export','email','summarise');
create type public.job_status     as enum ('queued','running','completed','partially_completed','failed','cancelled');
create type public.delivery_status as enum ('pending','sending','delivered','failed');
create type public.actor_type     as enum ('user','api_key','system');

create table public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  email extensions.citext not null,
  full_name text check (char_length(full_name) <= 200),
  created_at timestamptz not null default now()
);

create table public.organisations (
  id uuid primary key default gen_random_uuid(),
  name text not null check (char_length(name) between 2 and 100),
  slug text not null unique check (slug ~ '^[a-z0-9]+(-[a-z0-9]+)*$' and char_length(slug) between 3 and 64),
  verify_show_name boolean not null default true,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table public.memberships (
  org_id uuid not null references public.organisations(id) on delete cascade,
  user_id uuid not null references public.profiles(id) on delete cascade,
  role public.member_role not null default 'viewer',
  created_at timestamptz not null default now(),
  primary key (org_id, user_id)
);
create index memberships_user_idx on public.memberships(user_id);

create table public.invitations (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references public.organisations(id) on delete cascade,
  email extensions.citext not null,
  role public.member_role not null check (role <> 'owner'),
  token_hash bytea not null unique,
  invited_by uuid references public.profiles(id) on delete set null,
  expires_at timestamptz not null default now() + interval '7 days',
  accepted_at timestamptz,
  created_at timestamptz not null default now()
);
create unique index invitations_open_idx on public.invitations(org_id, email) where accepted_at is null;

create table public.api_keys (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references public.organisations(id) on delete cascade,
  name text not null check (char_length(name) between 1 and 100),
  prefix text not null,
  key_hash bytea not null unique,
  scopes text[] not null check (cardinality(scopes) > 0),
  expires_at timestamptz,
  revoked_at timestamptz,
  last_used_at timestamptz,
  created_by uuid references public.profiles(id) on delete set null,
  created_at timestamptz not null default now()
);
create index api_keys_org_idx on public.api_keys(org_id);

create table public.events (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references public.organisations(id) on delete cascade,
  name text not null check (char_length(name) between 2 and 200),
  description text check (char_length(description) <= 2000),
  starts_on date not null,
  ends_on date,
  issuer_name text not null check (char_length(issuer_name) between 2 and 100),
  issuer_title text check (char_length(issuer_title) <= 100),
  status public.event_status not null default 'draft',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (id, org_id),
  check (ends_on is null or ends_on >= starts_on)
);
create index events_org_idx on public.events(org_id, created_at desc, id);

create table public.templates (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references public.organisations(id) on delete cascade,
  event_id uuid,
  name text not null check (char_length(name) between 1 and 100),
  current_version integer not null default 0 check (current_version >= 0),
  archived_at timestamptz,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (id, org_id),
  foreign key (event_id, org_id) references public.events(id, org_id)
);
create index templates_org_idx on public.templates(org_id, created_at desc, id);

create table public.template_versions (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null,
  template_id uuid not null,
  version integer not null check (version > 0),
  background_path text not null,
  width_px integer not null check (width_px between 600 and 8000),
  height_px integer not null check (height_px between 600 and 8000),
  layout jsonb not null check (jsonb_typeof(layout) = 'object'),
  created_by uuid references public.profiles(id) on delete set null,
  created_at timestamptz not null default now(),
  unique (template_id, version),
  unique (id, org_id),
  foreign key (template_id, org_id) references public.templates(id, org_id) on delete cascade
);

create table public.batches (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null,
  event_id uuid not null,
  name text not null check (char_length(name) between 1 and 100),
  status public.batch_status not null default 'draft',
  approved_at timestamptz,
  approved_by uuid references public.profiles(id) on delete set null,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (id, org_id),
  foreign key (event_id, org_id) references public.events(id, org_id)
);
create index batches_org_idx on public.batches(org_id, created_at desc, id);

create table public.batch_templates (
  batch_id uuid not null,
  org_id uuid not null,
  category text not null check (category ~ '^[a-z0-9_]{1,40}$'),
  template_version_id uuid not null,
  primary key (batch_id, category),
  foreign key (batch_id, org_id) references public.batches(id, org_id) on delete cascade,
  foreign key (template_version_id, org_id) references public.template_versions(id, org_id)
);

create table public.participants (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null,
  batch_id uuid not null,
  external_id text not null check (char_length(external_id) between 1 and 200),
  row_number integer check (row_number > 0),
  name text not null default '' check (char_length(name) <= 200),
  email extensions.citext,
  institution text check (char_length(institution) <= 200),
  category text not null default 'participant' check (category ~ '^[a-z0-9_]{1,40}$'),
  rank text check (char_length(rank) <= 100),
  track text check (char_length(track) <= 100),
  status public.row_status not null default 'valid',
  issues jsonb not null default '[]',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (batch_id, external_id),
  unique (id, org_id),
  foreign key (batch_id, org_id) references public.batches(id, org_id) on delete cascade
);
create index participants_batch_idx on public.participants(batch_id, status, row_number);

create table public.projects (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null,
  participant_id uuid not null unique,
  title text not null check (char_length(title) <= 200),
  description text check (char_length(description) <= 4000),
  tech_stack text[] not null default '{}',
  repo_url text check (repo_url ~ '^https://'),
  submission_url text check (submission_url ~ '^https://'),
  summary text check (char_length(summary) <= 400),
  summary_status public.summary_status not null default 'none',
  summary_model text,
  summary_input_hash bytea,
  approved_by uuid references public.profiles(id) on delete set null,
  approved_at timestamptz,
  foreign key (participant_id, org_id) references public.participants(id, org_id) on delete cascade,
  check (summary_status <> 'approved' or (summary is not null and approved_at is not null))
);

create table public.certificates (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null,
  batch_id uuid not null,
  participant_id uuid not null,
  template_version_id uuid not null,
  number text not null,
  token_hash bytea not null unique,
  token_key_id smallint not null default 1,
  status public.cert_status not null default 'pending',
  snapshot jsonb not null,            -- exact data printed; verification reads this, not live rows
  pdf_path text,
  error_code text,
  issued_at timestamptz,
  revoked_at timestamptz,
  revoked_reason text check (char_length(revoked_reason) <= 500),
  replaces_id uuid,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (id, org_id),
  unique (org_id, number),
  foreign key (batch_id, org_id) references public.batches(id, org_id),
  foreign key (participant_id, org_id) references public.participants(id, org_id),
  foreign key (template_version_id, org_id) references public.template_versions(id, org_id),
  foreign key (replaces_id, org_id) references public.certificates(id, org_id),
  check ((status = 'revoked') = (revoked_at is not null)),
  check (status not in ('issued','revoked') or (pdf_path is not null and issued_at is not null))
);
create unique index certificates_one_live_idx on public.certificates(batch_id, participant_id) where status <> 'revoked';
create index certificates_org_idx on public.certificates(org_id, created_at desc, id);
create index certificates_batch_idx on public.certificates(batch_id, status);

create table public.jobs (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references public.organisations(id) on delete cascade,
  batch_id uuid,
  kind public.job_kind not null,
  status public.job_status not null default 'queued',
  payload jsonb not null default '{}',
  total integer not null default 0 check (total >= 0),
  succeeded integer not null default 0 check (succeeded >= 0),
  failed integer not null default 0 check (failed >= 0),
  attempts integer not null default 0,
  max_attempts integer not null default 3,
  run_after timestamptz not null default now(),
  lease_owner text,
  lease_expires_at timestamptz,
  error text,
  result jsonb,
  created_at timestamptz not null default now(),
  finished_at timestamptz,
  unique (id, org_id),
  foreign key (batch_id, org_id) references public.batches(id, org_id) on delete cascade,
  check (succeeded + failed <= total)
);
create index jobs_claim_idx on public.jobs(run_after) where status in ('queued','running');
create unique index jobs_one_active_idx on public.jobs(batch_id, kind) where status in ('queued','running');

create table public.webhooks (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null references public.organisations(id) on delete cascade,
  url text not null check (url ~ '^https://'),
  secret_ciphertext bytea not null,     -- AES-256-GCM; key lives in the environment
  events text[] not null check (cardinality(events) > 0),
  active boolean not null default true,
  created_at timestamptz not null default now(),
  unique (id, org_id)
);

create table public.webhook_deliveries (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null,
  webhook_id uuid not null,
  event_id uuid not null,
  event_type text not null,
  payload jsonb not null,
  status public.delivery_status not null default 'pending',
  attempts integer not null default 0,
  next_attempt_at timestamptz not null default now(),
  lease_expires_at timestamptz,
  response_code integer,
  last_error text,
  created_at timestamptz not null default now(),
  unique (webhook_id, event_id),
  foreign key (webhook_id, org_id) references public.webhooks(id, org_id) on delete cascade
);
create index webhook_deliveries_due_idx on public.webhook_deliveries(next_attempt_at) where status in ('pending','sending');

create table public.email_deliveries (
  id uuid primary key default gen_random_uuid(),
  org_id uuid not null,
  certificate_id uuid not null,
  status public.delivery_status not null default 'pending',
  attempts integer not null default 0,
  error text,
  sent_at timestamptz,
  created_at timestamptz not null default now(),
  foreign key (certificate_id, org_id) references public.certificates(id, org_id) on delete cascade
);
create unique index email_deliveries_open_idx on public.email_deliveries(certificate_id) where status in ('pending','sending');

create table public.idempotency_keys (
  org_id uuid not null references public.organisations(id) on delete cascade,
  key text not null check (char_length(key) between 8 and 200),
  route text not null,
  request_hash bytea not null,
  status_code integer,
  response jsonb,
  expires_at timestamptz not null default now() + interval '24 hours',
  primary key (org_id, key)
);

create table public.audit_logs (
  id bigint generated always as identity primary key,
  org_id uuid not null references public.organisations(id) on delete cascade,
  actor public.actor_type not null,
  actor_id uuid,
  action text not null,
  entity text not null,
  entity_id uuid,
  data jsonb not null default '{}',
  at timestamptz not null default now()
);
create index audit_logs_org_idx on public.audit_logs(org_id, at desc);

create table public.usage_records (
  id bigint generated always as identity primary key,
  org_id uuid not null references public.organisations(id) on delete cascade,
  metric text not null,
  quantity integer not null default 1 check (quantity > 0),
  ref_id uuid not null,
  at timestamptz not null default now(),
  unique (metric, ref_id)
);

create function app.touch() returns trigger language plpgsql set search_path = '' as
$$ begin new.updated_at := now(); return new; end $$;
do $$ declare t text; begin
  foreach t in array array['organisations','events','templates','batches','participants','certificates'] loop
    execute format('create trigger touch before update on public.%I for each row execute function app.touch()', t);
  end loop;
end $$;

create function app.forbid_update() returns trigger language plpgsql set search_path = '' as
$$ begin raise exception '% rows are immutable', tg_table_name using errcode = 'insufficient_privilege'; end $$;
create trigger immutable before update on public.template_versions for each row execute function app.forbid_update();
create trigger immutable before update on public.audit_logs for each row execute function app.forbid_update();

create function app.keep_one_owner() returns trigger language plpgsql set search_path = '' as $$
begin
  if old.role = 'owner' and (tg_op = 'DELETE' or new.role <> 'owner')
     and exists (select 1 from public.organisations where id = old.org_id) then
    -- lock the organisation so two concurrent demotions cannot both pass
    perform 1 from public.organisations where id = old.org_id for update;
    if not exists (select 1 from public.memberships
                   where org_id = old.org_id and role = 'owner' and user_id <> old.user_id) then
      raise exception 'organisation must keep one owner' using errcode = 'check_violation';
    end if;
  end if;
  return coalesce(new, old);
end $$;
create trigger keep_one_owner before update or delete on public.memberships for each row execute function app.keep_one_owner();
