-- FOOTZONE — ZoneTribune : matchs pros (Ligue 1 + Ligue des champions), compos et résultats
-- Source : API-Football (offre gratuite, 100 requêtes/jour). À coller dans Supabase > SQL Editor > Run.
-- ⚠️ Avant de lancer : remplace COLLE_TA_CLE_ICI (tout en bas) par ta clé API-Football. Ne la partage avec personne.

create extension if not exists http with schema extensions;
create extension if not exists pg_cron;

-- 1) Clé secrète : table privée (personne ne peut la lire depuis l'appli)
create table if not exists public.pro_secrets (id int primary key default 1, api_key text not null, check (id = 1));
alter table public.pro_secrets enable row level security;
revoke all on public.pro_secrets from anon, authenticated;

-- 2) Matchs, compos, journal des appels
create table if not exists public.pro_matchs (
  id bigint primary key,            -- id du match chez API-Football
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

-- 3) Appel à l'API (compte chaque requête dans pro_log, refuse au-delà de 90 par jour)
create or replace function public._pro_get(path text) returns jsonb
language plpgsql security definer set search_path = public, extensions as $$
declare k text; resp record; n int;
begin
  select api_key into k from public.pro_secrets where id = 1;
  if k is null then raise exception 'clé API manquante'; end if;
  select count(*) into n from public.pro_log where quand > date_trunc('day', now() at time zone 'utc') at time zone 'utc';
  if n >= 90 then raise exception 'quota du jour presque atteint (%)', n; end if;
  perform extensions.http_set_curlopt('CURLOPT_TIMEOUT', '15');
  select * into resp from extensions.http(('GET', 'https://v3.football.api-sports.io' || path,
    array[extensions.http_header('x-apisports-key', k)], null, null)::extensions.http_request);
  insert into public.pro_log (appel, statut) values (path, resp.status::text);
  if resp.status <> 200 then raise exception 'HTTP %', resp.status; end if;
  return resp.content::jsonb;
end; $$;

-- 4) Calendrier + scores : Ligue 1 (61) et Ligue des champions (2), de J-3 à J+7
create or replace function public.pro_refresh_matchs() returns text
language plpgsql security definer set search_path = public as $$
declare lg int; saison int; j jsonb; f jsonb; n int := 0;
begin
  saison := case when extract(month from now()) >= 7 then extract(year from now())::int else extract(year from now())::int - 1 end;
  foreach lg in array array[61, 2] loop
    j := public._pro_get(format('/fixtures?league=%s&season=%s&from=%s&to=%s', lg, saison,
           to_char(now() - interval '3 days', 'YYYY-MM-DD'), to_char(now() + interval '7 days', 'YYYY-MM-DD')));
    for f in select * from jsonb_array_elements(coalesce(j->'response', '[]'::jsonb)) loop
      insert into public.pro_matchs (id, ligue, ligue_id, journee, debut, statut, minute, dom, ext, dom_id, ext_id, buts_dom, buts_ext, stade, ville, maj)
      values ((f->'fixture'->>'id')::bigint, f->'league'->>'name', (f->'league'->>'id')::int,
              replace(replace(f->'league'->>'round', 'Regular Season - ', 'Journée '), 'League Stage - ', 'Phase de ligue · J'),
              (f->'fixture'->>'date')::timestamptz, f->'fixture'->'status'->>'short', nullif(f->'fixture'->'status'->>'elapsed','')::int,
              f->'teams'->'home'->>'name', f->'teams'->'away'->>'name', (f->'teams'->'home'->>'id')::int, (f->'teams'->'away'->>'id')::int,
              nullif(f->'goals'->>'home','')::int, nullif(f->'goals'->>'away','')::int,
              f->'fixture'->'venue'->>'name', f->'fixture'->'venue'->>'city', now())
      on conflict (id) do update set statut = excluded.statut, minute = excluded.minute, debut = excluded.debut,
        buts_dom = excluded.buts_dom, buts_ext = excluded.buts_ext, journee = excluded.journee, maj = now();
      n := n + 1;
    end loop;
  end loop;
  delete from public.pro_matchs where debut < now() - interval '10 days';
  return n || ' matchs à jour';
