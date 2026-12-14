-- DisQuiz: anonyme Nutzungszahlen
-- Einmal im SQL-Editor von Supabase ausführen. Nach Änderungen an dieser Datei einfach komplett erneut ausführen, alles ist wiederholbar. Danach in der letzten Zeile die eigene E-Mail-Adresse eintragen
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

-- 1b. Land, aus dem ein Zähler kommt (cc, z. B. DE). Supabase läuft hinter Cloudflare, das zu jeder Anfrage das Land der
--     IP-Adresse als Kopfzeile cf-ipcountry mitschickt. Gespeichert wird nur dieses Kürzel, nie die IP-Adresse. Die Spalte setzt
--     allein der Trigger, von außen kann man sie nicht befüllen (siehe Rechte unter 2.).
alter table public.dq_events add column if not exists cc text check (cc ~ '^[A-Z]{2}$');
create or replace function public.dq_ipcountry()
returns text language plpgsql stable set search_path = public as $$
declare c text;
begin
  begin
    c := upper(current_setting('request.headers', true)::json ->> 'cf-ipcountry');
  exception when others then c := null;
  end;
  return case when c ~ '^[A-Z]{2}$' and c <> 'XX' then c end;
end $$;
create or replace function public.dq_events_cc()
returns trigger language plpgsql set search_path = public as $$
begin
  new.cc := dq_ipcountry();
  return new;
end $$;
drop trigger if exists dq_events_cc on public.dq_events;
create trigger dq_events_cc before insert on public.dq_events for each row execute function public.dq_events_cc();
-- Zum Prüfen, ob Supabase das Land durchreicht: liefert nur das Land der eigenen Anfrage (oder null).
revoke all on function public.dq_ipcountry() from public;
grant execute on function public.dq_ipcountry() to anon, authenticated;
revoke all on function public.dq_events_cc() from public, anon, authenticated;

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

