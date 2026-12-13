-- FOOTZONE — ZoneTribune : grands championnats (Europe + Brésil)
-- Ligue 1, Ligue des champions, Premier League, Liga, Serie A, Bundesliga et Brasileirão (seul grand championnat hors Europe de l'offre gratuite).
-- Même clé football-data.org (déjà enregistrée). À coller dans Supabase > SQL Editor > Run .

create or replace function public.pro_nom_ligue(c text) returns text language sql immutable as $$
  select case c when 'FL1' then 'Ligue 1' when 'CL' then 'Ligue des champions' when 'PL' then 'Premier League'
    when 'PD' then 'Liga' when 'SA' then 'Serie A' when 'BL1' then 'Bundesliga' when 'BSA' then 'Brasileirão' else c end $$;

create or replace function public._pro_get(path text) returns jsonb
language plpgsql security definer set search_path = public, extensions as $$
declare k text; resp record; n int;
begin
  select api_key into k from public.pro_secrets where id = 1;
  if k is null then raise exception 'clé API manquante'; end if;
  select count(*) into n from public.pro_log where quand > now() - interval '1 day';
  if n >= 2500 then raise exception 'garde-fou : trop d''appels aujourd''hui (%)', n; end if;
  -- offre gratuite : 10 appels par minute maximum -> on attend si besoin
  select count(*) into n from public.pro_log where quand > clock_timestamp() - interval '60 seconds';
  if n >= 8 then perform pg_sleep(greatest(1, 61 - extract(epoch from clock_timestamp() - (select min(quand) from public.pro_log where quand > clock_timestamp() - interval '60 seconds')))); end if;
  perform extensions.http_set_curlopt('CURLOPT_TIMEOUT', '15');
  select * into resp from extensions.http(('GET', 'https://api.football-data.org/v4' || path,
    array[extensions.http_header('X-Auth-Token', k)], null, null)::extensions.http_request);
  insert into public.pro_log (quand, appel, statut) values (clock_timestamp(), path, resp.status::text);
  if resp.status <> 200 then raise exception 'HTTP % : %', resp.status, left(resp.content, 200); end if;
  return resp.content::jsonb;
end; $$;

create or replace function public.pro_refresh_matchs() returns text
language plpgsql security definer set search_path = public as $$
declare lg text; j jsonb; f jsonb; n int := 0; st text;
begin
  foreach lg in array array['FL1', 'CL', 'PL', 'PD', 'SA', 'BL1', 'BSA'] loop
    j := public._pro_get(format('/competitions/%s/matches?dateFrom=%s&dateTo=%s', lg,
           to_char(now() - interval '3 days', 'YYYY-MM-DD'), to_char(now() + interval '7 days', 'YYYY-MM-DD')));
    for f in select * from jsonb_array_elements(coalesce(j->'matches', '[]'::jsonb)) loop
      st := case f->>'status' when 'IN_PLAY' then 'LIVE' when 'PAUSED' then 'HT' when 'FINISHED' then 'FT' when 'AWARDED' then 'FT'
              when 'POSTPONED' then 'PST' when 'CANCELLED' then 'CANC' when 'SUSPENDED' then 'SUSP' else 'NS' end;
      insert into public.pro_matchs (id, ligue, ligue_id, journee, debut, statut, minute, dom, ext, dom_id, ext_id, buts_dom, buts_ext, stade, ville, maj)
      values ((f->>'id')::bigint,
              public.pro_nom_ligue(lg), (f->'competition'->>'id')::int,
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
create or replace function public.pro_refresh_classements() returns text
language plpgsql security definer set search_path = public as $$
declare lg text; nom text; j jsonb; st jsonb; r jsonb; s jsonb; i int; n int := 0; b int := 0;
begin
  foreach lg in array array['FL1', 'CL', 'PL', 'PD', 'SA', 'BL1', 'BSA'] loop
    nom := public.pro_nom_ligue(lg);
    begin
      j := public._pro_get('/competitions/' || lg || '/standings');
      delete from public.pro_classement where ligue = nom;
      for st in select * from jsonb_array_elements(coalesce(j->'standings','[]'::jsonb)) loop
        continue when st->>'type' <> 'TOTAL';
        for r in select * from jsonb_array_elements(coalesce(st->'table','[]'::jsonb)) loop
          insert into public.pro_classement (ligue, groupe, pos, equipe_id, equipe, joues, g, n, p, bp, bc, diff, pts, forme)
          values (nom, coalesce(st->>'group',''), (r->>'position')::int, (r->'team'->>'id')::int,
                  coalesce(r->'team'->>'shortName', r->'team'->>'name'), (r->>'playedGames')::int, (r->>'won')::int, (r->>'draw')::int,
                  (r->>'lost')::int, (r->>'goalsFor')::int, (r->>'goalsAgainst')::int, (r->>'goalDifference')::int, (r->>'points')::int, r->>'form')
          on conflict do nothing;
          n := n + 1;
        end loop;
      end loop;
    exception when others then raise notice 'classement % : %', lg, sqlerrm; end;
    begin
      j := public._pro_get('/competitions/' || lg || '/scorers?limit=10');
      delete from public.pro_buteurs where ligue = nom; i := 0;
      for s in select * from jsonb_array_elements(coalesce(j->'scorers','[]'::jsonb)) loop
        i := i + 1;
        insert into public.pro_buteurs (ligue, rang, joueur, equipe, buts, passes, penaltys)
        values (nom, i, s->'player'->>'name', coalesce(s->'team'->>'shortName', s->'team'->>'name'),
                (s->>'goals')::int, nullif(s->>'assists','')::int, nullif(s->>'penalties','')::int);
        b := b + 1;
      end loop;
    exception when others then raise notice 'buteurs % : %', lg, sqlerrm; end;
  end loop;
  return n || ' lignes de classement, ' || b || ' buteurs';
end; $$;
revoke all on function public._pro_get(text), public.pro_refresh_matchs(), public.pro_refresh_classements() from public, anon, authenticated;

-- Premier remplissage du calendrier (quelques secondes). Les classements suivront tout seuls à la prochaine heure et 22 min.
select public.pro_refresh_matchs() as calendrier;
