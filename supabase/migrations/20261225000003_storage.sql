-- Private buckets. No policies for anon/authenticated: only the server's storage key reads or writes.
insert into storage.buckets (id, name, public) values
  ('templates','templates',false), ('certificates','certificates',false), ('exports','exports',false)
on conflict (id) do nothing;
