-- Run once in the SQL Editor of the existing Supabase project.
begin;

create table if not exists public.dailytrack_v8 (
  user_id uuid primary key references auth.users(id) on delete cascade,
  revision bigint not null default 1 check (revision > 0),
  payload jsonb not null check (jsonb_typeof(payload) = 'object' and payload @> '{"version":8}'),
  updated_at timestamptz not null default now()
);

alter table public.dailytrack_v8 enable row level security;
revoke all on public.dailytrack_v8 from anon, authenticated, public;
grant select, insert, update on public.dailytrack_v8 to authenticated;

drop policy if exists dailytrack_v8_owner on public.dailytrack_v8;
create policy dailytrack_v8_owner on public.dailytrack_v8
  for all to authenticated
  using ((select auth.uid()) = user_id)
  with check ((select auth.uid()) = user_id);

create or replace function public.dailytrack_v8_write(expected_revision bigint, next_payload jsonb)
returns bigint
language plpgsql
security invoker
set search_path = ''
as $$
declare
  owner_id uuid := (select auth.uid());
  next_revision bigint;
begin
  if owner_id is null then
    raise exception 'Authentication required' using errcode = '42501';
  end if;

  if expected_revision = 0 then
    insert into public.dailytrack_v8 as d (user_id, revision, payload)
    values (owner_id, 1, next_payload)
    on conflict (user_id) do nothing
    returning d.revision into next_revision;
  else
    update public.dailytrack_v8 as d
    set revision = d.revision + 1,
        payload = next_payload,
        updated_at = now()
    where d.user_id = owner_id and d.revision = expected_revision
    returning d.revision into next_revision;
  end if;

  return next_revision;
end;
$$;

revoke all on function public.dailytrack_v8_write(bigint, jsonb) from public, anon;
grant execute on function public.dailytrack_v8_write(bigint, jsonb) to authenticated;

-- Keep old rows and policies available to V7. A restrictive owner check
-- applies even if an older permissive policy is broader.
do $$
begin
  if to_regclass('public.dailytrack_sync') is not null then
    execute 'alter table public.dailytrack_sync enable row level security';
    execute 'revoke all on public.dailytrack_sync from anon, public';
    execute 'drop policy if exists dailytrack_legacy_v8_owner on public.dailytrack_sync';
    execute 'create policy dailytrack_legacy_v8_owner on public.dailytrack_sync as restrictive for all to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id)';
    execute 'drop policy if exists dailytrack_legacy_v8_read on public.dailytrack_sync';
    execute 'create policy dailytrack_legacy_v8_read on public.dailytrack_sync for select to authenticated using ((select auth.uid()) = user_id)';
    execute 'grant select on public.dailytrack_sync to authenticated';
  end if;
end;
$$;

notify pgrst, 'reload schema';
commit;

