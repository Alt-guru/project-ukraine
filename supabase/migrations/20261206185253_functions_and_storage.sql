-- Public check of one carton code. The only thing anonymous visitors can call.
create function public.verify_pack(p_code text) returns jsonb
language plpgsql security definer set search_path='' as $$
declare
 c text := upper(regexp_replace(coalesce(p_code,''), '[^A-Za-z0-9]', '', 'g'));
 p public.packs; b public.batches; outcome text; qc jsonb;
begin
 if length(c) <> 12 then return jsonb_build_object('found', false, 'error', 'format'); end if;
 select * into p from public.packs where code = c for update;
 if not found or p.voided then
  insert into public.scan_events(code, found, outcome) values (c, false, case when p.code is null then 'not_found' else 'voided' end);
  return jsonb_build_object('found', false);
 end if;
 select * into b from public.batches where id = p.batch_id;

 outcome := case
  when b.status in ('draft','quarantine') then 'unreleased'
  when b.status = 'recalled' then 'recalled'
  when b.expiry_date < current_date then 'expired'
  when p.check_count >= 2 then 'seen'
  else 'ok' end;

 insert into public.scan_events(code, found, outcome) values (c, true, outcome);
 if not b.is_demo then
  update public.packs set check_count = check_count + 1,
   first_checked_at = coalesce(first_checked_at, now()), last_checked_at = now()
  where code = c;
 end if;

 if outcome = 'unreleased' then
  return jsonb_build_object('found', true, 'outcome', outcome, 'code', c, 'lot', b.lot);
 end if;

 select coalesce(jsonb_agg(jsonb_build_object('test_en', q.test_en, 'test_uk', q.test_uk, 'method', q.method,
   'spec_en', q.spec_en, 'spec_uk', q.spec_uk, 'result', q.result, 'pass', q.pass) order by q.pos), '[]')
  into qc from public.qc_results q where q.batch_id = b.id;

 return jsonb_build_object(
  'found', true, 'outcome', outcome, 'code', c, 'demo', b.is_demo,
  'lot', b.lot, 'product', b.product, 'site', b.site,
  'mfg_date', b.mfg_date, 'expiry_date', b.expiry_date, 'release_date', b.release_date,
  'recall_date', b.recall_date, 'recall_reason_en', b.recall_reason_en, 'recall_reason_uk', b.recall_reason_uk,
  'previous_checks', p.check_count, 'first_checked_at', p.first_checked_at,
  'coa_path', b.coa_path, 'qc', qc);
end $$;
revoke execute on function public.verify_pack(text) from public;
grant execute on function public.verify_pack(text) to anon, authenticated;

-- Random serial codes for a batch (unambiguous alphabet: no 0/O, 1/I).
create function public.generate_packs(p_batch uuid, p_count int) returns int
language plpgsql security definer set search_path='' as $$
declare alphabet text := 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'; made int := 0; added int; st public.batch_status; lot text;
begin
 if not public.has_role('lab') then raise exception 'Not allowed'; end if;
 if p_count is null or p_count < 1 or p_count > 50000 then raise exception 'Choose between 1 and 50 000 codes'; end if;
 select status, b.lot into st, lot from public.batches b where id = p_batch;
 if not found then raise exception 'Batch not found'; end if;
 if st = 'recalled' then raise exception 'The batch is recalled'; end if;
 while made < p_count loop
  with ins as (
   insert into public.packs(code, batch_id)
   select (select string_agg(substr(alphabet, (get_byte(g.r, i) % 32) + 1, 1), '' order by i) from generate_series(0, 11) i), p_batch
   from (select extensions.gen_random_bytes(12) as r from generate_series(1, p_count - made)) g
   on conflict do nothing returning 1)
  select count(*) into added from ins;
  made := made + added;
 end loop;
 perform public.audit('batch', p_batch::text, 'codes generated', jsonb_build_object('lot', lot, 'count', made));
 return made;
end $$;

