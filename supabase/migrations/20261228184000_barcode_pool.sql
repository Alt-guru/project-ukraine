-- Barcode pool: labels are printed first, and assigned to a batch only after its quality control passes.
create table public.barcode_rolls(
 id uuid primary key default gen_random_uuid(),
 roll_no int generated always as identity unique,
 size int not null check (size > 0),
 note text,
 created_by uuid references auth.users(id) on delete set null default auth.uid(),
 created_at timestamptz not null default now()
);
alter table public.barcode_rolls enable row level security;
create policy rolls_read on public.barcode_rolls for select to authenticated using ((select public.has_role('lab')));

alter table public.packs alter column batch_id drop not null;
alter table public.packs
 add column roll_id uuid references public.barcode_rolls(id) on delete restrict,
 add column roll_seq int,
 add column assigned_at timestamptz,
 add column assigned_by uuid references auth.users(id) on delete set null,
 add constraint packs_has_home check (batch_id is not null or roll_id is not null),
 add constraint packs_roll_seq check ((roll_id is null) = (roll_seq is null));
create unique index packs_roll on public.packs(roll_id, roll_seq) where roll_id is not null;

create function public.today_kyiv() returns date language sql stable set search_path='' as $$
 select (now() at time zone 'Europe/Kyiv')::date
$$;

-- true only when the batch has results and every one is filled in and passed
create function public.batch_qc_ok(p_batch uuid) returns boolean
language sql stable security definer set search_path='' as $$
 select count(*) > 0 and bool_and(q.pass and btrim(coalesce(q.result,'')) <> '')
 from public.qc_results q where q.batch_id = p_batch
$$;

create function public.create_barcode_roll(p_count int, p_note text default null) returns jsonb
language plpgsql security definer set search_path='' as $$
declare alphabet text := 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'; r public.barcode_rolls; made int := 0; added int;
begin
 if not public.has_role('lab') then raise exception 'Not allowed'; end if;
 if p_count is null or p_count < 1 or p_count > 20000 then raise exception 'Choose between 1 and 20 000 barcodes per roll'; end if;
 insert into public.barcode_rolls(size, note) values (p_count, nullif(btrim(p_note),'')) returning * into r;
 while made < p_count loop
  with fresh as (
   select distinct (select string_agg(substr(alphabet, (get_byte(g.b, i) % 32) + 1, 1), '' order by i) from generate_series(0, 11) i) as code
   from (select extensions.gen_random_bytes(12) as b from generate_series(1, p_count - made)) g),
  numbered as (
   select f.code, row_number() over (order by f.code) as n from fresh f
   where not exists (select 1 from public.packs p where p.code = f.code)),
  ins as (
   insert into public.packs(code, roll_id, roll_seq) select code, r.id, made + n from numbered returning 1)
  select count(*) into added from ins;
  made := made + added;
 end loop;
 perform public.audit('roll', r.id::text, 'roll created', jsonb_build_object('roll', r.roll_no, 'count', made));
 return jsonb_build_object('id', r.id, 'roll_no', r.roll_no, 'size', made);
end $$;

create function public.assign_barcodes(p_batch uuid, p_roll uuid, p_from int, p_to int) returns jsonb
language plpgsql security definer set search_path='' as $$
declare b public.batches; r public.barcode_rolls; taken int; first_taken int; done int; skipped int;
begin
 if not public.has_role('lab') then raise exception 'Not allowed'; end if;
 select * into b from public.batches where id = p_batch for update;
 if not found then raise exception 'Batch not found'; end if;
 if b.is_demo then raise exception 'Barcodes cannot be assigned to a demonstration batch'; end if;
 if b.status = 'recalled' then raise exception 'The batch is recalled'; end if;
 if b.status = 'released' and not public.has_role('qp') then raise exception 'Only a qualified person can add barcodes to a released batch'; end if;
 if not public.batch_qc_ok(p_batch) then raise exception 'Barcodes can be assigned only after every quality control test has a result and has passed'; end if;
 select * into r from public.barcode_rolls where id = p_roll;
 if not found then raise exception 'Roll not found'; end if;
 if p_from is null or p_to is null or p_from < 1 or p_to < p_from or p_to > r.size then
  raise exception 'Choose a range between 1 and %', r.size; end if;
 perform 1 from public.packs where roll_id = p_roll and roll_seq between p_from and p_to order by roll_seq for update;
 select count(*), min(roll_seq) into taken, first_taken from public.packs
  where roll_id = p_roll and roll_seq between p_from and p_to and batch_id is not null;
 if taken > 0 then raise exception '% barcode(s) in this range are already assigned (first: no. %)', taken, first_taken; end if;
 select count(*) into skipped from public.packs where roll_id = p_roll and roll_seq between p_from and p_to and voided;
 update public.packs set batch_id = p_batch, assigned_at = now(), assigned_by = auth.uid()
  where roll_id = p_roll and roll_seq between p_from and p_to and not voided;
 get diagnostics done = row_count;
 if done = 0 then raise exception 'Every barcode in this range is void'; end if;
 perform public.audit('batch', p_batch::text, 'barcodes assigned',
  jsonb_build_object('lot', b.lot, 'roll', r.roll_no, 'from', p_from, 'to', p_to, 'count', done, 'void_skipped', skipped));
 return jsonb_build_object('assigned', done, 'void_skipped', skipped);
