create extension if not exists pgcrypto with schema extensions;

create type public.batch_status as enum ('draft','quarantine','released','recalled');
create type public.staff_role as enum ('lab','qp','admin');

create table public.staff(
 user_id uuid primary key references auth.users(id) on delete cascade,
 email text not null,
 full_name text,
 role public.staff_role not null default 'lab',
 active boolean not null default true,
 must_change_password boolean not null default true,
 created_at timestamptz not null default now()
);

create table public.batches(
 id uuid primary key default gen_random_uuid(),
 lot text not null unique check (lot ~ '^[A-Z0-9-]{3,20}$'),
 product text not null default 'Yezret (retatrutide) 30 mg/3 mL',
 site text not null default 'EU GMP-certified sterile fill-finish facility',
 mfg_date date not null,
 expiry_date date not null,
 release_date date,
 released_by uuid references auth.users(id),
 released_by_name text,
 status public.batch_status not null default 'draft',
 recall_date date,
 recall_reason_en text,
 recall_reason_uk text,
 coa_path text,
 notes text,
 is_demo boolean not null default false,
 created_by uuid references auth.users(id) default auth.uid(),
 created_at timestamptz not null default now(),
 updated_at timestamptz not null default now(),
 check (expiry_date > mfg_date)
);

create table public.qc_results(
 id uuid primary key default gen_random_uuid(),
 batch_id uuid not null references public.batches(id) on delete cascade,
 pos int not null default 0,
 test_en text not null,
 test_uk text,
 method text,
 spec_en text not null,
 spec_uk text,
 result text not null default '',
 pass boolean not null default false,
 created_at timestamptz not null default now()
);
create index qc_results_batch on public.qc_results(batch_id,pos);

create table public.packs(
 code text primary key check (code ~ '^[A-Z0-9]{12}$'),
 batch_id uuid not null references public.batches(id) on delete restrict,
 created_at timestamptz not null default now(),
 voided boolean not null default false,
 check_count int not null default 0,
 first_checked_at timestamptz,
 last_checked_at timestamptz
);
create index packs_batch on public.packs(batch_id);
create index packs_hot on public.packs(check_count) where check_count > 2;

create table public.scan_events(
 id bigint generated always as identity primary key,
 code text not null,
 found boolean not null,
 outcome text,
 at timestamptz not null default now()
);
create index scan_events_at on public.scan_events(at desc);
create index scan_events_code on public.scan_events(code);

create table public.audit_log(
 id bigint generated always as identity primary key,
 at timestamptz not null default now(),
 actor uuid default auth.uid(),
 actor_email text,
 entity text not null,
 entity_id text,
 action text not null,
 detail jsonb
);
create index audit_entity on public.audit_log(entity_id, at desc);

-- role helpers
create function public.my_role() returns public.staff_role
language sql stable security definer set search_path='' as $$
 select role from public.staff where user_id = auth.uid() and active
$$;
create function public.has_role(min_role public.staff_role) returns boolean
language sql stable security definer set search_path='' as $$
 select coalesce((select role >= min_role from public.staff where user_id = auth.uid() and active), false)
$$;

alter table public.staff enable row level security;
alter table public.batches enable row level security;
alter table public.qc_results enable row level security;
alter table public.packs enable row level security;
alter table public.scan_events enable row level security;
alter table public.audit_log enable row level security;

create policy staff_read on public.staff for select to authenticated using (user_id = (select auth.uid()) or (select public.has_role('admin')));
create policy staff_admin_update on public.staff for update to authenticated using ((select public.has_role('admin'))) with check ((select public.has_role('admin')));

create policy batches_read on public.batches for select to authenticated using ((select public.has_role('lab')));
create policy batches_insert on public.batches for insert to authenticated with check ((select public.has_role('lab')));
create policy batches_update on public.batches for update to authenticated using ((select public.has_role('lab'))) with check ((select public.has_role('lab')));
create policy batches_delete on public.batches for delete to authenticated using ((select public.has_role('admin')) and status = 'draft');

create policy qc_read on public.qc_results for select to authenticated using ((select public.has_role('lab')));
create policy qc_write on public.qc_results for all to authenticated
 using ((select public.has_role('lab')) and exists(select 1 from public.batches b where b.id = batch_id and b.status in ('draft','quarantine')))
 with check ((select public.has_role('lab')) and exists(select 1 from public.batches b where b.id = batch_id and b.status in ('draft','quarantine')));

create policy packs_read on public.packs for select to authenticated using ((select public.has_role('lab')));
create policy scans_read on public.scan_events for select to authenticated using ((select public.has_role('lab')));
create policy audit_read on public.audit_log for select to authenticated using ((select public.has_role('lab')));

-- audit helper
create function public.audit(p_entity text, p_id text, p_action text, p_detail jsonb) returns void
language sql security definer set search_path='' as $$
 insert into public.audit_log(actor, actor_email, entity, entity_id, action, detail)
 values (auth.uid(), (select email from public.staff where user_id = auth.uid()), p_entity, p_id, p_action, p_detail)
