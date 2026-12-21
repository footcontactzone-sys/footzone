-- FOOTZONE — Concours : départage des égalités (date à laquelle chaque joueur a atteint son score)
-- À coller dans Supabase > SQL Editor > Run. Sans risque : n'efface aucune donnée.

drop function if exists public.fz_concours_recruteurs();
drop function if exists public.fz_mes_filleuls();
drop function if exists public.fz_filleuls(uuid);

-- Filleuls d'un joueur + « atteint » = moment où son dernier pote validé a joué son 1er match validé
create function public.fz_filleuls(p uuid, out valides int, out en_attente int, out atteint timestamptz)
language sql stable security definer set search_path = public as $$
  with b as (select * from fz_concours_bornes()),
  f as (
    select f.id,
           (select min(m.debut) from match_joueurs mj join matchs m on m.id = mj.match_id, b
             where mj.user_id = f.id and m.statut = 'joue'
               and m.debut >= f.parrain_at and m.debut < b.fin) as premier
    from profiles f, b
    where f.parrain_id = p and coalesce(f.is_bot, false) = false
      and f.parrain_at >= b.debut and f.parrain_at < b.fin
  )
  select count(premier)::int, (count(*) - count(premier))::int, max(premier) from f;
$$;
revoke execute on function public.fz_filleuls(uuid) from public, anon, authenticated;

create function public.fz_mes_filleuls(out valides int, out en_attente int, out atteint timestamptz)
language sql stable security definer set search_path = public as $$
  select valides, en_attente, atteint from fz_filleuls(auth.uid());
$$;
grant execute on function public.fz_mes_filleuls() to authenticated;

-- Recruteurs : à égalité, celui qui a atteint son score en premier passe devant
create function public.fz_concours_recruteurs()
returns table (id uuid, pseudo text, handle text, avatar_url text, valides int, en_attente int, atteint timestamptz)
language sql stable security definer set search_path = public as $$
  select p.id, p.pseudo, p.handle, p.avatar_url, f.valides, f.en_attente, f.atteint
  from (select distinct parrain_id as pid from profiles, fz_concours_bornes() b
        where parrain_id is not null and parrain_at >= b.debut and parrain_at < b.fin) x
  join profiles p on p.id = x.pid and coalesce(p.is_bot, false) = false
  cross join lateral fz_filleuls(p.id) f
  where f.valides > 0 or f.en_attente > 0
  order by f.valides desc, f.atteint asc nulls last, f.en_attente desc, p.pseudo
  limit 30;
$$;
grant execute on function public.fz_concours_recruteurs() to anon, authenticated;

-- Plus actifs : date du dernier match validé joué pendant le concours (= moment où le score a été atteint)
create or replace function public.fz_concours_actifs_depuis(ids uuid[])
returns table (id uuid, atteint timestamptz)
language sql stable security definer set search_path = public as $$
  select mj.user_id, max(m.debut)
  from match_joueurs mj join matchs m on m.id = mj.match_id, fz_concours_bornes() b
  where mj.user_id = any(ids) and m.statut = 'joue' and m.debut >= b.debut and m.debut < b.fin
  group by mj.user_id;
$$;
grant execute on function public.fz_concours_actifs_depuis(uuid[]) to anon, authenticated;

-- Vérification : doit afficher 4 lignes
select proname from pg_proc where proname in ('fz_filleuls','fz_mes_filleuls','fz_concours_recruteurs','fz_concours_actifs_depuis');