end $$;

-- undo a wrong assignment, before release only
create function public.unassign_barcodes(p_batch uuid, p_roll uuid, p_from int, p_to int) returns int
language plpgsql security definer set search_path='' as $$
declare b public.batches; n int;
begin
 if not public.has_role('qp') then raise exception 'Only a qualified person can take barcodes off a batch'; end if;
 select * into b from public.batches where id = p_batch for update;
 if not found then raise exception 'Batch not found'; end if;
 if b.status in ('released','recalled') then raise exception 'Barcodes of a released batch cannot be moved. Void them instead.'; end if;
 update public.packs set batch_id = null, assigned_at = null, assigned_by = null
  where batch_id = p_batch and roll_id = p_roll and roll_seq between p_from and p_to;
 get diagnostics n = row_count;
 if n = 0 then raise exception 'No barcodes of this batch in that range'; end if;
 perform public.audit('batch', p_batch::text, 'barcodes taken off', jsonb_build_object('lot', b.lot, 'from', p_from, 'to', p_to, 'count', n));
 return n;
end $$;

-- damaged or lost labels that were never put on a batch
create function public.void_barcodes(p_roll uuid, p_from int, p_to int) returns int
language plpgsql security definer set search_path='' as $$
declare n int; rn int;
begin
 if not public.has_role('lab') then raise exception 'Not allowed'; end if;
 select roll_no into rn from public.barcode_rolls where id = p_roll;
 if not found then raise exception 'Roll not found'; end if;
 if exists (select 1 from public.packs where roll_id = p_roll and roll_seq between p_from and p_to and batch_id is not null) then
  raise exception 'This range contains barcodes assigned to a batch. A qualified person voids those one by one.'; end if;
 update public.packs set voided = true where roll_id = p_roll and roll_seq between p_from and p_to and not voided;
 get diagnostics n = row_count;
 if n = 0 then raise exception 'Nothing to void in that range'; end if;
 perform public.audit('roll', p_roll::text, 'barcodes voided', jsonb_build_object('roll', rn, 'from', p_from, 'to', p_to, 'count', n));
 return n;
end $$;

create view public.roll_overview with (security_invoker = true) as
select r.*, c.free, c.assigned, c.voided, c.next_free
from public.barcode_rolls r
cross join lateral (
 select count(*) filter (where p.batch_id is null and not p.voided) as free,
  count(*) filter (where p.batch_id is not null) as assigned,
  count(*) filter (where p.voided) as voided,
  min(p.roll_seq) filter (where p.batch_id is null and not p.voided) as next_free
 from public.packs p where p.roll_id = r.id) c;

-- contiguous ranges of a roll per batch
create view public.roll_ranges with (security_invoker = true) as
select x.roll_id, r.roll_no, x.batch_id, b.lot, b.status, min(x.roll_seq) as seq_from, max(x.roll_seq) as seq_to, count(*) as n
from (select p.roll_id, p.batch_id, p.roll_seq,
  p.roll_seq - row_number() over (partition by p.roll_id, p.batch_id order by p.roll_seq) as grp
 from public.packs p where p.roll_id is not null and p.batch_id is not null) x
join public.barcode_rolls r on r.id = x.roll_id
join public.batches b on b.id = x.batch_id
group by x.roll_id, r.roll_no, x.batch_id, b.lot, b.status, x.grp;

