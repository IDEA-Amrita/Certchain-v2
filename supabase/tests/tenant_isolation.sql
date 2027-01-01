-- Run on a scratch database after both SQL files, as the database owner:
--   psql -v ON_ERROR_STOP=1 -f tests/tenant_isolation.sql     (rolls back at the end)
begin;
insert into auth.users(id,email) values ('00000000-0000-0000-0000-0000000000a1','a@t.test'),('00000000-0000-0000-0000-0000000000b1','b@t.test');
insert into public.profiles(id,email) select id,email from auth.users where email in ('a@t.test','b@t.test') on conflict do nothing;
create temp table ids(k text primary key, v uuid); grant all on ids to app_api, app_worker, anon, authenticated;
insert into ids select 'A', app.create_organisation('00000000-0000-0000-0000-0000000000a1','Org A','org-a');
insert into ids select 'B', app.create_organisation('00000000-0000-0000-0000-0000000000b1','Org B','org-b');

create function pg_temp.must_fail(q text) returns void language plpgsql as $$
begin
  begin execute q; exception when others then return; end;
  raise exception 'expected failure: %', q;
end $$;
create function pg_temp.ok(cond boolean, label text) returns void language plpgsql as $$
begin if cond is not true then raise exception 'FAILED: %', label; end if; raise notice 'ok - %', label; end $$;

set local role app_api;
select set_config('app.org_id', (select v::text from ids where k='A'), true);
insert into public.events(id,org_id,name,starts_on,issuer_name)
  values ('10000000-0000-0000-0000-00000000000a',(select v from ids where k='A'),'Hack A','2027-01-10','Dean');
select set_config('app.org_id', (select v::text from ids where k='B'), true);
select pg_temp.ok((select count(*) from public.events) = 0, 'org B cannot read org A events');
select pg_temp.ok((select count(*) from public.organisations) = 1, 'only own organisation visible');
select pg_temp.must_fail(format('insert into public.events(org_id,name,starts_on,issuer_name) values (%L,''x1'',''2027-01-01'',''yy'')', (select v from ids where k='A')));
select pg_temp.must_fail(format('insert into public.batches(org_id,event_id,name) values (%L,''10000000-0000-0000-0000-00000000000a'',''x'')', (select v from ids where k='B')));
select set_config('app.org_id', '', true);
select pg_temp.ok((select count(*) from public.events) = 0, 'no context means no rows');
reset role;

set local role authenticated;
select pg_temp.must_fail('select * from public.events');
set local role anon;
select pg_temp.must_fail('select * from public.certificates');
select pg_temp.must_fail('select * from app.verify_certificate(''\x00'')');
reset role;

-- anon and authenticated must not be able to read any public table
set local role authenticated;
do $$
declare r record;
begin
  for r in select tablename from pg_tables where schemaname = 'public' order by tablename loop
    begin
      execute format('select * from public.%I', r.tablename);
      raise exception 'FAILED: authenticated can read public.%', r.tablename;
    exception when insufficient_privilege then
      raise notice 'ok - authenticated cannot read public.%', r.tablename;
    end;
  end loop;
end $$;
reset role;

set local role anon;
do $$
declare r record;
begin
  for r in select tablename from pg_tables where schemaname = 'public' order by tablename loop
    begin
      execute format('select * from public.%I', r.tablename);
      raise exception 'FAILED: anon can read public.%', r.tablename;
    exception when insufficient_privilege then
      raise notice 'ok - anon cannot read public.%', r.tablename;
    end;
  end loop;
end $$;
reset role;

-- certificate lifecycle and verification
select set_config('app.org_id', (select v::text from ids where k='A'), true);
insert into public.templates(id,org_id,name) values ('20000000-0000-0000-0000-00000000000a',(select v from ids where k='A'),'T');
insert into public.template_versions(id,org_id,template_id,version,background_path,width_px,height_px,layout)
  values ('30000000-0000-0000-0000-00000000000a',(select v from ids where k='A'),'20000000-0000-0000-0000-00000000000a',1,'p',3508,2480,'{}');
select pg_temp.must_fail('update public.template_versions set width_px = 1000');
insert into public.batches(id,org_id,event_id,name) values ('40000000-0000-0000-0000-00000000000a',(select v from ids where k='A'),'10000000-0000-0000-0000-00000000000a','b1');
insert into public.participants(id,org_id,batch_id,external_id,name) values ('50000000-0000-0000-0000-00000000000a',(select v from ids where k='A'),'40000000-0000-0000-0000-00000000000a','p1','Student A');
insert into public.certificates(id,org_id,batch_id,participant_id,template_version_id,number,token_hash,snapshot)
  values ('60000000-0000-0000-0000-00000000000a',(select v from ids where k='A'),'40000000-0000-0000-0000-00000000000a','50000000-0000-0000-0000-00000000000a','30000000-0000-0000-0000-00000000000a','CC-1','\x01','{"recipient_name":"Student A","event_name":"Hack A"}');
