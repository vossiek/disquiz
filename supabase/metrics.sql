-- DisQuiz: anonyme Nutzungszahlen
-- Einmal im SQL-Editor von Supabase ausführen. Danach in der letzten Zeile die eigene E-Mail-Adresse eintragen
-- (die Adresse, mit der man sich bei DisQuiz anmeldet) und diese Zeile ebenfalls ausführen.

-- 1. Tabelle für die Zähler. Sie enthält keine personenbezogenen Daten: keine Adresse, keine Kennung, keine Namen.
create table if not exists public.dq_events (
  id   bigint generated always as identity primary key,
  ts   timestamptz not null default now(),
  ev   text  not null check (ev in ('visit','start','finish')),
  page text  not null check (page in ('party','solo','beta','sanse')),
  data jsonb not null default '{}'::jsonb check (pg_column_size(data) < 600)
);
create index if not exists dq_events_ts on public.dq_events (ts);

-- 2. Von außen darf man nur neue Zeilen anlegen, nichts lesen, ändern oder löschen.
alter table public.dq_events enable row level security;
revoke all on public.dq_events from anon, authenticated;
grant insert (ev, page, data) on public.dq_events to anon, authenticated;
drop policy if exists "dq_events insert" on public.dq_events;
create policy "dq_events insert" on public.dq_events for insert to anon, authenticated with check (true);

-- 3. Wer das Dashboard sehen darf. Die Tabelle ist von außen nicht lesbar.
create table if not exists public.dq_admins (email text primary key);
alter table public.dq_admins enable row level security;
revoke all on public.dq_admins from anon, authenticated;

-- 4. Auswertung für das Dashboard. Liefert nur Summen und nur an angemeldete Personen aus dq_admins.
create or replace function public.dq_stats(days int default 30)
returns jsonb language plpgsql security definer set search_path = public as $$
declare
  d int := least(greatest(coalesce(days, 30), 1), 365);
  since timestamptz := date_trunc('day', now() at time zone 'Europe/Berlin') at time zone 'Europe/Berlin' - make_interval(days => d - 1);
  r jsonb;
begin
  if not exists (select 1 from dq_admins a where lower(a.email) = lower(auth.jwt() ->> 'email')) then
    raise exception 'Kein Zugriff' using errcode = '42501';
  end if;
  select jsonb_build_object(
    'days', d,
    'from', (since at time zone 'Europe/Berlin')::date,
    'to', (now() at time zone 'Europe/Berlin')::date,
    'first', (select (min(ts) at time zone 'Europe/Berlin')::date from dq_events),
    'daily', coalesce((select jsonb_agg(jsonb_build_object('d', t.d, 'page', t.page, 'ev', t.ev, 'n', t.n) order by t.d)
      from (select (ts at time zone 'Europe/Berlin')::date d, page, ev, count(*) n
            from dq_events where ts >= since group by 1, 2, 3) t), '[]'::jsonb),
    'starts', coalesce((select jsonb_agg(jsonb_build_object('page', t.page, 'mode', t.mode, 'rounds', t.rounds, 'teams', t.teams,
        'master', t.master, 'regional', t.regional, 'n', t.n))
      from (select page, data ->> 'mode' mode, (data ->> 'rounds')::int rounds, (data ->> 'teams')::int teams,
                   coalesce((data ->> 'master')::boolean, false) master, coalesce((data ->> 'regional')::boolean, false) regional, count(*) n
            from dq_events where ts >= since and ev = 'start' group by 1, 2, 3, 4, 5, 6) t), '[]'::jsonb),
    'finishes', coalesce((select jsonb_agg(jsonb_build_object('page', t.page, 'mode', t.mode, 'n', t.n))
      from (select page, data ->> 'mode' mode, count(*) n
            from dq_events where ts >= since and ev = 'finish' group by 1, 2) t), '[]'::jsonb),
    'solo', coalesce((select jsonb_agg(jsonb_build_object('rank', t.rank, 'n', t.n, 'pts', t.pts))
      from (select (data ->> 'rank')::int rank, count(*) n, round(avg((data ->> 'pts')::numeric), 1) pts
            from dq_events where ts >= since and ev = 'finish' and data ->> 'mode' = 'solo' and data ? 'rank' group by 1) t), '[]'::jsonb)
  ) into r;
  return r;
end $$;
revoke all on function public.dq_stats(int) from public, anon;
grant execute on function public.dq_stats(int) to authenticated;

-- 5. Eigene Adresse eintragen (Platzhalter ersetzen), dann ausführen:
-- insert into public.dq_admins (email) values ('name@beispiel.de') on conflict do nothing;