-- 4a. Spieler je Land aus einem Spielstart. Neue Zähler haben {"l":{"DE":2,"EN":1}}; ältere nur Zahlen je Auslandskürzel
--     ("at":1, …), dann ist der Rest der Teams Deutschland.
create or replace function public.dq_lands(d jsonb)
returns jsonb language sql immutable set search_path = public as $$
  select case when d ? 'l' then d -> 'l' else (
    with x as (select upper(key) k, (value #>> '{}')::int n from jsonb_each(d)
               where key in ('es','at','ch','nl','be','lu','fr','dk','no','se','fi','pt','pl','cz','it','en','sc','wa','ie')
                 and jsonb_typeof(value) = 'number')
    select coalesce((select jsonb_object_agg(k, n) from x where n > 0), '{}'::jsonb)
        || jsonb_build_object('DE', greatest(coalesce((d ->> 'teams')::int, 1) - coalesce((select sum(n) from x), 0), 0))
  ) end
$$;
revoke all on function public.dq_lands(jsonb) from public, anon, authenticated;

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
            from dq_events where ts >= since and ev = 'finish' and data ->> 'mode' = 'solo' and data ? 'rank' group by 1) t), '[]'::jsonb),
    -- Länder: n = Spieler oder Teams aus dem Land, g = Spiele, in denen das Land vorkam
    'lands', coalesce((select jsonb_agg(jsonb_build_object('k', t.k, 'n', t.n, 'g', t.g))
      from (select e.key k, sum((e.value #>> '{}')::int) n, count(*) g
            from dq_events s cross join lateral jsonb_each(dq_lands(s.data)) e
            where s.ts >= since and s.ev = 'start' and (e.value #>> '{}')::int > 0 group by 1) t), '[]'::jsonb),
    -- Spiele mit Spielern aus mehr als einem Land
    'mixed', (select count(*) from dq_events s where s.ts >= since and s.ev = 'start'
              and (select count(*) from jsonb_each(dq_lands(s.data)) e where (e.value #>> '{}')::int > 0) > 1),
    -- Fragesprachen (erst seit der Erfassung im Dezember 2026): n = Spieler oder Teams, g = Spiele
    'lgs', coalesce((select jsonb_agg(jsonb_build_object('k', t.k, 'n', t.n, 'g', t.g))
      from (select e.key k, sum((e.value #>> '{}')::int) n, count(*) g
            from dq_events s cross join lateral jsonb_each(s.data -> 'lg') e
            where s.ts >= since and s.ev = 'start' and s.data ? 'lg' group by 1) t), '[]'::jsonb),
    -- Sprache der Seite bei Besuch und Spielstart (leer bei älteren Zählern)
    'ui', coalesce((select jsonb_agg(jsonb_build_object('k', t.k, 'ev', t.ev, 'n', t.n))
      from (select data ->> 'ui' k, ev, count(*) n from dq_events
            where ts >= since and ev in ('visit', 'start') and data ? 'ui' group by 1, 2) t), '[]'::jsonb),
    -- Herkunft bei Besuch und Spielstart (erst seit der Erfassung im Dezember 2026): Kürzel aus dem Link (?ref=) oder Hostname
    -- der verweisenden Seite, '' = direkt oder unbekannt
    'refs', coalesce((select jsonb_agg(jsonb_build_object('k', t.k, 'ev', t.ev, 'n', t.n))
      from (select data ->> 'ref' k, ev, count(*) n from dq_events
            where ts >= since and ev in ('visit', 'start') and data ? 'ref' group by 1, 2) t), '[]'::jsonb),
    -- Land der IP-Adresse bei Besuch und Spielstart (erst seit der Erfassung im Dezember 2026)
    'cc', coalesce((select jsonb_agg(jsonb_build_object('k', t.cc, 'ev', t.ev, 'n', t.n))
      from (select cc, ev, count(*) n from dq_events
            where ts >= since and ev in ('visit', 'start') and cc is not null group by 1, 2) t), '[]'::jsonb),
    -- Letztes Spiel und die letzten Spielstarts, unabhängig vom gewählten Zeitraum
    'last', jsonb_build_object('start', (select max(ts) from dq_events where ev = 'start'),
                               'finish', (select max(ts) from dq_events where ev = 'finish'),
                               'visit', (select max(ts) from dq_events where ev = 'visit')),
    'recent', coalesce((select jsonb_agg(jsonb_build_object('ts', t.ts, 'page', t.page, 'mode', t.data ->> 'mode',
        'teams', (t.data ->> 'teams')::int, 'rounds', (t.data ->> 'rounds')::int, 'l', dq_lands(t.data), 'cc', t.cc, 'ref', t.data ->> 'ref') order by t.ts desc)
      from (select ts, page, data, cc from dq_events where ev = 'start' order by ts desc limit 20) t), '[]'::jsonb)
  ) into r;
  return r;
end $$;
revoke all on function public.dq_stats(int) from public, anon;
grant execute on function public.dq_stats(int) to authenticated;

-- 4b. Registrierungen: alle Konten mit Adresse, Zeitpunkten und Newsletter-Einwilligung, nur für dq_admins.
create or replace function public.dq_users()
returns jsonb language plpgsql security definer set search_path = public, auth as $$
begin
  if not exists (select 1 from dq_admins a where lower(a.email) = lower(auth.jwt() ->> 'email')) then
    raise exception 'Kein Zugriff' using errcode = '42501';
  end if;
  return coalesce((select jsonb_agg(jsonb_build_object('email', u.email, 'created', u.created_at, 'confirmed', u.email_confirmed_at,
      'last', u.last_sign_in_at, 'marketing', coalesce((u.raw_user_meta_data ->> 'marketing')::boolean, false),
      'marketing_at', u.raw_user_meta_data ->> 'marketing_at', 'consent', u.raw_user_meta_data ->> 'marketing_text') order by u.created_at desc)
    from (select * from auth.users order by created_at desc limit 5000) u), '[]'::jsonb);
end $$;
revoke all on function public.dq_users() from public, anon;
grant execute on function public.dq_users() to authenticated;

-- 5. Eigene Adresse eintragen (Platzhalter ersetzen), dann ausführen:
-- insert into public.dq_admins (email) values ('name@beispiel.de') on conflict do nothing;