$$;
revoke execute on function public.audit(text,text,text,jsonb) from public, anon, authenticated;

-- batch rules: who may change what, and when
create function public.batches_guard() returns trigger
language plpgsql security definer set search_path='' as $$
declare uid uuid := auth.uid(); bad int; n int; changed jsonb;
begin
 if tg_op = 'INSERT' then
  if uid is not null and new.status not in ('draft','quarantine') then raise exception 'A new batch starts as draft'; end if;
  if uid is not null and new.is_demo then raise exception 'Demo batches cannot be created here'; end if;
  new.release_date := null; new.released_by := null; new.released_by_name := null;
  new.recall_date := null;
  perform public.audit('batch', new.id::text, 'created', jsonb_build_object('lot', new.lot));
  return new;
 end if;

 if tg_op = 'DELETE' then
  perform public.audit('batch', old.id::text, 'deleted', jsonb_build_object('lot', old.lot));
  return old;
 end if;

 new.updated_at := now();
 if uid is null then return new; end if;  -- maintenance from the SQL editor
 if new.id <> old.id or new.is_demo <> old.is_demo or new.created_by is distinct from old.created_by then raise exception 'Not allowed'; end if;

 if old.status in ('released','recalled') then
  if (new.lot, new.product, new.site, new.mfg_date, new.expiry_date, new.coa_path) is distinct from
     (old.lot, old.product, old.site, old.mfg_date, old.expiry_date, old.coa_path)
     or new.release_date is distinct from old.release_date or new.released_by is distinct from old.released_by then
   raise exception 'A released batch cannot be edited. Recall it instead.';
  end if;
 end if;

 if new.status <> old.status then
  if new.status = 'released' then
   if old.status not in ('draft','quarantine') then raise exception 'Only a draft or quarantined batch can be released'; end if;
   if not public.has_role('qp') then raise exception 'Only a qualified person can release a batch'; end if;
   select count(*), count(*) filter (where not pass or coalesce(result,'') = '') into n, bad from public.qc_results where batch_id = new.id;
   if n = 0 then raise exception 'Enter the quality control results before release'; end if;
   if bad > 0 then raise exception '% test(s) have no result or did not pass', bad; end if;
   new.release_date := coalesce(new.release_date, current_date);
   new.released_by := uid;
   new.released_by_name := (select coalesce(full_name, email) from public.staff where user_id = uid);
  elsif new.status = 'recalled' then
   if old.status <> 'released' then raise exception 'Only a released batch can be recalled'; end if;
   if not public.has_role('qp') then raise exception 'Only a qualified person can recall a batch'; end if;
   if coalesce(trim(new.recall_reason_en),'') = '' then raise exception 'Give the reason for the recall'; end if;
   new.recall_date := coalesce(new.recall_date, current_date);
  elsif old.status in ('released','recalled') then
   raise exception 'A released or recalled batch cannot go back to %', new.status;
  else
   new.release_date := null; new.released_by := null; new.released_by_name := null;
  end if;
  perform public.audit('batch', new.id::text, 'status:' || new.status::text, jsonb_build_object('lot', new.lot, 'from', old.status, 'to', new.status, 'recall_reason', new.recall_reason_en));
 else
  select jsonb_object_agg(k, v) into changed from jsonb_each(to_jsonb(new)) as e(k, v)
   where k not in ('updated_at') and v is distinct from (to_jsonb(old) -> k);
  if changed is not null then perform public.audit('batch', new.id::text, 'edited', changed); end if;
 end if;
 return new;
end $$;
create trigger batches_guard before insert or update or delete on public.batches for each row execute function public.batches_guard();

create function public.qc_guard() returns trigger
language plpgsql security definer set search_path='' as $$
declare r record := coalesce(new, old); st public.batch_status;
begin
 select status into st from public.batches where id = r.batch_id;
 if auth.uid() is not null and st in ('released','recalled') then raise exception 'Results of a released batch cannot be changed'; end if;
 perform public.audit('qc', r.batch_id::text, lower(tg_op),
   case when tg_op = 'DELETE' then to_jsonb(old) else jsonb_build_object('test', new.test_en, 'result', new.result, 'pass', new.pass) end);
 return case when tg_op = 'DELETE' then old else new end;
end $$;
create trigger qc_guard before insert or update or delete on public.qc_results for each row execute function public.qc_guard();

-- overview for the portal
create view public.batch_overview with (security_invoker = true) as
select b.*,
 (select count(*) from public.packs p where p.batch_id = b.id) as packs,
 (select coalesce(sum(p.check_count),0) from public.packs p where p.batch_id = b.id) as checks,
 (select count(*) from public.packs p where p.batch_id = b.id and p.check_count > 2) as flagged,
 (select count(*) from public.qc_results q where q.batch_id = b.id) as tests,
 (select count(*) from public.qc_results q where q.batch_id = b.id and q.pass and coalesce(q.result,'') <> '') as tests_passed
from public.batches b;
