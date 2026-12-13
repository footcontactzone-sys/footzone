-- FOOTZONE — ZoneTribune : matchs pros (Ligue 1 + Ligue des champions), compos et résultats
-- Source : football-data.org (offre gratuite : calendrier + scores, 10 requêtes/min). À coller dans Supabase > SQL Editor > Run.
-- Les compos probables / avant-match / résumés viennent des articles déjà récupérés pour ZoneActu (table actus).
-- ⚠️ Avant de lancer : remplace COLLE_TA_CLE_ICI (tout en bas) par ta clé football-data.org. Ne la partage avec personne.

create extension if not exists http with schema extensions;
create extension if not exists pg_cron;

-- 1) Clé secrète : table privée (personne ne peut la lire depuis l'appli)
create table if not exists public.pro_secrets (id int primary key default 1, api_key text not null, check (id = 1));
alter table public.pro_secrets enable row level security;
revoke all on public.pro_secrets from anon, authenticated;

-- 2) Matchs, compos, journal des appels
create table if not exists public.pro_matchs (
  id bigint primary key,            -- id du match chez football-data.org
  ligue text, ligue_id int, journee text,
  debut timestamptz, statut text, minute int,
  dom text, ext text, dom_id int, ext_id int,
  buts_dom int, buts_ext int,
  stade text, ville text,
  compos boolean default false,
  buteurs jsonb,
  maj timestamptz default now()
);
create index if not exists pro_matchs_debut_idx on public.pro_matchs (debut);
create table if not exists public.pro_compos (
  match_id bigint references public.pro_matchs(id) on delete cascade,
  equipe_id int, equipe text, formation text, coach text,
  titulaires jsonb, remplacants jsonb,
  primary key (match_id, equipe_id)
);
create table if not exists public.pro_log (id bigint generated always as identity primary key, quand timestamptz default now(), appel text, statut text);
alter table public.pro_matchs enable row level security;
alter table public.pro_compos enable row level security;
alter table public.pro_log enable row level security;
drop policy if exists "pro matchs lisibles" on public.pro_matchs;
drop policy if exists "pro compos lisibles" on public.pro_compos;
create policy "pro matchs lisibles" on public.pro_matchs for select using (true);
create policy "pro compos lisibles" on public.pro_compos for select using (true);
grant select on public.pro_matchs, public.pro_compos to anon, authenticated;

-- 3) Appel à football-data.org (compte chaque requête dans pro_log, garde-fou à 400 par jour)
drop function if exists public.pro_refresh_details();
create or replace function public._pro_get(path text) returns jsonb
language plpgsql security definer set search_path = public, extensions as $$
declare k text; resp record; n int;
begin
  select api_key into k from public.pro_secrets where id = 1;
  if k is null then raise exception 'clé API manquante'; end if;
  select count(*) into n from public.pro_log where quand > now() - interval '1 day';
  if n >= 400 then raise exception 'garde-fou : trop d''appels aujourd''hui (%)', n; end if;
  perform extensions.http_set_curlopt('CURLOPT_TIMEOUT', '15');
  select * into resp from extensions.http(('GET', 'https://api.football-data.org/v4' || path,
    array[extensions.http_header('X-Auth-Token', k)], null, null)::extensions.http_request);
  insert into public.pro_log (appel, statut) values (path, resp.status::text);
  if resp.status <> 200 then raise exception 'HTTP % : %', resp.status, left(resp.content, 200); end if;
  return resp.content::jsonb;
end; $$;

-- 4) Calendrier + scores : Ligue 1 (FL1) et Ligue des champions (CL), de J-3 à J+7
create or replace function public.pro_refresh_matchs() returns text
language plpgsql security definer set search_path = public as $$
declare lg text; j jsonb; f jsonb; n int := 0; st text;
begin
  foreach lg in array array['FL1', 'CL'] loop
    j := public._pro_get(format('/competitions/%s/matches?dateFrom=%s&dateTo=%s', lg,
           to_char(now() - interval '3 days', 'YYYY-MM-DD'), to_char(now() + interval '7 days', 'YYYY-MM-DD')));
    for f in select * from jsonb_array_elements(coalesce(j->'matches', '[]'::jsonb)) loop
      st := case f->>'status' when 'IN_PLAY' then 'LIVE' when 'PAUSED' then 'HT' when 'FINISHED' then 'FT' when 'AWARDED' then 'FT'
              when 'POSTPONED' then 'PST' when 'CANCELLED' then 'CANC' when 'SUSPENDED' then 'SUSP' else 'NS' end;
      insert into public.pro_matchs (id, ligue, ligue_id, journee, debut, statut, minute, dom, ext, dom_id, ext_id, buts_dom, buts_ext, stade, ville, maj)
      values ((f->>'id')::bigint,
              case lg when 'CL' then 'Ligue des champions' else 'Ligue 1' end, (f->'competition'->>'id')::int,
              case when f->>'stage' = 'REGULAR_SEASON' then 'Journée ' || (f->>'matchday')
                   when f->>'stage' = 'LEAGUE_STAGE' then 'Phase de ligue · J' || (f->>'matchday')
                   else initcap(replace(lower(f->>'stage'), '_', ' ')) end,
              (f->>'utcDate')::timestamptz, st, nullif(f->>'minute','')::int,
              coalesce(f->'homeTeam'->>'shortName', f->'homeTeam'->>'name'), coalesce(f->'awayTeam'->>'shortName', f->'awayTeam'->>'name'),
              (f->'homeTeam'->>'id')::int, (f->'awayTeam'->>'id')::int,
              nullif(f->'score'->'fullTime'->>'home','')::int, nullif(f->'score'->'fullTime'->>'away','')::int,
              f->>'venue', null, now())
      on conflict (id) do update set statut = excluded.statut, minute = excluded.minute, debut = excluded.debut,
        buts_dom = excluded.buts_dom, buts_ext = excluded.buts_ext, journee = excluded.journee, dom = excluded.dom, ext = excluded.ext, maj = now();
      n := n + 1;
    end loop;
  end loop;
  delete from public.pro_matchs where debut < now() - interval '10 days';
  return n || ' matchs à jour';
end; $$;
revoke all on function public._pro_get(text), public.pro_refresh_matchs() from public, anon, authenticated;

-- 5) Mise à jour automatique toutes les 15 min (2 appels à chaque fois)
do $$ begin perform cron.unschedule('footzone-pro-details'); exception when others then null; end $$;
do $$ begin perform cron.unschedule('footzone-pro-matchs'); exception when others then null; end $$;
select cron.schedule('footzone-pro-matchs', '*/15 * * * *', 'select public.pro_refresh_matchs()');

-- 6) Ta clé football-data.org (remplace COLLE_TA_CLE_ICI, garde les apostrophes), puis premier remplissage
delete from public.pro_matchs;
insert into public.pro_secrets (id, api_key) values (1, 'COLLE_TA_CLE_ICI') on conflict (id) do update set api_key = excluded.api_key;
select public.pro_refresh_matchs() as calendrier;