end; $$;

-- 5) Compos (≈1 h avant) et buteurs (une fois le match terminé) : chaque match n'est demandé qu'une fois
create or replace function public.pro_refresh_details() returns text
language plpgsql security definer set search_path = public as $$
declare m record; j jsonb; t jsonb; e jsonb; b jsonb; n int := 0;
begin
  for m in select * from public.pro_matchs where not compos and debut between now() - interval '2 hours' and now() + interval '70 minutes' order by debut limit 4 loop
    j := public._pro_get('/fixtures/lineups?fixture=' || m.id);
    for t in select * from jsonb_array_elements(coalesce(j->'response', '[]'::jsonb)) loop
      insert into public.pro_compos (match_id, equipe_id, equipe, formation, coach, titulaires, remplacants)
      values (m.id, (t->'team'->>'id')::int, t->'team'->>'name', t->>'formation', t->'coach'->>'name',
              (select coalesce(jsonb_agg(jsonb_build_object('name', x->'player'->>'name', 'number', x->'player'->'number', 'pos', x->'player'->>'pos', 'grid', x->'player'->>'grid')), '[]') from jsonb_array_elements(t->'startXI') x),
              (select coalesce(jsonb_agg(jsonb_build_object('name', x->'player'->>'name', 'number', x->'player'->'number', 'pos', x->'player'->>'pos')), '[]') from jsonb_array_elements(t->'substitutes') x))
      on conflict (match_id, equipe_id) do update set formation = excluded.formation, titulaires = excluded.titulaires, remplacants = excluded.remplacants;
    end loop;
    if jsonb_array_length(coalesce(j->'response', '[]'::jsonb)) > 0 then update public.pro_matchs set compos = true where id = m.id; n := n + 1; end if;
  end loop;
  for m in select * from public.pro_matchs where statut in ('FT','AET','PEN') and buteurs is null order by debut desc limit 4 loop
    j := public._pro_get('/fixtures/events?fixture=' || m.id);
    select coalesce(jsonb_agg(jsonb_build_object('joueur', x->'player'->>'name', 'minute', x->'time'->>'elapsed', 'equipe', x->'team'->>'name') order by (x->'time'->>'elapsed')::int), '[]')
      into b from jsonb_array_elements(coalesce(j->'response', '[]'::jsonb)) x where x->>'type' = 'Goal' and coalesce(x->>'detail','') <> 'Missed Penalty';
    update public.pro_matchs set buteurs = coalesce(b, '[]'::jsonb) where id = m.id; n := n + 1;
  end loop;
  return n || ' matchs détaillés';
end; $$;
revoke execute on function public._pro_get(text) from public, anon, authenticated;
revoke execute on function public.pro_refresh_matchs() from public, anon, authenticated;
revoke execute on function public.pro_refresh_details() from public, anon, authenticated;

-- 6) Automatique : calendrier/scores toutes les 2 h (≈ 24 appels/jour), compos/buteurs toutes les 20 min (seulement s'il y a un match)
select cron.unschedule('footzone-pro-matchs') where exists (select 1 from cron.job where jobname = 'footzone-pro-matchs');
select cron.unschedule('footzone-pro-details') where exists (select 1 from cron.job where jobname = 'footzone-pro-details');
select cron.schedule('footzone-pro-matchs', '5 */2 * * *', $$select public.pro_refresh_matchs()$$);
select cron.schedule('footzone-pro-details', '*/20 * * * *', $$select public.pro_refresh_details()$$);

-- 7) TA CLÉ (remplace le texte entre apostrophes), puis premier remplissage
insert into public.pro_secrets (id, api_key) values (1, 'COLLE_TA_CLE_ICI')
on conflict (id) do update set api_key = excluded.api_key;
select public.pro_refresh_matchs() as calendrier, public.pro_refresh_details() as details;
