-- FOOTZONE — Concours : paliers de participation (1 maillot dès 10 participants, 2 dès 20)
-- Participant = joueur (pas bot) qui a joué au moins 1 match validé pendant le concours OU qui a au moins 1 pote validé.
-- À coller dans Supabase > SQL Editor > Run. Sans risque : n'efface rien.

create or replace function public.fz_concours_participants() returns int
language sql stable security definer set search_path = public as $$
  with b as (select * from fz_concours_bornes()),
  joueurs as (
    select distinct mj.user_id as id
    from match_joueurs mj join matchs m on m.id = mj.match_id, b
    where m.statut = 'joue' and m.debut >= b.debut and m.debut < b.fin
  ),
  recruteurs as (
    select distinct p.parrain_id as id
    from profiles p, b
    where p.parrain_id is not null and p.parrain_at >= b.debut and p.parrain_at < b.fin
      and (fz_filleuls(p.parrain_id)).valides > 0
  )
  select count(*)::int from (select id from joueurs union select id from recruteurs) x
  join profiles pr on pr.id = x.id and coalesce(pr.is_bot, false) = false;
$$;
grant execute on function public.fz_concours_participants() to anon, authenticated;

-- Vérification : nombre de participants (0 avant le 26/12)
select public.fz_concours_participants() as participants;