-- Public check: unassigned barcodes, Kyiv dates, reloads within 5 minutes count once
create or replace function public.verify_pack(p_code text) returns jsonb
language plpgsql security definer set search_path='' as $$
declare
 c text := upper(regexp_replace(coalesce(p_code,''), '[^A-Za-z0-9]', '', 'g'));
 p public.packs; b public.batches; outcome text; qc jsonb; again boolean; prev int;
begin
 if length(c) <> 12 then return jsonb_build_object('found', false, 'error', 'format'); end if;
 select * into p from public.packs where code = c for update;
 if not found or p.voided then
  insert into public.scan_events(code, found, outcome) values (c, false, case when p.code is null then 'not_found' else 'voided' end);
  return jsonb_build_object('found', false);
 end if;
 if p.batch_id is null then
  insert into public.scan_events(code, found, outcome) values (c, true, 'unassigned');
  return jsonb_build_object('found', true, 'outcome', 'unassigned', 'code', c);
 end if;
 select * into b from public.batches where id = p.batch_id;
 again := not b.is_demo and p.last_checked_at > now() - interval '5 minutes';
 prev := case when again then greatest(p.check_count - 1, 0) else p.check_count end;

 outcome := case
  when b.status in ('draft','quarantine') then 'unreleased'
  when b.status = 'recalled' then 'recalled'
  when b.expiry_date < public.today_kyiv() then 'expired'
  when prev >= 2 then 'seen'
  else 'ok' end;

 if not again then
  insert into public.scan_events(code, found, outcome) values (c, true, outcome);
 end if;
 if outcome = 'unreleased' then
  return jsonb_build_object('found', true, 'outcome', outcome, 'code', c, 'lot', b.lot);
 end if;
 if not b.is_demo and not again then
  update public.packs set check_count = check_count + 1,
   first_checked_at = coalesce(first_checked_at, now()), last_checked_at = now()
  where code = c;
 end if;

 select coalesce(jsonb_agg(jsonb_build_object('test_en', q.test_en, 'test_uk', q.test_uk, 'method', q.method,
   'spec_en', q.spec_en, 'spec_uk', q.spec_uk, 'result', q.result, 'pass', q.pass) order by q.pos), '[]')
  into qc from public.qc_results q where q.batch_id = b.id;

 return jsonb_build_object(
  'found', true, 'outcome', outcome, 'code', c, 'demo', b.is_demo,
  'lot', b.lot, 'product', b.product, 'site', b.site,
  'mfg_date', b.mfg_date, 'expiry_date', b.expiry_date, 'release_date', b.release_date,
  'recall_date', b.recall_date, 'recall_reason_en', b.recall_reason_en, 'recall_reason_uk', b.recall_reason_uk,
  'previous_checks', prev, 'first_checked_at', p.first_checked_at,
  'coa_path', b.coa_path, 'qc', qc);
end $$;

