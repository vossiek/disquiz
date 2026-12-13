-- DisQuiz: Hinweise von Spielerinnen und Spielern
-- Einmal im SQL-Editor von Supabase ausführen (nach metrics.sql, das die Tabelle dq_admins anlegt).

-- 1. Tabelle für Hinweise. Enthält die Frage, die Antworten und den Hinweis, keine Adresse, keine Kennung, keine Spielernamen.
--    kind 'frage' = Hinweis zu einer gestellten Frage, 'marke' = fehlende, neue oder verschwundene Eigenmarke.
create table if not exists public.dq_feedback (
  id       bigint generated always as identity primary key,
  ts       timestamptz not null default now(),
  kind     text  not null check (kind in ('frage','marke')),
  page     text  not null check (page in ('party','solo','beta','sanse')),
  data     jsonb not null default '{}'::jsonb check (pg_column_size(data) < 4000),
  erledigt boolean not null default false
);
create index if not exists dq_feedback_ts on public.dq_feedback (ts);

-- 2. Von außen darf man nur neue Hinweise anlegen, nichts lesen, ändern oder löschen.
alter table public.dq_feedback enable row level security;
revoke all on public.dq_feedback from anon, authenticated;
grant insert (kind, page, data) on public.dq_feedback to anon, authenticated;
drop policy if exists "dq_feedback insert" on public.dq_feedback;
create policy "dq_feedback insert" on public.dq_feedback for insert to anon, authenticated with check (true);

-- 3. Liste für das Dashboard, nur für Adressen aus dq_admins. Offene zuerst, dann die neuesten.
create or replace function public.dq_feedback_list(days int default 90)
returns jsonb language plpgsql security definer set search_path = public as $$
begin
  if not exists (select 1 from dq_admins a where lower(a.email) = lower(auth.jwt() ->> 'email')) then
    raise exception 'Kein Zugriff' using errcode = '42501';
  end if;
  return coalesce((select jsonb_agg(jsonb_build_object('id', t.id, 'ts', t.ts, 'kind', t.kind, 'page', t.page, 'data', t.data, 'erledigt', t.erledigt)
    order by t.erledigt, t.ts desc)
    from (select * from dq_feedback
          where ts >= now() - make_interval(days => least(greatest(coalesce(days, 90), 1), 3650))
          order by erledigt, ts desc limit 500) t), '[]'::jsonb);
end $$;
revoke all on function public.dq_feedback_list(int) from public, anon;
grant execute on function public.dq_feedback_list(int) to authenticated;

-- 4. Hinweis als erledigt markieren (oder wieder öffnen), ebenfalls nur für dq_admins.
create or replace function public.dq_feedback_done(fid bigint, done boolean default true)
returns void language plpgsql security definer set search_path = public as $$
begin
  if not exists (select 1 from dq_admins a where lower(a.email) = lower(auth.jwt() ->> 'email')) then
    raise exception 'Kein Zugriff' using errcode = '42501';
  end if;
  update dq_feedback set erledigt = coalesce(done, true) where id = fid;
end $$;
revoke all on function public.dq_feedback_done(bigint, boolean) from public, anon;
grant execute on function public.dq_feedback_done(bigint, boolean) to authenticated;
