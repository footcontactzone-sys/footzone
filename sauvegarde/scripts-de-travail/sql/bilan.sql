-- FootZone : bilan (lecture seule, ne modifie rien)
with j as (
  select u.id, u.created_at,
         greatest(u.last_sign_in_at, (select max(s.updated_at) from auth.sessions s where s.user_id = u.id)) as vu
  from auth.users u join public.profiles p on p.id = u.id
  where coalesce(p.is_bot, false) = false
), m as (
  select x.id, x.statut, x.debut,
         (select count(*) from public.match_joueurs mj join j on j.id = mj.user_id where mj.match_id = x.id) as nb
  from public.matchs x where x.created_by in (select id from j)
)
select 'Inscrits (sans les bots)' as mesure, count(*)::text as valeur from j
union all select 'Inscrits ces 7 derniers jours', count(*)::text from j where created_at > now() - interval '7 days'
union all select 'Inscrits le 13/12 (jour de la pub)', count(*)::text from j where (created_at at time zone 'Europe/Paris')::date = '2026-12-13'
union all select 'Inscrits les 16 et 17/12 (Faux chaud)', count(*)::text from j where (created_at at time zone 'Europe/Paris')::date in ('2026-12-16','2026-12-17')
union all select 'Vus ces 7 derniers jours', count(*)::text from j where vu > now() - interval '7 days'
union all select 'Revenus 7 jours ou plus après l''inscription (%)',
  coalesce(round(100.0 * count(*) filter (where vu >= created_at + interval '7 days') / nullif(count(*),0))::text, '-') from j where created_at < now() - interval '7 days'
union all select 'Matchs créés par des joueurs', count(*)::text from m
union all select 'Matchs avec au moins 2 joueurs', count(*)::text from m where nb >= 2
union all select 'Matchs joués et validés', count(*)::text from m where statut = 'joue'
union all select 'Joueurs ayant rejoint au moins 1 match', count(distinct mj.user_id)::text from public.match_joueurs mj join j on j.id = mj.user_id;