-- Batch rules, tightened: a released batch is frozen apart from notes and a QP recall; release data cannot be pre-filled
create or replace function public.batches_guard() returns trigger
language plpgsql security definer set search_path='' as $$
declare uid uuid := auth.uid(); bad int; n int; changed jsonb; free_keys text[];
begin
 if tg_op = 'INSERT' then
  if uid is not null and new.status not in ('draft','quarantine') then raise exception 'A new batch starts as draft'; end if;
  if uid is not null and new.is_demo then raise exception 'Demo batches cannot be created here'; end if;
  new.release_date := null; new.released_by := null; new.released_by_name := null; new.recall_date := null;
  if uid is not null then new.created_by := uid; new.recall_reason_en := null; new.recall_reason_uk := null; end if;
  perform public.audit('batch', new.id::text, 'created', jsonb_build_object('lot', new.lot));
  return new;
 end if;
 if tg_op = 'DELETE' then
  perform public.audit('batch', old.id::text, 'deleted', jsonb_build_object('lot', old.lot));
  return old;
 end if;

 new.updated_at := now();
 if new.status = 'recalled' then new.recall_date := coalesce(new.recall_date, public.today_kyiv()); end if;
 if uid is null then return new; end if;  -- maintenance from the SQL editor
 if new.id <> old.id or new.is_demo <> old.is_demo or new.created_by is distinct from old.created_by or new.created_at <> old.created_at then
  raise exception 'Not allowed'; end if;

 if new.status = 'released' and old.status <> 'released' then
  if old.status not in ('draft','quarantine') then raise exception 'Only a draft or quarantined batch can be released'; end if;
  if not public.has_role('qp') then raise exception 'Only a qualified person can release a batch'; end if;
  select count(*), count(*) filter (where not pass or btrim(coalesce(result,'')) = '') into n, bad from public.qc_results where batch_id = new.id;
  if n = 0 then raise exception 'Enter the quality control results before release'; end if;
  if bad > 0 then raise exception '% test(s) have no result or did not pass', bad; end if;
  new.release_date := public.today_kyiv();
  new.released_by := uid;
  new.released_by_name := (select coalesce(full_name, email) from public.staff where user_id = uid);
 else
  new.release_date := old.release_date; new.released_by := old.released_by; new.released_by_name := old.released_by_name;
 end if;

 if new.status = 'recalled' and old.status <> 'recalled' then
  if old.status <> 'released' then raise exception 'Only a released batch can be recalled'; end if;
  if not public.has_role('qp') then raise exception 'Only a qualified person can recall a batch'; end if;
  if btrim(coalesce(new.recall_reason_en,'')) = '' then raise exception 'Give the reason for the recall'; end if;
 elsif old.status in ('released','recalled') and new.status <> old.status then
  raise exception 'A released or recalled batch cannot go back to %', new.status;
 end if;

 select jsonb_object_agg(k, v) into changed from jsonb_each(to_jsonb(new)) as e(k, v)
  where k <> 'updated_at' and v is distinct from (to_jsonb(old) -> k);
 if old.status in ('released','recalled') and changed is not null then
  free_keys := array['notes'];
  if public.has_role('qp') and new.status = 'recalled' then free_keys := free_keys || array['status','recall_date','recall_reason_en','recall_reason_uk']; end if;
  if exists (select 1 from jsonb_object_keys(changed) k where k <> all(free_keys)) then
   raise exception 'A released batch cannot be edited. Recall it instead.'; end if;
 end if;

 if new.status <> old.status then
  perform public.audit('batch', new.id::text, 'status:' || new.status::text, changed || jsonb_build_object('lot', new.lot, 'from', old.status));
 elsif changed is not null then
  perform public.audit('batch', new.id::text, 'edited', changed);
 end if;
 return new;
end $$;

create or replace function public.qc_guard() returns trigger
language plpgsql security definer set search_path='' as $$
declare bid uuid := case when tg_op = 'DELETE' then old.batch_id else new.batch_id end; st public.batch_status;
begin
 select status into st from public.batches where id = bid for share;  -- waits for a release in progress
 if auth.uid() is not null and st in ('released','recalled') then raise exception 'Results of a released batch cannot be changed'; end if;
 if tg_op <> 'DELETE' then new.result := btrim(coalesce(new.result,'')); end if;
 perform public.audit('qc', bid::text, lower(tg_op),
   case when tg_op = 'DELETE' then to_jsonb(old) else jsonb_build_object('test', new.test_en, 'result', new.result, 'pass', new.pass) end);
 return case when tg_op = 'DELETE' then old else new end;
end $$;

create or replace function public.import_packs(p_batch uuid, p_codes text[]) returns jsonb
language plpgsql security definer set search_path='' as $$
declare st public.batch_status; lot text; demo boolean; total int; okn int; valid text[]; added int; elsewhere int;
begin
 if not public.has_role('lab') then raise exception 'Not allowed'; end if;
 select status, b.lot, b.is_demo into st, lot, demo from public.batches b where id = p_batch;
 if not found then raise exception 'Batch not found'; end if;
 if demo then raise exception 'Codes cannot be added to a demonstration batch'; end if;
 if st = 'recalled' then raise exception 'The batch is recalled'; end if;
 if coalesce(array_length(p_codes, 1), 0) > 50000 then raise exception 'At most 50 000 codes per import'; end if;
 select count(*), count(*) filter (where x ~ '^[A-Z0-9]{12}$'), array_agg(distinct x) filter (where x ~ '^[A-Z0-9]{12}$')
  into total, okn, valid
  from (select upper(regexp_replace(c, '[^A-Za-z0-9]', '', 'g')) x from unnest(p_codes) c where btrim(coalesce(c,'')) <> '') s;
 valid := coalesce(valid, '{}');
 select count(*) into elsewhere from public.packs where code = any(valid) and batch_id is distinct from p_batch;
 with ins as (insert into public.packs(code, batch_id) select unnest(valid), p_batch on conflict do nothing returning 1)
 select count(*) into added from ins;
 perform public.audit('batch', p_batch::text, 'codes imported', jsonb_build_object('lot', lot, 'count', added));
 return jsonb_build_object('lines', total, 'added', added, 'invalid', total - okn, 'repeated', okn - cardinality(valid),
  'already_in_batch', cardinality(valid) - added - elsewhere, 'in_other_batch', elsewhere);
