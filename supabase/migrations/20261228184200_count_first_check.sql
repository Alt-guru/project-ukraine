-- verify_pack: last_checked_at is null before the first check, which made "again" null and skipped the count.
do $$
declare d text := pg_get_functiondef('public.verify_pack(text)'::regprocedure);
 a text := 'again := not b.is_demo and p.last_checked_at > now() - interval ''5 minutes'';';
 b text := 'again := not b.is_demo and coalesce(p.last_checked_at > now() - interval ''5 minutes'', false);';
begin
 if position(a in d) = 0 then raise exception 'verify_pack is not in the expected form'; end if;
 execute replace(d, a, b);
end $$;
