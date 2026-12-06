create policy coa_staff_select on storage.objects for select to authenticated using (bucket_id = 'coa' and (select public.has_role('lab')));