end $$;

-- a password reset also ends that person's open sessions
create or replace function public.admin_create_staff(p_email text, p_password text, p_role public.staff_role, p_name text) returns uuid
language plpgsql security definer set search_path='' as $$
declare uid uuid; e text := lower(trim(p_email));
begin
 if not public.has_role('admin') then raise exception 'Only an administrator can add staff'; end if;
 if e !~ '^[^@\s]+@[^@\s]+\.[^@\s]+$' then raise exception 'Enter a valid e-mail address'; end if;
 if length(coalesce(p_password,'')) < 10 then raise exception 'The temporary password needs at least 10 characters'; end if;
 select id into uid from auth.users where lower(email) = e;
 if uid = auth.uid() then raise exception 'Change your own password with "Change password"'; end if;
 if uid is null then
  uid := gen_random_uuid();
  insert into auth.users(instance_id, id, aud, role, email, encrypted_password, email_confirmed_at,
   raw_app_meta_data, raw_user_meta_data, created_at, updated_at,
   confirmation_token, email_change, email_change_token_new, recovery_token)
  values ('00000000-0000-0000-0000-000000000000', uid, 'authenticated', 'authenticated', e,
   extensions.crypt(p_password, extensions.gen_salt('bf')), now(),
   '{"provider":"email","providers":["email"]}', '{}', now(), now(), '', '', '', '');
  insert into auth.identities(id, user_id, provider_id, identity_data, provider, last_sign_in_at, created_at, updated_at)
  values (gen_random_uuid(), uid, uid::text, jsonb_build_object('sub', uid::text, 'email', e, 'email_verified', true), 'email', now(), now(), now());
 else
  update auth.users set encrypted_password = extensions.crypt(p_password, extensions.gen_salt('bf')),
   email_confirmed_at = coalesce(email_confirmed_at, now()), updated_at = now() where id = uid;
  delete from auth.sessions where user_id = uid;
 end if;
 insert into public.staff(user_id, email, full_name, role, active, must_change_password)
 values (uid, e, nullif(trim(p_name),''), p_role, true, true)
 on conflict (user_id) do update set role = excluded.role, full_name = excluded.full_name, active = true, must_change_password = true;
 perform public.audit('staff', uid::text, 'account set', jsonb_build_object('email', e, 'role', p_role));
 return uid;
end $$;

-- a certificate used by a released or recalled batch can be neither replaced nor deleted
drop policy coa_staff_update on storage.objects;
drop policy coa_staff_delete on storage.objects;
create policy coa_staff_delete on storage.objects for delete to authenticated using (
 bucket_id = 'coa' and (select public.has_role('lab'))
 and not exists (select 1 from public.batches b where b.coa_path = storage.objects.name and b.status in ('released','recalled')));

revoke execute on function public.create_barcode_roll(int,text), public.assign_barcodes(uuid,uuid,int,int), public.unassign_barcodes(uuid,uuid,int,int),
 public.void_barcodes(uuid,int,int), public.batch_qc_ok(uuid), public.today_kyiv() from public, anon;
grant execute on function public.create_barcode_roll(int,text), public.assign_barcodes(uuid,uuid,int,int), public.unassign_barcodes(uuid,uuid,int,int),
 public.void_barcodes(uuid,int,int) to authenticated;
revoke execute on function public.batch_qc_ok(uuid) from authenticated;

-- the QC template once described a 0.5 mL container; the pen holds a 3 mL cartridge
update public.qc_results q set spec_en = '≥ 3.0 mL', spec_uk = '≥ 3,0 мл', result = '3.05 mL'
from public.batches b where b.id = q.batch_id and b.is_demo and q.test_en = 'Extractable volume';
