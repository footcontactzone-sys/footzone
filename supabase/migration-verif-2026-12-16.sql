-- FOOTZONE — Vérif du 16 décembre 2026
-- À coller dans Supabase > SQL Editor > Run (après la fusion de la PR). N'efface rien, aucune clé à mettre.
-- 1) ZoneTribune : les matchs de plus de 10 jours étaient supprimés, et avec eux les pronos des fans (on delete cascade).
--    Résultat : le classement des Ligues « depuis le début » perdait tous les points de plus de 10 jours.
--    Maintenant on garde les matchs qui ont des pronos ou des compos. Et une ligue en erreur ne bloque plus les 6 autres.
-- 2) Annonce de ZoneTribune dans « Quoi de neuf » (notif automatique à tous les joueurs).

create or replace function public.pro_refresh_matchs() returns text
language plpgsql security definer set search_path = public as $$
declare lg text; j jsonb; f jsonb; n int := 0; st text;
begin
  foreach lg in array array['FL1', 'CL', 'PL', 'PD', 'SA', 'BL1', 'BSA'] loop
    begin  -- une ligue en erreur ne bloque plus les autres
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
    exception when others then raise warning 'ZoneTribune % : %', lg, sqlerrm;
    end;
  end loop;
  -- on garde les matchs qui ont des pronos ou des compos de fans (sinon les points des Ligues « depuis le début » disparaissent)
  delete from public.pro_matchs m where m.debut < now() - interval '10 days'
    and not exists (select 1 from public.pronos_fans pf where pf.match_id = m.id)
    and not exists (select 1 from public.compos_fans cf where cf.match_id = m.id);
  return n || ' matchs à jour';
end; $$;
revoke all on function public.pro_refresh_matchs() from public, anon, authenticated;

insert into public.fz_nouveautes (cle, titre, corps, onglet)
values ('zonetribune', 'ZoneTribune : les matchs pros sur FootZone 🏟️',
        'Ligue 1, Ligue des champions, Premier League, Liga, Serie A, Bundesliga : scores, classements et buteurs. Donne ton prono 1 / N / 2 et fais ta compo avant chaque match.',
        'tribune')
on conflict (cle) do nothing;

-- Vérification : doit afficher « … matchs à jour »
select public.pro_refresh_matchs() as calendrier;