-- Codes that came from the packaging line's own serialisation system.
create function public.import_packs(p_batch uuid, p_codes text[]) returns jsonb
language plpgsql security definer set search_path='' as $$
declare st public.batch_status; lot text; total int; valid text[]; added int; elsewhere int;
begin
 if not public.has_role('lab') then raise exception 'Not allowed'; end if;
 select status, b.lot into st, lot from public.batches b where id = p_batch;
 if not found then raise exception 'Batch not found'; end if;
 if st = 'recalled' then raise exception 'The batch is recalled'; end if;
 if coalesce(array_length(p_codes, 1), 0) > 50000 then raise exception 'At most 50 000 codes per import'; end if;
 select count(*), array_agg(distinct x) filter (where x ~ '^[A-Z0-9]{12}$')
  into total, valid
  from (select upper(regexp_replace(c, '[^A-Za-z0-9]', '', 'g')) x from unnest(p_codes) c where coalesce(trim(c),'') <> '') s;
 select count(*) into elsewhere from public.packs where code = any(coalesce(valid, '{}')) and batch_id <> p_batch;
 with ins as (insert into public.packs(code, batch_id) select unnest(coalesce(valid, '{}')), p_batch on conflict do nothing returning 1)
 select count(*) into added from ins;
 perform public.audit('batch', p_batch::text, 'codes imported', jsonb_build_object('lot', lot, 'count', added));
 return jsonb_build_object('lines', total, 'added', added, 'invalid', total - coalesce(array_length(valid, 1), 0),
  'already_in_batch', coalesce(array_length(valid, 1), 0) - added - elsewhere, 'in_other_batch', elsewhere);
end $$;

create function public.set_pack_void(p_code text, p_void boolean) returns void
language plpgsql security definer set search_path='' as $$
declare c text := upper(regexp_replace(coalesce(p_code,''), '[^A-Za-z0-9]', '', 'g'));
begin
 if not public.has_role('qp') then raise exception 'Only a qualified person can void a code'; end if;
 update public.packs set voided = p_void where code = c;
 if not found then raise exception 'Code not found'; end if;
 perform public.audit('pack', c, case when p_void then 'voided' else 'restored' end, null);
end $$;

-- Staff accounts are created by an administrator from the portal.
create function public.admin_create_staff(p_email text, p_password text, p_role public.staff_role, p_name text) returns uuid
language plpgsql security definer set search_path='' as $$
declare uid uuid; e text := lower(trim(p_email));
begin
 if not public.has_role('admin') then raise exception 'Only an administrator can add staff'; end if;
 if e !~ '^[^@\s]+@[^@\s]+\.[^@\s]+$' then raise exception 'Enter a valid e-mail address'; end if;
 if length(coalesce(p_password,'')) < 10 then raise exception 'The temporary password needs at least 10 characters'; end if;
 select id into uid from auth.users where lower(email) = e;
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
  update auth.users set encrypted_password = extensions.crypt(p_password, extensions.gen_salt('bf')), updated_at = now() where id = uid;
 end if;
 insert into public.staff(user_id, email, full_name, role, active, must_change_password)
 values (uid, e, nullif(trim(p_name),''), p_role, true, true)
 on conflict (user_id) do update set role = excluded.role, full_name = excluded.full_name, active = true, must_change_password = true;
 perform public.audit('staff', uid::text, 'account set', jsonb_build_object('email', e, 'role', p_role));
 return uid;
end $$;

create function public.admin_set_staff(p_user uuid, p_role public.staff_role, p_active boolean) returns void
language plpgsql security definer set search_path='' as $$
begin
 if not public.has_role('admin') then raise exception 'Only an administrator can change staff'; end if;
 if p_user = auth.uid() and (p_role <> 'admin' or not p_active) then raise exception 'You cannot remove your own administrator rights'; end if;
 update public.staff set role = p_role, active = p_active where user_id = p_user;
 perform public.audit('staff', p_user::text, 'changed', jsonb_build_object('role', p_role, 'active', p_active));
end $$;

create function public.password_changed() returns void
language sql security definer set search_path='' as $$
 update public.staff set must_change_password = false where user_id = auth.uid()
$$;

revoke execute on function public.generate_packs(uuid,int), public.import_packs(uuid,text[]), public.set_pack_void(text,boolean),
 public.admin_create_staff(text,text,public.staff_role,text), public.admin_set_staff(uuid,public.staff_role,boolean),
 public.password_changed(), public.my_role(), public.has_role(public.staff_role) from public, anon;
grant execute on function public.generate_packs(uuid,int), public.import_packs(uuid,text[]), public.set_pack_void(text,boolean),
 public.admin_create_staff(text,text,public.staff_role,text), public.admin_set_staff(uuid,public.staff_role,boolean),
 public.password_changed(), public.my_role(), public.has_role(public.staff_role) to authenticated;
revoke execute on function public.batches_guard(), public.qc_guard() from public, anon, authenticated;

-- Certificates of analysis: readable by anyone with the link, written only by staff.
insert into storage.buckets(id, name, public, file_size_limit, allowed_mime_types)
values ('coa', 'coa', true, 10485760, '{application/pdf}');
create policy coa_staff_insert on storage.objects for insert to authenticated with check (bucket_id = 'coa' and (select public.has_role('lab')));
create policy coa_staff_update on storage.objects for update to authenticated using (bucket_id = 'coa' and (select public.has_role('lab')));
create policy coa_staff_delete on storage.objects for delete to authenticated using (bucket_id = 'coa' and (select public.has_role('lab')));