select pg_temp.ok((select count(*) from app.verify_certificate('\x01')) = 0, 'pending certificate is not verifiable');
select pg_temp.must_fail('update public.certificates set status = ''issued''');
update public.certificates set status='issued', pdf_path='x.pdf', issued_at=now();
select pg_temp.ok((select recipient_name from app.verify_certificate('\x01')) = 'Student A', 'issued certificate verifies');
select pg_temp.must_fail('insert into public.certificates(org_id,batch_id,participant_id,template_version_id,number,token_hash,snapshot) select org_id,batch_id,participant_id,template_version_id,''CC-2'',''\x02'',snapshot from public.certificates');
update public.organisations set verify_show_name=false where id=(select v from ids where k='A');
select pg_temp.ok((select recipient_name from app.verify_certificate('\x01')) is null, 'name hidden when disabled');
update public.certificates set status='revoked', revoked_at=now();
select pg_temp.ok((select status from app.verify_certificate('\x01')) = 'revoked', 'revoked shows as revoked');
select pg_temp.must_fail('delete from public.memberships where role = ''owner''');

-- cross-tenant composite foreign keys and direct tenant tables
set local role app_api;
select set_config('app.org_id', (select v::text from ids where k='B'), true);
select pg_temp.must_fail(format(
  'insert into public.participants(org_id,batch_id,external_id,name) values (%L,''40000000-0000-0000-0000-00000000000a'',''cross'',''Cross'')',
  (select v from ids where k='B')));
reset role;

insert into public.invitations(id,org_id,email,role,token_hash)
  values ('70000000-0000-0000-0000-00000000000a',(select v from ids where k='A'),'invite@t.test','viewer','\x11');
insert into public.api_keys(id,org_id,name,prefix,key_hash,scopes)
  values ('71000000-0000-0000-0000-00000000000a',(select v from ids where k='A'),'Key A','cc_','\x12','{"certificates:read"}');
insert into public.audit_logs(org_id,actor,action,entity,entity_id)
  values ((select v from ids where k='A'),'system','test','certificate','60000000-0000-0000-0000-00000000000a');
insert into public.usage_records(org_id,metric,ref_id)
  values ((select v from ids where k='A'),'certificate','60000000-0000-0000-0000-00000000000a');
insert into public.idempotency_keys(org_id,key,route,request_hash)
  values ((select v from ids where k='A'),'idem-key-a','POST /test','\x13');

set local role app_api;
select set_config('app.org_id', (select v::text from ids where k='B'), true);
select pg_temp.ok((select count(*) from public.invitations) = 0, 'org B cannot read org A invitations');
select pg_temp.ok((select count(*) from public.api_keys) = 0, 'org B cannot read org A api keys');
select pg_temp.ok((select count(*) from public.audit_logs) = 0, 'org B cannot read org A audit logs');
select pg_temp.ok((select count(*) from public.usage_records) = 0, 'org B cannot read org A usage records');
select pg_temp.ok((select count(*) from public.idempotency_keys) = 0, 'org B cannot read org A idempotency keys');
select pg_temp.must_fail(format(
  'insert into public.audit_logs(org_id,actor,action,entity) values (%L,''system'',''cross'',''certificate'')',
  (select v from ids where k='A')));
with u as (
  update public.usage_records set quantity = 2
  where org_id=(select v from ids where k='A') returning 1
)
select pg_temp.ok((select count(*) from u)=0, 'org B cannot update org A usage records');
reset role;

set local role app_api;
select set_config('app.org_id', (select v::text from ids where k='A'), true);
select pg_temp.must_fail('update public.audit_logs set action = ''changed''');
reset role;

-- last owner protection, including one demotion while another owner exists
set local role app_api;
select set_config('app.org_id', (select v::text from ids where k='A'), true);
insert into public.memberships(org_id,user_id,role)
  values ((select v from ids where k='A'),'00000000-0000-0000-0000-0000000000b1','owner');
select pg_temp.ok((select count(*) from public.memberships where org_id=(select v from ids where k='A') and role='owner') = 2,
  'second owner added for demotion test');
update public.memberships set role='admin'
  where org_id=(select v from ids where k='A')
    and user_id='00000000-0000-0000-0000-0000000000b1';
select pg_temp.must_fail(format(
  'update public.memberships set role=''viewer'' where org_id=%L and user_id=''00000000-0000-0000-0000-0000000000a1''',
  (select v from ids where k='A')));
reset role;

-- job leases: one claim, then reclaim after expiry
insert into public.jobs(org_id,batch_id,kind,total) values ((select v from ids where k='A'),'40000000-0000-0000-0000-00000000000a','generate',1);
set local role app_worker;
select pg_temp.ok((select count(*) from app.claim_job('w1',60)) = 1, 'worker claims job');
select pg_temp.ok((select count(*) from app.claim_job('w2',60)) = 0, 'leased job is not claimed twice');
reset role;
update public.jobs set lease_expires_at = now() - interval '1 second';
set local role app_worker;
select pg_temp.ok((select count(*) from app.claim_job('w2',60)) = 1, 'expired lease is reclaimed');
reset role;

update public.jobs set attempts=max_attempts - 1, lease_expires_at=now() - interval '1 second';
set local role app_worker;
select pg_temp.ok((select count(*) from app.claim_job('w3',60)) = 1, 'worker reaches max job attempts');
reset role;
update public.jobs set lease_expires_at=now() - interval '1 second';
set local role app_worker;
select pg_temp.ok((select count(*) from app.claim_job('w4',60)) = 0, 'job with max attempts is not reclaimed');
select pg_temp.ok((select status::text from public.jobs limit 1) = 'failed', 'job becomes failed after max attempts');
rollback;
